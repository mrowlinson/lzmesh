#!/usr/bin/env python3
"""Rep0 short threshold: 2..8 at rep0, L1 vs L5."""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/levelparse")
from trap_gen import compare
import random

def rep0_short(mlen, seed=500):
    random.seed(seed)
    anchor=(b"REP0SHORT12345"*25)[:300]
    # Establish rep0=20: place 20-byte pattern, then 20 copy to set rep0=20? Actually need match at 20.
    # Simpler: use period 20: 40 bytes period 20 -> match 20@20 sets rep0=20.
    pat20=bytes(random.randrange(256) for _ in range(20))
    base=anchor+pat20+pat20  # second 20 matches first at dist20
    # gap 30 random
    gap=bytes(random.randrange(256) for _ in range(30))
    base2=base+gap
    # target: mlen bytes from 20-back (rep0=20)
    # After gap, rep0 should still be 20? Recent after base matches: t0 anchor, t1 20@20 -> recent=[20,...]. Gap lits don't change recent. So rep0=20 at target.
    # Target src = len(base2)-20
    src=len(base2)-20
    # need mlen bytes from src, but ensure no longer accidental: byte after target (suffix[0]) != byte after src (src+mlen)
    # src+mlen is within gap or base? src is gap[10:]? gap 30, src = len(base)+10. src+mlen for mlen<=8 is within gap (10+8=18<30). Good.
    # suffix first byte must differ from gap[10+mlen]
    suffix=bytes(random.randrange(256) for _ in range(50))
    # target bytes = base2[src:src+mlen]
    targ=base2[src:src+mlen]
    # ensure suffix[0] != base2[src+mlen] to limit length
    while suffix[0]==base2[src+mlen]:
        suffix=bytes([random.randrange(256)])+suffix[1:]
    # also ensure hash doesn't find longer elsewhere? targ random from gap, unlikely elsewhere. Good.
    data=base2+targ+suffix
    print(f"\n--- rep0 mlen={mlen} src={src} targ_start={len(base2)} ---")
    print(f"  targ={targ.hex()} src_bytes={base2[src:src+8].hex()}")
    r=compare(data,f"rep0-{mlen}")
    if r:
        s1,s5,s9,_,_,_=r
        # find match at dist 20 covering targ? Check for dist 20 with mlen
        f1=any(d==20 and ml==mlen for (_,ml,d,_,_,_,_) in s1)
        f5=any(d==20 and ml==mlen for (_,ml,d,_,_,_,_) in s5)
        # also check any rep0 (new=0 rep=0) with dist 20?
        r1=[(ml,d,nd,rep) for (_,ml,d,nd,rep,_,_) in s1 if d==20]
        r5=[(ml,d,nd,rep) for (_,ml,d,nd,rep,_,_) in s5 if d==20]
        print(f"  FOUND {mlen}@20: L1={f1} {r1} L5={f5} {r5}")
        return (f1,f5)
    return None

if __name__=="__main__":
    for L in [2,3,4,5,6,7,8]:
        rep0_short(L, seed=500+L)
