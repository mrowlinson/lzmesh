#!/usr/bin/env python3
"""J2 takedec2: h5/takedec + glen 0xFF-escape fix (i6/taildec rule)."""
import struct, sys
sys.path.insert(0,"/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/g1")
from gendec import parse_index, Lane, canon_table, decode_sym

def decode_takes2(b, cpos0=1):
    assert b[0]==1
    ds,bo,fo=struct.unpack_from("<IHH",b,1)
    assert fo+11==len(b),(fo,len(b))
    modes,tokc,lenc,litc,distc=struct.unpack_from("<HHHHH",b,fo)
    assert b[fo+10]==0xFF
    m={"lit":modes&7,"tok":(modes>>3)&7,"len":(modes>>6)&7,"dist":(modes>>9)&7}
    counts={"lit":litc,"tok":tokc,"len":lenc,"dist":distc}
    body=b[9:bo]; off=0; streams={}
    order=["lit","tok","len","dist"]
    for s in order:
        n=counts[s]
        if m[s]==2: streams[s]=None; continue
        if m[s]==0:
            streams[s]=bytes(body[off:off+n]); off+=n
        elif m[s]==1:
            streams[s]=bytes([body[off]])*n; off+=1
    sufs=[]
    if fo>bo:
        lanes,starts,payload,isize,ib=parse_index(b[bo:fo])
        lanebytes=b[bo:bo+payload]
        L=[Lane(lanebytes[starts[i]:starts[i]+lanes[i]]) for i in range(8)]
        for s in order:
            if m[s]!=2: continue
            n=counts[s]
            mlens=[L[0].read(3) for _ in range(11)]
            bm=L[0].read(32)
            used=8*bin(bm).count("1")
            mtab=canon_table(mlens,5)
            vals=[decode_sym(L[i%8],mtab,5) for i in range(used)]
            main=[0]*256; p=0
            for g in range(32):
                if (bm>>g)&1:
                    for k in range(8): main[8*g+k]=vals[p]; p+=1
            stab=canon_table(main,10)
            streams[s]=bytes(decode_sym(L[i%8],stab,10) for i in range(n))
        if distc:
            dsym=streams["dist"]
            for i,d in enumerate(dsym):
                sb=d>>3
                v=0
                for x in range(sb):
                    v|=(L[i%8].read(1)<<x)
                sufs.append(v)
    else:
        assert all(v!=2 for v in m.values())
        dsym=streams["dist"] or b""
        new_sb=[d>>3 for d in dsym]
        bitc=[0]*8
        for i,sb in enumerate(new_sb): bitc[i%8]+=sb
        laneb=[(c+7)//8 for c in bitc]
        total=sum(laneb)
        assert bo+total==fo,(bo,total,fo)
        lanes=b[bo:bo+total]
        starts=[]; acc=0
        for k in range(8): starts.append(acc); acc+=laneb[k]
        posb=[0]*8
        for i,sb in enumerate(new_sb):
            k=i%8; v=0
            for x in range(sb):
                px=posb[k]; posb[k]+=1
                if (lanes[starts[k]+(px>>3)]>>(px&7))&1: v|=1<<x
            sufs.append(v)
    lit,tok,lenb,dsym=(streams["lit"],streams["tok"],streams["len"],streams["dist"])
    ei=[0]
    def glen(esc):
        v=lenb[ei[0]]; ei[0]+=1
        if v!=0xFF: return esc+v
        rest=int.from_bytes(lenb[ei[0]:ei[0]+4],'little'); ei[0]+=4
        return esc+rest
    recent=[1,1,1,1]; out=[]; di=0; cpos=cpos0
    for tb in tok:
        is_new=(tb>>5)&1; lit_f=(tb>>6)&3
        if lit_f<3: run=lit_f
        else: run=glen(3)
        cpos+=run
        if is_new:
            ms=tb&0x1F
            if ms<31: mc=ms
            else: mc=glen(31)
            mlen=mc+2
            sb=dsym[di]>>3; low=dsym[di]&7
            d=(8<<sb)+(low|(sufs[di]<<3))-7
            di+=1
            out.append((run,mlen,d,1,0))
            recent[3],recent[2],recent[1],recent[0]=recent[2],recent[1],recent[0],d
            cpos+=mlen
        else:
            slot=(tb>>3)&7; ms=tb&7
            if ms<7: mc=ms
            else: mc=glen(7)
            mlen=mc+2
            d=recent[0] if slot==0 else recent[slot]
            out.append((run,mlen,d,0,slot))
            if 0<slot<=3:
                tmp=recent[slot]
                for i in range(slot,0,-1): recent[i]=recent[i-1]
                recent[0]=tmp
            if not (cpos==ds): cpos+=mlen
    rcpos=cpos
    cpos_ok=(cpos==ds)
    return {"ds":ds,"modes":m,"counts":counts,"takes":out,"streams":streams,"sufs":sufs,"ei":ei[0],"len_n":len(lenb),"cpos":rcpos,"cpos_ok":cpos_ok}
