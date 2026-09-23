#!/usr/bin/env python3
import subprocess, os, sys, random
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/repeatdist"
sys.path.insert(0,D)
from parse import parse, u16
ENC=D+"/enc"
def trial(dist_target, tag):
    # base 600 random, gap to make distance ~ dist_target, copy 600
    # distance = gap_len + 600 (from copy start to base start? actually copy start - base start = 600+gap)
    # want distance = dist_target => gap = dist_target-600
    base_len=600; copy_len=600
    gap=dist_target-base_len
    if gap<0: gap=0
    rnd=random.Random(1234)
    base=bytes(rnd.randrange(256) for _ in range(base_len))
    rnd2=random.Random(999)
    gapb=bytes(rnd2.randrange(256) for _ in range(gap))
    data=base+gapb+base[:copy_len]
    inp=f"{D}/_d_{tag}.bin"; out=f"{D}/_d_{tag}.lz"
    open(inp,"wb").write(data)
    p=subprocess.run([ENC,inp,out,"0xE05"],capture_output=True,text=True)
    encsz=os.path.getsize(out) if os.path.exists(out) else 0
    print(f"--- {tag} want_dist~{dist_target} gap={gap} inlen={len(data)} {p.stdout.strip()} enc={encsz}")
    if encsz==0: return
    r=parse(out,verbose=False)
    b=r["bytes"]
    for (blk,typ,pos,tot,info) in r["blocks"]:
        if typ!="COMP":
            print(f"  blk{blk} {typ}"); continue
        ds=info["decoded_size"]; bo=info["bo"]; fo=info["fo"]
        br=b[pos+9:pos+bo]; bs=b[pos+bo:pos+fo]
        fb=pos+fo; fl=u16(b,fb)
        print(f"  blk{blk} dec={ds} tkn={info['tkn']} lnc={info['lnc']} litc={info['litc']} disc={info['disc']} modes={info['modes'][:4]} br={len(br)} bs={len(bs)}")
        print(f"    br={br[:64].hex(' ')}" + ("..." if len(br)>64 else ""))
        print(f"    bs={bs.hex(' ')}")
        print(f"    footer={b[fb:fb+10].hex(' ')}")
        # if disc small and RAW/REPEAT, show dist syms
        modes=[(fl>>(3*i))&7 for i in range(4)]
        counts=[u16(b,fb+6),u16(b,fb+2),u16(b,fb+4),u16(b,fb+8)]
        if modes[3] in (0,1) and counts[3]<=8 and counts[3]>0:
            cur=0
            for i in range(3):
                m=modes[i]; c=counts[i]
                if m==0: cur+=c
                elif m==1 and c>0: cur+=1
            if modes[3]==1:
                s=br[cur]; print(f"    dist_sym=0x{s:02x} sb={s>>3} low={s&7}")
            else:
                syms=br[cur:cur+counts[3]]
                print(f"    dist_syms={syms.hex(' ')} " + " ".join(f"(sb={s>>3},low={s&7})" for s in syms))
if __name__=="__main__":
    for d in [10,25,33,41,49,57,65,100,200,500,1000,2000,5000,9000]:
        trial(d, f"d{d}")
