#!/usr/bin/env python3
"""Rep0-2 vs hash-20: does L1 take rep0 short (fast path) while L5 takes hash long?"""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/levelparse")
from trap_gen import compare
import random

def rep0_vs_hash(seed=800):
    random.seed(seed)
    anchor=(b"REP0VSHASH1234"*25)[:300]
    # Establish rep0=24: period24 48 bytes
    pat24=bytes(random.randrange(256) for _ in range(24))
    base=anchor+pat24+pat24  # 20? Actually 24@24 sets rep0=24
    # gap 20
    gap1=bytes(random.randrange(256) for _ in range(20))
    base+=gap1
    # Far block F 20 bytes pattern Q
    Q=bytes(random.randrange(256) for _ in range(20))
    Fpos=len(base)
    base+=Q
    gap2=bytes(random.randrange(256) for _ in range(30))
    base+=gap2
    # Now at p, want rep0 (24-back) 2-byte match + hash 20-byte match to F.
    # p = Q (20 bytes, matches F at dist = len(gap2)+20 = 50)
    # rep0 source = p-24. p-24 is within gap2 (since gap2 30, p-24 = gap2[6:]).
    # Need p[0:2] == gap2[6:8], p[2] != gap2[8].
    # Q random, gap2 random, unlikely to satisfy. Force it: set gap2[6:8] = Q[0:2], gap2[8] != Q[2].
    # gap2 is base[Fpos+20 : Fpos+20+30] = base[?]. Modify gap2 bytes in base.
    # base layout: anchor300 + pat24*2 (48) =348, +gap1 20=368, +Q20=388, +gap2 30=418. p=418. p-24=394. 394 is Q[6]? Q at 368-388? Wait recompute.
    # Let's just construct explicitly with positions.
    # Rebuild with explicit control:
    anchor2=(b"REP0VSHASH1234"*25)[:300]
    pat=bytes(random.randrange(256) for _ in range(24))
    # Use fresh random for Q to avoid confusion
    random.seed(seed+1000)
    Q2=bytes(random.randrange(256) for _ in range(20))
    random.seed(seed)  # restore? Actually gap bytes already random; simpler to build all fresh:
    # Build step by step with control:
    out=bytearray(anchor2)
    out.extend(pat)
    out.extend(pat)  # rep0=24
    out.extend(bytes(random.randrange(256) for _ in range(20)))  # gap1
    Fpos2=len(out)
    out.extend(Q2)
    # gap2 30, with controlled bytes at positions for rep0 match:
    # p will be at len(out)+30. p-24 = len(out)+6. That's gap2[6].
    # Need gap2[6:8]==Q2[0:2], gap2[8]!=Q2[2].
    gap2_2=bytearray(random.randrange(256) for _ in range(30))
    gap2_2[6:8]=Q2[0:2]
    while gap2_2[8]==Q2[2]:
        gap2_2[8]=random.randrange(256)
    out.extend(gap2_2)
    ppos=len(out)
    # verify rep0 source
    assert out[ppos-24:ppos-24+2]==Q2[0:2], f"{out[ppos-24:ppos-24+2].hex()} vs {Q2[0:2].hex()}"
    assert out[ppos-24+2]!=Q2[2]
    # p = Q2 (20 bytes)
    out.extend(Q2)
    # suffix: ensure no extension beyond 20 for hash (suffix[0] != byte after F (gap2[0])) and no extension for rep0 (already limited to 2)
    suffix=bytearray(random.randrange(256) for _ in range(40))
    # hash extension: after p's 20, compare suffix[0] vs gap2[0] (byte after F). Ensure differ.
    while suffix[0]==gap2_2[0]:
        suffix[0]=random.randrange(256)
    out.extend(suffix)
    data=bytes(out)
    print(f"seed={seed} Fpos={Fpos2} ppos={ppos} rep0src={ppos-24} rep0bytes={data[ppos-24:ppos-24+4].hex()} Q={Q2[:4].hex()} far_dist={ppos-Fpos2}")
    r=compare(data,f"rep0vshash-s{seed}")
    if r:
        s1,s5,s9,_,_,_=r
        # find token covering ppos: out_before <= ppos < out_after? Actually tokens have out_before/after.
        # Simplify: look for matches with dist 24 (rep0) vs far_dist
        far_dist=ppos-Fpos2
        print(f"  far_dist={far_dist}")
        for nm,s in [("L1",s1),("L5",s5)]:
            print(f"  {nm}: {s}")
    return r

if __name__=="__main__":
    for s in [800,801,802]:
        rep0_vs_hash(s)
        print()
