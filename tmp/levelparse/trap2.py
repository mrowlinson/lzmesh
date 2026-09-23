#!/usr/bin/env python3
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/levelparse")
from trap_gen import compare
import random
random.seed(1)

def test_short_only():
    # prefix + F + gap + T_short (X+8) + suffix, no N long
    prefix=bytes(random.randrange(256) for _ in range(200))
    pattern=bytes(random.randrange(256) for _ in range(16))
    X=b"\xBB"
    F=X+pattern[:8]
    gap=bytes(random.randrange(256) for _ in range(30))
    T=X+pattern[:8]  # 9 bytes, p has 9-match, p+1 has 8-match (pattern[:8] vs F[1..]? Actually p+1 8 bytes match F[1..]? F=X+8, T=X+8, p+1 8 bytes = pattern[:8] matches F[1..8] length 8)
    suffix=bytes(random.randrange(256) for _ in range(40))
    data=prefix+F+gap+T+suffix
    print(f"short-only total={len(data)} F={F.hex()} T={T.hex()}")
    compare(data,"short-only-9")

def test_p_only_no_q():
    # Make p match 12, q no match (diverge after 4)
    random.seed(2)
    prefix=bytes(random.randrange(256) for _ in range(200))
    # F: X + 12 bytes A
    A=bytes(random.randrange(256) for _ in range(12))
    X=b"\xCC"
    F=X+A
    gap=bytes(random.randrange(256) for _ in range(30))
    # T: X + A[:4] + totally different 20 (so q match only 4, below min)
    B=bytes(random.randrange(256) for _ in range(20))
    # ensure B[:8] != A[1:9] etc to avoid accidental match — random likely distinct
    T=X+A[:4]+B
    suffix=bytes(random.randrange(256) for _ in range(40))
    data=prefix+F+gap+T+suffix
    print(f"p-only total={len(data)}")
    compare(data,"p-only-12-q4")

def test_rep_trap():
    # rep-based: use distance 1 runs to avoid hash issues
    # prefix: 100 random, then run of A*20 (sets rep0=1?), then trap: B + A*30?
    # At p (B), match? B + A*? No recent with B. Hmm need rep matches at p and p+1.
    # Better: establish rep0=8 (period 8), then trap where p has short rep0 match, p+1 long rep0?
    # For rep, p and p+1 share same distance, lengths differ by overlap.
    # Example: recent=8, data at p: 10 bytes matching 8-back, at p+1: 50 bytes matching 8-back.
    # To get short at p, need mismatch after 10 at p, but long at p+1 means mismatch must be at p+10, not affecting p+1? Impossible if same distance: len(p+1) = len(p)-1 normally (shifted). So rep same-dist can't give longer at p+1.
    # Need different reps: p uses rep1 short, p+1 uses rep0 long.
    pass

if __name__=="__main__":
    test_short_only()
    print()
    test_p_only_no_q()
