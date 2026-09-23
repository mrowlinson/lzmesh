#!/usr/bin/env python3
"""Short-match threshold: lengths 2..12, L1 vs L5 find?"""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/levelparse")
from trap_gen import compare
import random

def short_test(mlen, seed=300, dist=60):
    random.seed(seed)
    anchor=(b"SHORTTEST12345"*25)[:300]
    prefix=bytes(random.randrange(256) for _ in range(80))
    # pattern mlen random
    pattern=bytes(random.randrange(256) for _ in range(max(mlen,8)+4))
    pat=pattern[:mlen]
    # Build: anchor+prefix+pat+gap+pat+suffix, with dist = len(pat)+len(gap) = dist -> gap = dist-mlen
    gap_len=dist-mlen
    if gap_len<8:
        print(f"mlen={mlen} dist={dist} gap negative, skip")
        return None
    gap=bytes(random.randrange(256) for _ in range(gap_len))
    # ensure no accidental extension: gap[0]!=pat[0]? Actually pat appears twice; after first pat, gap[0] should != pat[0]? No, extension after pat: first pat followed by gap, second pat followed by suffix. To limit match to mlen, need byte after first pat (gap[0]) != byte after second pat (suffix[0]).
    suffix=bytes(random.randrange(256) for _ in range(60))
    # ensure gap[0] != suffix[0] to prevent extension beyond mlen? Actually match at second pat compares second pat + suffix vs first pat + gap. After mlen, compare suffix[0] vs gap[0]. Ensure differ.
    while gap[0]==suffix[0]:
        gap=bytes([random.randrange(256)])+gap[1:]
    # also ensure no 8-byte accidental elsewhere? ignore
    data=anchor+prefix+pat+gap+pat+suffix
    Pp=len(anchor+prefix+pat+gap)
    Pf=len(anchor+prefix)
    assert Pp-Pf==dist
    print(f"\n--- mlen={mlen} dist={dist} Pp={Pp} ---")
    r=compare(data,f"short-{mlen}@{dist}")
    if r:
        s1,s5,s9,_,_,_=r
        # did they find mlen@dist?
        f1=any(ml==mlen and d==dist for (_,ml,d,_,_,_,_) in s1)
        f5=any(ml==mlen and d==dist for (_,ml,d,_,_,_,_) in s5)
        # or any match covering Pp? (lit+match crossing Pp?) Simplify: check for dist
        d1=any(d==dist for (_,_,d,_,_,_,_) in s1)
        d5=any(d==dist for (_,_,d,_,_,_,_) in s5)
        print(f"  FOUND mlen@dist: L1={f1} (any@{dist}={d1}) L5={f5} (any={d5})")
        return (f1,f5)
    return None

if __name__=="__main__":
    for L in [2,3,4,5,6,7,8,9,10,12]:
        short_test(L, seed=300+L, dist=60)
    print("\n=== dist 30 ===")
    for L in [4,5,6,8,9]:
        short_test(L, seed=400+L, dist=30)
