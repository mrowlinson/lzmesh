#!/usr/bin/env python3
# mkAB.py — craft fresh6 A/B inputs (QUESTION-r9-mix1-1).
# A: early-fresh6 (6B repeat i=0/j=16, rest random, no earlier fresh6).
# B: fresh6-free (random, verified zero fresh6 per port def).
# def (lzmesh_h6_has_fresh6, G4-exact): exists j in [2,n-9], i in [0,j-2]
# with s[i:i+6]==s[j:j+6]. both 131072B. seed-pinned. verifies + writes.
import random, sys, hashlib
N = 131072
SEED = 0x9E3779B9

def fresh6_scan(s):
    # returns (found, first_j): check-before-insert ascending (port order)
    seen = {}  # 6gram -> min pos
    n = len(s)
    a = bytes(s[0:6]); b = bytes(s[1:7])
    seen.setdefault(a, 0); seen.setdefault(b, 1)
    for j in range(2, n - 9 + 1):
        g = bytes(s[j:j+6])
        if g in seen and seen[g] + 2 <= j:
            return True, j
        seen.setdefault(g, j)
    return False, -1

def main(outdir):
    rng = random.Random(SEED)
    # B first: random until fresh6-free (expect try 1)
    for t in range(100):
        b = bytearray(rng.randrange(256) for _ in range(N))
        f, j = fresh6_scan(b)
        if not f:
            break
    else:
        sys.exit('B: no fresh6-free draw in 100 tries')
    # A: random + planted repeat at i=0/j=16; resample tail until clean pre-16
    for t in range(100):
        a = bytearray(rng.randrange(256) for _ in range(N))
        a[16:22] = a[0:6]
        f, j = fresh6_scan(a)
        if f and j == 16:
            break
    else:
        sys.exit('A: no clean-early draw in 100 tries')
    fa, ja = fresh6_scan(a)
    fb, jb = fresh6_scan(b)
    assert fa and ja == 16, (fa, ja)
    assert not fb, (fb, jb)
    open(f'{outdir}/A-early6.bin', 'wb').write(a)
    open(f'{outdir}/B-nofresh6.bin', 'wb').write(b)
    for nm, d in (('A', a), ('B', b)):
        print(f'{nm}: len={len(d)} sha8={hashlib.sha256(d).hexdigest()[:8]} '
              f'fresh6={fa if nm=="A" else fb} firstj={ja if nm=="A" else jb}')

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '.')
