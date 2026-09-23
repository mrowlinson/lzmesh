#!/usr/bin/env python3
"""Rep1 short: L1 misses, L5 finds?"""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/levelparse")
from trap_gen import compare
import random

def rep1_short(mlen, seed=600):
    random.seed(seed)
    anchor=(b"REP1SHORT12345"*25)[:300]
    # Set recent=[D0=20, D1=40]: need two matches: first 40@40? Actually to get [20,40], emit 40 then 20 (most recent last).
    # D1=40: P40 (30) + gap10 + copy20 -> dist 40? P40 30 + gap10 =40, copy at +40, dist40. Good.
    # D0=20: period20 40 bytes -> dist20.
    P40=bytes(random.randrange(256) for _ in range(30))
    base=anchor
    base+=P40+bytes(random.randrange(256) for _ in range(10))+P40[:20]  # 20@40
    pat20=bytes(random.randrange(256) for _ in range(20))
    base+=pat20+pat20  # 20@20, recent now [20,40,...]
    gap=bytes(random.randrange(256) for _ in range(30))
    base2=base+gap
    # target: mlen at D1=40 (rep1). src = len(base2)-40
    src=len(base2)-40
    targ=base2[src:src+mlen]
    suffix=bytes(random.randrange(256) for _ in range(50))
    while suffix[0]==base2[src+mlen]:
        suffix=bytes([random.randrange(256)])+suffix[1:]
    data=base2+targ+suffix
    print(f"\n--- rep1 mlen={mlen} src={src} targ={len(base2)} ---")
    r=compare(data,f"rep1-{mlen}")
    if r:
        s1,s5,s9,_,_,_=r
        # find dist40
        r1=[(ml,d,nd,rep) for (_,ml,d,nd,rep,_,_) in s1 if d==40]
        r5=[(ml,d,nd,rep) for (_,ml,d,nd,rep,_,_) in s5 if d==40]
        print(f"  dist40: L1={r1} L5={r5}")
    return r

if __name__=="__main__":
    for L in [3,4,5,6,8,12]:
        rep1_short(L, seed=600+L)
