#!/usr/bin/env python3
import subprocess, os, sys, random
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/repeatdist"
sys.path.insert(0,D)
from parse import parse, u16
ENC=D+"/enc"

def gen_cycle(dist_set, n_copies=20, copy_len=30, sep_len=5, seed=1):
    rnd=random.Random(seed)
    # initial random prefix long enough to cover max dist
    pre_len=max(dist_set)+100
    data=bytearray(rnd.randrange(256) for _ in range(pre_len))
    # ensure prefix has no long self-matches? random is fine
    for i in range(n_copies):
        d=dist_set[i % len(dist_set)]
        cur=len(data)
        src=cur-d
        assert src>=0
        # copy copy_len bytes from src
        # need src+copy_len <= cur (true if d>=copy_len; if d<copy_len, overlapping copy still ok? use slice)
        chunk=bytes(data[src:src+copy_len])
        # if overlapping and src+copy_len>cur (d<copy_len), need to handle? our d>=57, copy 30, so fine
        data.extend(chunk)
        # separator random (fresh)
        data.extend(bytes(rnd.randrange(256) for _ in range(sep_len)))
    return bytes(data)

def test_case(name, dist_set, n=20, cl=30, sep=5):
    data=gen_cycle(dist_set,n,cl,sep,seed=hash(name)&0xffffffff)
    inp=f"{D}/_c_{name}.bin"; out=f"{D}/_c_{name}.lz"
    open(inp,"wb").write(data)
    p=subprocess.run([ENC,inp,out,"0xE05"],capture_output=True,text=True)
    print(f"{name} dists={dist_set} n={n} cl={cl} sep={sep} inlen={len(data)} {p.stdout.strip()}")
    if not os.path.exists(out) or os.path.getsize(out)==0:
        print("  enc fail"); return
    r=parse(out,verbose=False)
    b=r["bytes"]
    for (blk,typ,pos,tot,info) in r["blocks"]:
        if typ!="COMP":
            print(f"  blk{blk} {typ}"); continue
        print(f"  blk{blk} dec={info['decoded_size']} tkn={info['tkn']} lnc={info['lnc']} litc={info['litc']} disc={info['disc']} modes={info['modes'][:4]} br={info['br']} bs={info['bs']} ib={info['ib']}")
        fb=pos+info["fo"]; fl=u16(b,fb)
        br=b[pos+9:pos+info["bo"]]; bs=b[pos+info["bo"]:pos+info["fo"]]
        # show dist syms if RAW/REPEAT and small
        modes=[(fl>>(3*i))&7 for i in range(4)]
        counts=[u16(b,fb+6),u16(b,fb+2),u16(b,fb+4),u16(b,fb+8)]
        if modes[3] in (0,1) and counts[3]<=40 and counts[3]>0:
            cur=0
            for i in range(3):
                m=modes[i]; c=counts[i]
                if m==0: cur+=c
                elif m==1 and c>0: cur+=1
                else: cur=None; break
            if cur is not None:
                if modes[3]==1:
                    s=br[cur]; print(f"    REPEAT dist_sym=0x{s:02x} sb={s>>3} low={s&7} bs={bs.hex(' ')}")
                else:
                    syms=br[cur:cur+counts[3]]
                    print(f"    RAW dist_syms={syms.hex(' ')}")
                    # histogram
                    from collections import Counter
                    print(f"    hist={Counter(syms)}")
        else:
            print(f"    bs_head={bs[:32].hex(' ')}")

if __name__=="__main__":
    S8=[57,65,73,81,89,97,105,113]  # all 0x18
    test_case("cyc8_20",S8,20,30,5)
    test_case("cyc8_40",S8,40,30,5)
    test_case("cyc5_20",[57,65,73,81,89],20,30,5)
    test_case("cyc4_20",[25,33,41,49],20,30,5)  # 0x10 set? 25->0x10? check: 25->v32 sb2 low0 0x10 yes
