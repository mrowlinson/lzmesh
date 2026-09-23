#!/usr/bin/env python3
import subprocess, os, sys
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/repeatdist"
sys.path.insert(0,D)
from parse import parse, u16, u32

def dump(tag):
    out=f"{D}/_s_{tag}.lz"
    r=parse(out,verbose=False)
    b=r["bytes"]
    for (blk,typ,pos,tot,info) in r["blocks"]:
        if typ!="COMP": continue
        ds=info["decoded_size"]; bo=info["bo"]; fo=info["fo"]
        print(f"--- {tag} blk{blk} dec={ds} bo={bo} fo={fo} ---")
        print(f"hdr: {b[pos:pos+9].hex(' ')}")
        br=b[pos+9:pos+bo]
        print(f"byte_region[{len(br)}]: {br.hex(' ')}")
        bs=b[pos+bo:pos+fo]
        print(f"bitstream[{len(bs)}]: {bs.hex(' ')}")
        fb=pos+fo
        print(f"footer: {b[fb:fb+10].hex(' ')} flags=0x{u16(b,fb):04x} tkn={u16(b,fb+2)} lnc={u16(b,fb+4)} litc={u16(b,fb+6)} disc={u16(b,fb+8)}")
        # byte-region cursor walk in substream order
        fl=u16(b,fb); modes=[(fl>>(3*i))&7 for i in range(4)]
        counts=[u16(b,fb+6),u16(b,fb+2),u16(b,fb+4),u16(b,fb+8)]
        names=["lit","tok","len","dist"]
        cur=0
        for i in range(4):
            m=modes[i]; c=counts[i]
            if m==0: taken=br[cur:cur+c] if c else b""
            elif m==1: taken=br[cur:cur+1] if c else b""
            else: taken=b"<huffman>"
            print(f"  {names[i]} mode={m} count={c} bytes={taken.hex(' ') if isinstance(taken,bytes) else taken}")
            if m==0: cur+=c
            elif m==1 and c>0: cur+=1
        print(f"  cursor_end={cur} br_len={len(br)} match={cur==len(br)}")
        # decode distance symbol if REPEAT/RAW with small count
        # distance symbol layout: suffix_bits=sym>>3, low3=sym&7
        # for REPEAT dist count 1: symbol is the 1 byte
        if modes[3] in (0,1) and counts[3]>0:
            # find dist bytes
            # recompute offset
            cur2=0
            for i in range(3):
                m=modes[i]; c=counts[i]
                if m==0: cur2+=c
                elif m==1 and c>0: cur2+=1
            if modes[3]==1:
                sym=br[cur2]
                print(f"  dist_sym=0x{sym:02x} suffix_bits={sym>>3} low3={sym&7}")
                # distance formula check needs suffix; suffix from lanes
                # show lane payload bytes
                if len(bs)>0:
                    ib=bs[-1]>>3
                    idx_sz=max(4,(7*ib+12)//8)
                    pay=bs[:len(bs)-idx_sz]
                    print(f"  ib={ib} idx_sz={idx_sz} payload[{len(pay)}]={pay.hex(' ')} idx={bs[len(bs)-idx_sz:].hex(' ')}")
            else:
                syms=br[cur2:cur2+counts[3]]
                print(f"  dist_syms={syms.hex(' ')}")
                for s in syms[:8]:
                    print(f"    0x{s:02x} sb={s>>3} low3={s&7}")

if __name__=="__main__":
    for t in sys.argv[1:]:
        dump(t)
