#!/usr/bin/env python3
"""u2m.py — U2 margin sweeps: (A) d64 L20 m=8..48; (B) d1 L20 m=1..8;
(C) d8 no-ladder L5..14 (margin 8). Differential pairs (fresh M_p required)."""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/freshfrac2")
from u2 import build, build_nocomp, enc, decide_full, slot_of, D2MAP
D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/freshfrac2"
LOG = open(f"{D}/u2/u2m_raw.log", "w")

def sweep(d, L, margins, ladder=True, seeds=300, need=5):
    for m in margins:
        pairs = []
        for seed in range(seeds):
            if len(pairs) >= need: break
            dt = build(d, L, seed, margin=m, ladder=ladder)
            vp, infp, ddp, _, recp = decide_full(enc(dt), dt)
            if vp not in ("TAKE", "DEFER") or slot_of(recp, d) != "new": continue
            dn = build_nocomp(d, L, seed, margin=m, ladder=ladder)
            vn, infn, ddn, _, recn = decide_full(enc(dn), dn)
            if vn not in ("TAKE", "DEFER") or slot_of(recn, d) != "new": continue
            if vn != "TAKE" or ddn != d:
                pairs.append((seed, f"ODD(n={vn}/{ddn})", infp, infn)); continue
            if vp == "TAKE" and ddp == d: pairs.append((seed, "NOLAZY", infp, infn))
            elif vp == "DEFER": pairs.append((seed, "LAZY", infp, infn))
            else: pairs.append((seed, f"ODD(p={vp}/{ddp})", infp, infn))
        nl = sum(1 for p in pairs if p[1] == "LAZY")
        nn = sum(1 for p in pairs if p[1] == "NOLAZY")
        if not pairs: line = f"d{d} L{L} m{m}: FAIL-nopair"
        elif nl == len(pairs): line = f"d{d} L{L} m{m}: LAZY {nl}/{len(pairs)} P:{pairs[0][2]} N:{pairs[0][3]}"
        elif nn == len(pairs): line = f"d{d} L{L} m{m}: NOLAZY {nn}/{len(pairs)} P:{pairs[0][2]} N:{pairs[0][3]}"
        else:
            det = " ".join(f"s{s}:{v}" for s, v, _, _ in pairs)
            line = f"d{d} L{L} m{m}: MIXED LAZY={nl} NOLAZY={nn} {det}"
        print(line, flush=True); LOG.write(line + "\n")

print("== A d64 L20 margin ==", flush=True)
sweep(64, 20, [8, 12, 16, 20, 24, 28, 32, 40, 48])
print("== B d1 L20 margin ==", flush=True)
sweep(1, 20, [1, 2, 3, 4, 5, 6, 7, 8])
print("== C d8 noladder L5..14 ==", flush=True)
for L in range(5, 15):
    sweep(8, L, [8], ladder=False, seeds=1000, need=5)
LOG.close()
