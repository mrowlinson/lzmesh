#!/usr/bin/env python3
"""u2m3.py — d8 L6,7,8 via ladder-to-292 + distinct-X (no S_p in plants).
Ladder: G0 [277,282) d53; G1 [282,287) d52; G2 [287,292) d51. Ends at 292.
Then fuzz chain 292->300 (dense short tokens). M_p (d8) fresh (8 never in recent).
Predict (R*~2): L6,7 LAZY; L8 NOLAZY boundary."""
import random, sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/freshfrac2")
from u2 import enc, decide_full, slot_of, P
D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/freshfrac2"
LOG = open(f"{D}/u2/u2m3_raw.log", "w")

def pick(*forbid):
    v = 0
    while v in forbid: v += 1
    return v

def build8(L, seed, margin=8):
    assert L <= 8
    L2 = L + margin
    q = P + 1 - 128
    r = random.Random(seed)
    tot = P + L2 + 2 + 16
    b = bytearray(r.randrange(0x00, 0x20) for _ in range(tot))
    X = [0xA0 + i for i in range(L2 + 2)]
    for i, v in enumerate(X): b[P + i] = v
    for i in range(L): b[P - 8 + i] = X[i]
    if b[P - 8 + L] == X[L]: b[P - 8 + L] ^= 0x01
    for i in range(L2): b[q + i] = X[1 + i]
    if b[q + L2] == X[L2 + 1]: b[q + L2] ^= 0x01
    if b[P - 9] == b[P - 1]: b[P - 9] ^= 0x01
    # ladder-to-292
    b[229] = pick(b[281], b[282])
    b[235] = pick(b[286], b[287])
    b[276] = pick(b[223])
    for i in range(5): b[224 + i] = b[277 + i]
    for i in range(5): b[230 + i] = b[282 + i]
    for i in range(5): b[236 + i] = b[287 + i]
    return bytes(b)

def nocomp8(L, seed, margin=8):
    bb = bytearray(build8(L, seed, margin))
    q = P + 1 - 128
    rr = random.Random(1000 + seed)
    for i in range(L + margin):
        v = rr.randrange(0x1F)
        if v == bb[q + i - 1]: v = (v + 1) & 0x1F
        bb[q + i] = v
    return bytes(bb)

for L in [6, 7, 8]:
    prs = []
    for seed in range(500):
        if len(prs) >= 5: break
        dt = build8(L, seed)
        vp, infp, ddp, _, recp = decide_full(enc(dt), dt)
        if vp not in ("TAKE", "DEFER") or slot_of(recp, 8) != "new": continue
        dn = nocomp8(L, seed)
        vn, infn, ddn, _, recn = decide_full(enc(dn), dn)
        if vn not in ("TAKE", "DEFER") or slot_of(recn, 8) != "new": continue
        if vn != "TAKE" or ddn != 8:
            prs.append((seed, f"ODD(n={vn}/{ddn})", infp, infn)); continue
        if vp == "TAKE" and ddp == 8: prs.append((seed, "NOLAZY", infp, infn))
        elif vp == "DEFER": prs.append((seed, "LAZY", infp, infn))
        else: prs.append((seed, f"ODD(p={vp}/{ddp})", infp, infn))
    nl = sum(1 for p in prs if p[1] == "LAZY")
    nn = sum(1 for p in prs if p[1] == "NOLAZY")
    if not prs: line = f"d8 L{L}: FAIL-nopair"
    elif nl == len(prs): line = f"d8 L{L}: LAZY {nl}/{len(prs)} P:{prs[0][2]} N:{prs[0][3]}"
    elif nn == len(prs): line = f"d8 L{L}: NOLAZY {nn}/{len(prs)} P:{prs[0][2]} N:{prs[0][3]}"
    else: line = f"d8 L{L}: MIXED LAZY={nl} NOLAZY={nn} " + " ".join(f"s{s}:{v}" for s, v, _, _ in prs)
    print(line, flush=True); LOG.write(line + "\n")
LOG.close()
