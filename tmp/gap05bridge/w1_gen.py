# w1_gen.py — emit 22 W1 cells. run: python3 w1_gen.py
import struct, json, os
from forge import Lanes, build_index, write_huff_substream, assemble, replay, kraft, canon, rev
OUT="cells/w1"
os.makedirs(OUT,exist_ok=True)
def L256(d):
    a=[0]*256
    for k,v in d.items(): a[k]=v
    return a
def M11(d):
    a=[0]*11
    for k,v in d.items(): a[k]=v
    return a
def emit(cid, lits,toks,lens,dsyms,dsuff, modes, huffs, N):
    # modes: [lit,tok,len,dist] 0/1/2. huffs: dict substream_idx -> (syms,main256,meta11,groups) or ("suffix",...). For D04 count0: header only.
    # byte region
    counts=[len(lits),len(toks),len(lens),len(dsyms)]
    br=bytearray()
    if counts[0]>0:
        if modes[0]==0: br+=bytes(lits)
        elif modes[0]==1: br+=bytes([lits[0]])
    if counts[1]>0:
        if modes[1]==0: br+=bytes(toks)
        elif modes[1]==1: br+=bytes([toks[0]])
    if counts[2]>0:
        if modes[2]==0: br+=bytes(lens)
        elif modes[2]==1: br+=bytes([lens[0]])
    if counts[3]>0:
        if modes[3]==0:
            br+=bytes(dsyms)
        elif modes[3]==1: br+=bytes([dsyms[0]])
    lanes=Lanes()
    # substream order lit,tok,len,dist symbols
    for si in [0,1,2,3]:
        if modes[si]==2 and si in huffs:
            h=huffs[si]
            if h[0]=="headeronly":
                _,main,meta,groups=h
                for m in range(11): lanes.w(0,meta[m],3)
                bmp=0
                for g in groups: bmp|=(1<<g)
                lanes.w(0,bmp,32)
                md={s:meta[s] for s in range(11)}; assert kraft(md)==1024
                mc,_=canon(md)
                packed=[]
                for g in groups:
                    for s in range(8*g,8*g+8): packed.append(main[s])
                for j,v in enumerate(packed):
                    c,l=mc[v]; lanes.w_code(j%8,c,l)
                # zero symbols, no sym writes
            elif h[0]=="manual":
                # h = ("manual", writer_fn)
                h[1](lanes)
            else:
                syms,main,meta,groups=h
                write_huff_substream(lanes,syms,main,meta,groups)
    # suffix pass (dist suffixes) if dist HUFFMAN and any sb>0
    if modes[3]==2 and len(dsyms)>0 and any(((s>>3)>0) for s in dsyms):
        for i,(sy,su) in enumerate(zip(dsyms,dsuff)):
            sb=sy>>3
            if sb>0: lanes.w(i%8,su,sb)
    # RAW dist suffix? No—RAW dist has no suffix? Actually distances substream = sym+bit suffix always? S3.1: distances = symbol u8 + variable bit suffix. Even RAW mode? Hmm. Spec: RAW = count literal bytes from byte region. For distances, RAW bytes are symbols? Suffix bits still from lanes? Or RAW dist has no suffix? Need interpret: S3.2.a RAW payloads from byte region. For distances, symbol bytes from region, suffix bits... S3.6.b/ S3.11.d says suffix bits read from lanes after all substreams. Does that apply to RAW dist too? Likely yes if any RAW dist sym has sb>0, suffix bits still from lanes (lanes shared). But if all substreams RAW/REPEAT, bitstream may be empty (S3.2.c only forbids HUFFMAN with empty bitstream). So RAW dist with sb>0 + empty bitstream → how are suffix bits read? Probably RAW dist with sb>0 requires non-empty bitstream for suffixes? Or RAW dist sb must be 0? Unclear. For W1, all dist-HUFFMAN cells use HUFFMAN (lanes non-empty), so suffix pass defined. RAW dist cells (K carriers) have dist count 0, no suffix. D03/D07 use HUFFMAN. Good—avoid RAW-dist-suffix question here (belongs GAP-06/08). Note in log.
    laneb=lanes.flush()
    # if no HUFFMAN at all, bitstream empty
    anyhuff=any(m==2 for m in modes)
    if not anyhuff:
        bitstream=b""
        ib,idxsz,lensb=0,0,[0]*8
    else:
        bitstream,ib,idxsz,lensb=build_index(laneb)
    flags=modes[0]|(modes[1]<<3)|(modes[2]<<6)|(modes[3]<<9)
    boff=9+len(br); foff=boff+len(bitstream)
    blk=assemble(N,boff,foff,bytes(br),bitstream,flags,counts[1],counts[2],counts[0],counts[3])
    exp,lc,lenc,di=replay(lits,toks,lens,dsyms,dsuff)
    assert len(exp)==N, f"{cid} replay {len(exp)}!={N}"
    assert lc==counts[0] and lenc==counts[2] and di==counts[3], f"{cid} cursor {lc},{lenc},{di} vs {counts}"
    open(f"{OUT}/{cid}.bin","wb").write(blk)
    open(f"{OUT}/{cid}.exp","wb").write(exp)
    meta={"N":N,"counts":counts,"modes":modes,"flags":flags,"boff":boff,"foff":foff,"ib":ib,"idxsz":idxsz,"lanelens":lensb,"blklen":len(blk)}
    open(f"{OUT}/{cid}.json","w").write(json.dumps(meta))
    print(cid,meta,"exp0",exp[:8].hex())
# shared carriers
def K_carrier(lits):
    # N=42, tok 0x87, lens [30]: C6 needs N>foff(~37)
    return lits,[0x87],[30],[],[],42
# K00
main=L256({0x41:1,0x42:2,0x43:2}); meta=M11({0:1,1:2,2:2})
l,t,lb,d,ds,N=K_carrier([0x41,0x42,0x43])
emit("K00",l,t,lb,d,ds,[2,1,0,0],{0:([0x41,0x42,0x43],main,meta,[8])},N)
# K01
main=L256({0x40:1,0x41:2,0x42:3,0x43:4,0x44:5,0x45:6,0x46:7,0x47:8,0x48:9,0x49:10,0x4A:10})
meta=M11({0:1,1:2,2:3,3:6,4:6,5:6,6:6,7:6,8:6,9:6,10:6})
l,t,lb,d,ds,N=K_carrier([0x40,0x41,0x42])
emit("K01",l,t,lb,d,ds,[2,1,0,0],{0:([0x40,0x41,0x42],main,meta,[8,9])},N)
# K02
main=L256({0x41:1,0x42:2,0x43:2}); meta=M11({0:1,1:2,2:3,10:3})
l,t,lb,d,ds,N=K_carrier([0x41,0x42,0x43])
emit("K02",l,t,lb,d,ds,[2,1,0,0],{0:([0x41,0x42,0x43],main,meta,[8])},N)
# K03 manual: meta lacks 10, packed 10s written as 9-code
def k03w(lanes):
    main=L256({0x40:1,0x41:2,0x42:3,0x43:4,0x44:5,0x45:6,0x46:7,0x47:8,0x48:9,0x49:10,0x4A:10})
    meta=M11({0:1,1:2,2:3,3:4,4:6,5:6,6:7,7:7,8:7,9:7,10:0})
    assert kraft({s:meta[s] for s in range(11)})==1024
    for m in range(11): lanes.w(0,meta[m],3)
    lanes.w(0,(1<<8)|(1<<9),32)
    mc,_=canon({s:meta[s] for s in range(11)})
    packed=[]
    for g in [8,9]:
        for s in range(8*g,8*g+8): packed.append(main[s])
    for j,v in enumerate(packed):
        vv=9 if v==10 else v  # substitute
        c,l=mc[vv]; lanes.w_code(j%8,c,l)
    # syms: write arbitrary (decoder should reject at main Kraft before syms matter)
    for i in range(3): lanes.w(i%8,0,1)
main0=L256({}); meta0=M11({0:1,1:1})
l,t,lb,d,ds,N=K_carrier([0x40,0x41,0x42])
emit("K03",l,t,lb,d,ds,[2,1,0,0],{0:("manual",k03w)},N)
# K04 manual meta break
def k04w(lanes):
    meta=M11({0:1})
    for m in range(11): lanes.w(0,meta[m],3)
    lanes.w(0,1<<8,32)
    for i in range(8): lanes.w(i%8,0,2)
    for i in range(3): lanes.w(i%8,0,1)
l,t,lb,d,ds,N=K_carrier([0x41,0x42,0x43])
emit("K04",l,t,lb,d,ds,[2,1,0,0],{0:("manual",k04w)},N)
# K05 manual main over
def k05w(lanes):
    main=L256({0x41:1,0x42:1,0x43:1}); meta=M11({0:1,1:1})
    for m in range(11): lanes.w(0,meta[m],3)
    lanes.w(0,1<<8,32)
    mc,_=canon({s:meta[s] for s in range(11)})
    packed=[main[s] for s in range(0x40,0x48)]
    for j,v in enumerate(packed):
        c,l=mc[v]; lanes.w_code(j%8,c,l)
    for i in range(3): lanes.w(i%8,0,1)
l,t,lb,d,ds,N=K_carrier([0x41,0x42,0x43])
emit("K05",l,t,lb,d,ds,[2,1,0,0],{0:("manual",k05w)},N)
# K06 manual main under
def k06w(lanes):
    main=L256({0x41:1,0x42:2}); meta=M11({0:1,1:2,2:2})
    for m in range(11): lanes.w(0,meta[m],3)
    lanes.w(0,1<<8,32)
    mc,_=canon({s:meta[s] for s in range(11)})
    packed=[0,1,2,0,0,0,0,0]
    for j,v in enumerate(packed):
        c,l=mc[v]; lanes.w_code(j%8,c,l)
    for i in range(3): lanes.w(i%8,0,2)
l,t,lb,d,ds,N=K_carrier([0x41,0x42,0x43])
emit("K06",l,t,lb,d,ds,[2,1,0,0],{0:("manual",k06w)},N)
# K07 max9
main=L256({0x40:1,0x41:2,0x42:3,0x43:4,0x44:5,0x45:6,0x46:7,0x47:8,0x48:9,0x49:9})
meta=M11({0:1,1:2,2:3,3:4,4:6,5:6,6:7,7:7,8:7,9:7})
l,t,lb,d,ds,N=K_carrier([0x40,0x41,0x42])
emit("K07",l,t,lb,d,ds,[2,1,0,0],{0:([0x40,0x41,0x42],main,meta,[8,9])},N)
# K08 = K01 table but lits include len10 syms
main=L256({0x40:1,0x41:2,0x42:3,0x43:4,0x44:5,0x45:6,0x46:7,0x47:8,0x48:9,0x49:10,0x4A:10})
meta=M11({0:1,1:2,2:3,3:6,4:6,5:6,6:6,7:6,8:6,9:6,10:6})
l,t,lb,d,ds,N=K_carrier([0x49,0x4A,0x40])
emit("K08",l,t,lb,d,ds,[2,1,0,0],{0:([0x49,0x4A,0x40],main,meta,[8,9])},N)
# K09 extra zero group 10
l,t,lb,d,ds,N=K_carrier([0x40,0x41,0x42])
emit("K09",l,t,lb,d,ds,[2,1,0,0],{0:([0x40,0x41,0x42],main,meta,[8,9,10])},N)
# D00 lit x11 single-val, N=28
main=L256({0x00:1,0x41:1}); meta=M11({0:1,1:1})
emit("D00",[0x41]*11,[0xC7],[7,20],[],[],[2,1,0,0],{0:([0x41]*11,main,meta,[0,8])},40)
# D01 tok x2 single-val 0x87, N=39
main=L256({0x00:1,0x87:1}); meta=M11({0:1,1:1})
emit("D01",[0x41,0x42,0x43,0x44,0x45],[0x87,0x87],[8,8],[],[],[0,2,0,0],{1:([0x87,0x87],main,meta,[0,16])},39)
# D02 len x5 single-val 8, N=74
main=L256({0x00:1,0x08:1}); meta=M11({0:1,1:1})
emit("D02",[0x41+i%26 for i in range(25)],[0xC7,0xC7,0x87],[8]*5,[],[],[0,0,2,0],{2:([8]*5,main,meta,[0,1])},76)
# D03 dist x4 sb0 sym0, N=9
main=L256({0x00:1,0x01:1}); meta=M11({0:1,1:1})
emit("D03",[0x41],[0x3E]*4,[],[0x00]*4,[0]*4,[0,0,0,2],{3:([0x00]*4,main,meta,[0])},129)
# D04 count0 HUFFMAN dist header-only, K00 carrier + dist header
mainL=L256({0x41:1,0x42:2,0x43:2}); metaL=M11({0:1,1:2,2:2})
mainD=L256({0x41:1,0x42:2,0x43:2}); metaD=M11({0:1,1:2,2:2})
l,t,lb,d,ds,N=K_carrier([0x41,0x42,0x43])
emit("D04",l,t,lb,[],[],[2,1,0,2],{0:([0x41,0x42,0x43],mainL,metaL,[8]),3:("headeronly",mainD,metaD,[8])},N)
# D05 two-val
main=L256({0x41:1,0x42:1}); meta=M11({0:1,1:1})
l,t,lb,d,ds,N=K_carrier([0x41,0x42,0x41])
emit("D05",l,t,lb,d,ds,[2,1,0,0],{0:([0x41,0x42,0x41],main,meta,[8])},N)
# D06 single-distinct packed all-4, 16 syms len4
main=L256({s:4 for s in range(0x40,0x50)}); meta=M11({0:1,4:1})
l,t,lb,d,ds,N=K_carrier([0x40,0x41,0x42])
emit("D06",l,t,lb,d,ds,[2,1,0,0],{0:([0x40,0x41,0x42],main,meta,[8,9])},N)
# D07 dist x4 d=9 sym08 sb1 suf0, N=17
main=L256({0x00:1,0x08:1}); meta=M11({0:1,1:1})
emit("D07",[0x41],[0x06,0x06,0x3E,0x3E,0x3E,0x3E],[],[0x08]*4,[0]*4,[0,0,0,2],{3:([0x08]*4,main,meta,[0,1])},145)
# M00 maxlen1 (same shape as D05, separate cell)
main=L256({0x41:1,0x42:1}); meta=M11({0:1,1:1})
l,t,lb,d,ds,N=K_carrier([0x42,0x41,0x42])
emit("M00",l,t,lb,d,ds,[2,1,0,0],{0:([0x42,0x41,0x42],main,meta,[8])},N)
# M01 tok max10
main=L256({0x80:1,0x81:2,0x82:3,0x83:4,0x84:5,0x85:6,0x86:7,0x87:8,0x88:9,0x89:10,0x8A:10})
meta=M11({0:1,1:2,2:3,3:6,4:6,5:6,6:6,7:6,8:6,9:6,10:6})
emit("M01",[0x41,0x42,0x43,0x44,0x45],[0x87,0x87],[12,12],[],[],[0,2,0,0],{1:([0x87,0x87],main,meta,[16,17])},47)
# M02 =10 table + 7-heavy meta
main=L256({0x40:1,0x41:2,0x42:3,0x43:4,0x44:5,0x45:6,0x46:7,0x47:8,0x48:9,0x49:10,0x4A:10})
meta=M11({0:1,1:2,2:3,3:5,4:5,5:6,6:6,7:7,8:7,9:7,10:7})
assert kraft({s:meta[s] for s in range(11)})==1024
l,t,lb,d,ds,N=K_carrier([0x40,0x41,0x42])
emit("M02",l,t,lb,d,ds,[2,1,0,0],{0:([0x40,0x41,0x42],main,meta,[8,9])},N)
# M03 = K01 + footprint (same bytes, separate id)
main=L256({0x40:1,0x41:2,0x42:3,0x43:4,0x44:5,0x45:6,0x46:7,0x47:8,0x48:9,0x49:10,0x4A:10})
meta=M11({0:1,1:2,2:3,3:6,4:6,5:6,6:6,7:6,8:6,9:6,10:6})
l,t,lb,d,ds,N=K_carrier([0x40,0x41,0x42])
emit("M03",l,t,lb,d,ds,[2,1,0,0],{0:([0x40,0x41,0x42],main,meta,[8,9])},N)
print("w1 gen done")
