#!/usr/bin/env python3
"""Hash collision test: same 8-byte prefix at two distances, recent short vs far long."""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/levelparse")
from trap_gen import compare
import random

def hash_test(seed=200, recent_len=10, far_len=30, recent_dist=25, far_dist=120):
    random.seed(seed)
    anchor=(b"HASHTEST123456"*25)[:300]
    pattern=bytes(random.randrange(256) for _ in range(far_len+8))
    # Build: anchor + prefix + F (far_len) + gap1 + R (recent_len) + gap2 + P (far_len) + suffix
    # Distances: P at pos Pp, F at Pf, R at Pr. Want Pp-Pf=far_dist, Pp-Pr=recent_dist.
    # So Pr = Pp - recent_dist, Pf = Pp - far_dist.
    # Layout: ... F (far_len) ... gapA ... R (recent_len) ... gapB ... P (far_len)
    # Pp - Pr = recent_len? No: Pr is start of R, Pp start of P. Pp-Pr = recent_len + len(gapB) = recent_dist -> gapB = recent_dist - recent_len.
    # Pp-Pf = far_len + len(gapA) + recent_len + len(gapB) = far_dist -> gapA = far_dist - far_len - recent_len - gapB.
    gapB=recent_dist-recent_len
    gapA=far_dist-far_len-recent_len-gapB
    if gapB<5 or gapA<5:
        print(f"seed={seed} gaps negative gapA={gapA} gapB={gapB}, skip")
        return None
    prefix=bytes(random.randrange(256) for _ in range(80))
    F=pattern[:far_len]
    # R: pattern[:recent_len] (first 8 same as F and P), then ensure diverges after recent_len (but R len is recent_len, so next byte is gapB random, likely diverges)
    R=pattern[:recent_len]
    gapA_b=bytes(random.randrange(256) for _ in range(gapA))
    # ensure gapA doesn't accidentally extend F: gapA[0] != pattern[far_len] (if far_len < len(pattern))
    if far_len < len(pattern):
        while gapA_b[0]==pattern[far_len]:
            gapA_b=bytes([random.randrange(256)])+gapA_b[1:]
    gapB_b=bytes(random.randrange(256) for _ in range(gapB))
    # ensure gapB[0] != pattern[recent_len] to limit R to recent_len (R's match at P should be recent_len, not longer via gapB)
    # Actually R's match length at P: P=pattern[:far_len], R=pattern[:recent_len] + gapB. After recent_len, P[recent_len]=pattern[recent_len], gapB[0] random. Ensure differ.
    while gapB_b[0]==pattern[recent_len]:
        gapB_b=bytes([random.randrange(256)])+gapB_b[1:]
    P=pattern[:far_len]
    suffix=bytes(random.randrange(256) for _ in range(40))
    data=anchor+prefix+F+gapA_b+R+gapB_b+P+suffix
    # verify distances
    Pp=len(anchor+prefix+F+gapA_b+R+gapB_b)
    Pf=len(anchor+prefix)
    Pr=len(anchor+prefix+F+gapA_b)
    assert Pp-Pr==recent_dist, f"{Pp-Pr}!={recent_dist}"
    assert Pp-Pf==far_dist, f"{Pp-Pf}!={far_dist}"
    print(f"seed={seed} recent {recent_len}@{recent_dist} far {far_len}@{far_dist} Pp={Pp}")
    r=compare(data,f"hash-s{seed}-r{recent_len}@{recent_dist}-f{far_len}@{far_dist}")
    return r

if __name__=="__main__":
    for s in [200,201,202]:
        hash_test(seed=s, recent_len=10, far_len=30, recent_dist=25, far_dist=120)
        print()
    hash_test(seed=210, recent_len=12, far_len=40, recent_dist=30, far_dist=150)
    print()
    hash_test(seed=211, recent_len=9, far_len=25, recent_dist=20, far_dist=100)
