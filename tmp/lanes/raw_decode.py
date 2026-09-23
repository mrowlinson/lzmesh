#!/usr/bin/env python3
"""RAW-block decoder: test token grammar (S3.9) + escapes (S3.10) + distance suffixes (S3.11)
with per-lane LSB-first suffix packing. No Huffman needed for all-RAW blocks.
Usage: raw_decode.py <file.lz>
"""
import sys

def u16le(b,o): return b[o]|(b[o+1]<<8)
def u32le(b,o): return b[o]|(b[o+1]<<8)|(b[o+2]<<16)|(b[o+3]<<24)

def decode_len(short, escape, lbytes, cur):
    if short != escape: return short, cur
    extra = lbytes[cur]; cur+=1
    if extra == 255:
        extra = lbytes[cur]|(lbytes[cur+1]<<8)|(lbytes[cur+2]<<16)|(lbytes[cur+3]<<24)
        cur+=4
    return escape+extra, cur

def run(path):
    enc=open(path,'rb').read()
    e=len(enc); pos=0
    out=bytearray()
    recent=[1,1,1,1]
    blk=0
    while True:
        tag=enc[pos]
        if tag==0xFF:
            print(f"END pos={pos} out={len(out)}")
            break
        if tag==0x00:
            rs=u32le(enc,pos+1)
            out += enc[pos+5:pos+5+rs]
            print(f"blk{blk} RAW rs={rs}")
            pos+=5+rs; blk+=1; continue
        assert tag==0x01, f"bad tag {tag}"
        ds=u32le(enc,pos+1); bo=u16le(enc,pos+5); fo=u16le(enc,pos+7)
        fpos=pos+fo
        flags=u16le(enc,fpos); tc=u16le(enc,fpos+2); lc=u16le(enc,fpos+4); litc=u16le(enc,fpos+6); dc=u16le(enc,fpos+8)
        ml=flags&7; mt=(flags>>3)&7; mlen=(flags>>6)&7; md=(flags>>9)&7
        print(f"blk{blk} COMP ds={ds} bo={bo} fo={fo} modes={ml}{mt}{mlen}{md} counts t={tc} n={lc} l={litc} d={dc}")
        if not (ml==0 and mt==0 and mlen in (0,1) and md==0):
            print("  SKIP: needs Huffman/REPEAT decode")
            pos+=fo+10; blk+=1; continue
        # byte region split in substream order literals,tokens,lengths,distances
        cur=pos+9
        lits=enc[cur:cur+litc]; cur+=litc
        toks=enc[cur:cur+tc]; cur+=tc
        if mlen==1:
            # REPEAT lengths: 1 byte repeated lc times
            lb=bytes([enc[cur]]*lc); cur+=1
        else:
            lb=enc[cur:cur+lc]; cur+=lc
        dsyms=enc[cur:cur+dc]; cur+=dc
        assert cur==pos+bo, f"byte cursor {cur} != bo {pos+bo}"
        print(f"  lits={lits[:40]!r} toks={toks.hex(' ')} lens={lb.hex(' ')} dsyms={dsyms.hex(' ')}")
        # lane parse for suffixes
        region=enc[pos+bo:pos+fo]
        ib=region[-1]>>3 if len(region)>0 else 0
        idxs=max(4,(7*ib+12)//8) if len(region)>0 else 0
        ps=len(region)-idxs if len(region)>0 else 0
        fields=[]
        for i in range(7):
            v=0
            for bit in range(ib):
                bp=i*ib+bit
                v |= (((region[ps+bp//8]>>(bp%8))&1)<<bit)
            fields.append(v)
        lanes=[]
        starts=[0]
        for v in fields: starts.append(starts[-1]+v)
        for i in range(8):
            s=starts[i]
            en=(starts[i+1] if i<7 else ps)
            lanes.append(region[s:en])
        print(f"  lanes bytes: {[len(x) for x in lanes]} ib={ib}")
        # suffix bits per distance symbol
        sbs=[(s>>3)&31 for s in dsyms]
        low3=[s&7 for s in dsyms]
        print(f"  suffix_bits needed: {sbs} total={sum(sbs)}")
        # read suffix i from lane i%8 LSB-first, tracking bit pos per lane
        bitpos=[0]*8
        suffixes=[]
        for i,sb in enumerate(sbs):
            lane=(i%8)
            val=0
            for b in range(sb):
                byteidx=bitpos[lane]//8; bitoff=bitpos[lane]%8
                if byteidx>=len(lanes[lane]):
                    print(f"  SUFFIX-OVERRUN dist{i} lane{lane} need bit {bitpos[lane]} have {len(lanes[lane])*8}")
                    val=None; break
                val |= (((lanes[lane][byteidx]>>bitoff)&1)<<b)
                bitpos[lane]+=1
            suffixes.append(val)
        print(f"  suffix values: {suffixes}")
        print(f"  lane bitpos used: {bitpos} (bytes avail {[len(x)*8 for x in lanes]})")
        # reconstruct distances
        dists=[]
        for sb,l3,suf in zip(sbs,low3,suffixes):
            if suf is None: dists.append(None)
            else: dists.append((8<<sb)+l3+8*suf-7)
        print(f"  distances: {dists}")
        # replay tokens
        start=len(out)
        if len(out)==0:
            # first-byte rule S4.1
            out.append(lits[0]); litcur=1
        else:
            litcur=0
        lencur=0; distcur=0
        ok=True
        for ti,t in enumerate(toks):
            lit_short=(t>>6)&3; new_dist=(t>>5)&1
            if new_dist:
                len_short=t&31; len_limit=31
                d=dists[distcur] if distcur<len(dists) else None
                if d is None: print(f"  tok{ti}: distance exhausted"); ok=False; break
                distcur+=1
                sel=4
            else:
                rep=(t>>3)&3; len_short=t&7; len_limit=7
                d=recent[rep]; sel=rep
            lrun, _ = decode_len(lit_short,3,lb,lencur) if lit_short==3 else (lit_short,lencur)
            if lit_short==3:
                lrun,lencur=decode_len(lit_short,3,lb,lencur)
            mcode,lencur2=decode_len(len_short,len_limit,lb,lencur)
            if len_short==len_limit:
                mcode,lencur=decode_len(len_short,len_limit,lb,lencur)
            else:
                mcode=len_short
            mlen_=mcode+2
            # clamp to block decoded_size (terminator token overshoot)
            room = start+ds-len(out)
            lr = min(lrun, room)
            out += lits[litcur:litcur+lr]; litcur+=lrun  # cursor advances past all (C18 counts all)
            room = start+ds-len(out)
            mr = min(mlen_, room)
            # copy match (byte-by-byte forward for overlap)
            if d is None or d==0 or d>len(out):
                print(f"  tok{ti}: bad distance {d} outlen={len(out)}"); ok=False; break
            for k in range(mr):
                out.append(out[len(out)-d])
            # move to front
            for j in range(min(sel,3),0,-1):
                recent[j]=recent[j-1]
            recent[0]=d
            print(f"  tok{ti}=0x{t:02x} lit={lrun} new={new_dist} d={d} mlen={mlen_} outlen={len(out)}")
        print(f"  block out {len(out)-start} vs ds {ds} litcur {litcur}/{litc} distcur {distcur}/{dc} lencur {lencur}/{len(lb)} recent={recent} {'OK' if ok else 'FAIL'}")
        pos+=fo+10; blk+=1
    return bytes(out)

if __name__=="__main__":
    out=run(sys.argv[1])
    if len(sys.argv)>2:
        ref=open(sys.argv[2],'rb').read()
        print(f"COMPARE vs {sys.argv[2]}: out={len(out)} ref={len(ref)} match={out==ref}")
        if out!=ref:
            for i,(a,b) in enumerate(zip(out,ref)):
                if a!=b:
                    print(f"  first diff at {i}: got {a:02x} want {b:02x}")
                    break
