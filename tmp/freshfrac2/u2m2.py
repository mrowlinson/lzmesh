#!/usr/bin/env python3
"""u2m2.py — (A2) d64 rule-shape: (L7,m1),(L8,m48),(L5,m0),(L5,m-3);
(C2) d8 distinct-X L6,7,8 no-ladder (1000 seeds)."""
import random, sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/freshfrac2")
from u2 import build, build_nocomp, enc, decide_full, slot_of, D2MAP, P
D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/freshfrac2"
LOG = open(f"{D}/u2/u2m2_raw.log", "w")

def pairs(d, L, m, ladder=True, seeds=300, need=5, builder=None):
    B = builder or (lambda dd, LL, ss: build(dd, LL, ss, margin=m, ladder=ladder))
    def BN(dd, LL, ss):
        import random as _r
        bb = bytearray(B(dd, LL, ss))
        qq = P + 1 - D2MAP[dd]
        rr = _r.Random(1000 + ss)
        for i in range(LL + m):
            v = rr.randrange(0x1F)
            if v == bb[qq + i - 1]: v = (v + 1) & 0x1F
            bb[qq + i] = v
        return bytes(bb)
    out = []
    for seed in range(seeds):
        if len(out) >= need: break
        dt = B(d, L, seed)
        vp, infp, ddp, _, recp = decide_full(enc(dt), dt)
        if vp not in ("TAKE", "DEFER") or slot_of(recp, d) != "new": continue
        dn = BN(d, L, seed)
        vn, infn, ddn, _, recn = decide_full(enc(dn), dn)
        if vn not in ("TAKE", "DEFER") or slot_of(recn, d) != "new": continue
        if vn != "TAKE" or ddn != d:
            out.append((seed, f"ODD(n={vn}/{ddn})", infp, infn)); continue
        if vp == "TAKE" and ddp == d: out.append((seed, "NOLAZY", infp, infn))
        elif vp == "DEFER": out.append((seed, "LAZY", infp, infn))
        else: out.append((seed, f"ODD(p={vp}/{ddp})", infp, infn))
    return out

def show(tag, prs):
    nl = sum(1 for p in prs if p[1] == "LAZY")
    nn = sum(1 for p in prs if p[1] == "NOLAZY")
    if not prs: line = f"{tag}: FAIL-nopair"
    elif nl == len(prs): line = f"{tag}: LAZY {nl}/{len(prs)} P:{prs[0][2]} N:{prs[0][3]}"
    elif nn == len(prs): line = f"{tag}: NOLAZY {nn}/{len(prs)} P:{prs[0][2]} N:{prs[0][3]}"
    else: line = f"{tag}: MIXED LAZY={nl} NOLAZY={nn} " + " ".join(f"s{s}:{v}" for s, v, _, _ in prs)
    print(line, flush=True); LOG.write(line + "\n")

print("== A2 d64 rule shape ==", flush=True)
for L, m in [(7, 1), (8, 48), (5, 0)]:
    show(f"d64 L{L} m{m}", pairs(64, L, m))

# C2: distinct-X d8 (only valid L<=8: no S_p overlap)
def build_d8distinct(d, L, seed, margin=8, ladder=False):
    assert d == 8 and L <= 8
    from u2 import MARGIN
    L2 = L + margin
    q = P + 1 - 128
    r = random.Random(seed)
    tot = P + L2 + 2 + 16
    b = bytearray(r.randrange(0x00, 0x20) for _ in range(tot))
    X = [0xA0 + i for i in range(L2 + 2)]  # fully distinct
    for i, v in enumerate(X): b[P + i] = v
    for i in range(L): b[P - 8 + i] = X[i]  # S_p, no overlap (L<=8)
    if b[P - 8 + L] == X[L]: b[P - 8 + L] ^= 0x01
    for i in range(L2): b[q + i] = X[1 + i]
    if b[q + L2] == X[L2 + 1]: b[q + L2] ^= 0x01
    if b[P - 9] == b[P - 1]: b[P - 9] ^= 0x01
    return bytes(b)

print("== C2 d8 distinct-X noladder ==", flush=True)
for L in [6, 7, 8]:
    show(f"d8d L{L} m8", pairs(8, L, 8, ladder=False, seeds=1000, need=5,
                               builder=lambda dd, LL, ss, m=8: build_d8distinct(dd, LL, ss, m, False)))
LOG.close()
