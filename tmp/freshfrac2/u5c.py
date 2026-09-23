#!/usr/bin/env python3
"""u5c.py — gap1-rep0 floor: rep0-L2 @ P+1 vs M_p (d64-10) @ P.
Plant [261,261+L2)=X[1:]. L2 in {9,10,11,12}. Predict floor~0 (cf gap2)."""
import random, sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/freshfrac2")
from u2 import enc, decide_full, slot_of, P
from ff2full import replay_full
D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/freshfrac2"
LOG = open(f"{D}/u5c_raw.log", "w")

def build5c(L2, seed):
    L = 10
    r = random.Random(seed)
    tot = P + 1 + L2 + 2 + 16
    XLEN = max(L, 1 + L2) + 2
    X = [0xA0 + i for i in range(XLEN)]
    b = bytearray(r.randrange(0x00, 0x20) for _ in range(tot))
    for i, v in enumerate(X): b[P + i] = v
    for i in range(L): b[P - 64 + i] = X[i]
    if b[P - 64 + L] == X[L]: b[P - 64 + L] ^= 0x01
    if b[P - 65] == b[P - 1]: b[P - 65] ^= 0x01
    for i in range(L2): b[261 + i] = X[1 + i]
    if b[261 + L2] == X[1 + L2]: b[261 + L2] ^= 0x01
    for st, dd in zip([280, 285, 290, 295], [60, 70, 80, 40]):
        for i in range(5): b[st - dd + i] = b[st + i]
    return bytes(b)

def nocomp5c(L2, seed):
    bb = bytearray(build5c(L2, seed))
    rr = random.Random(1000 + seed)
    for i in range(L2):
        v = rr.randrange(0x1F)
        if v == bb[261 + i - 1]: v = (v + 1) & 0x1F
        bb[261 + i] = v
    return bytes(bb)

def recent_at_P(info):
    recent = [1, 1, 1, 1]
    for e in info:
        if e[0] == "raw": continue
        _, toks, _ = e
        for t in toks:
            if "ti" not in t: continue
            if t["out_lit0"] >= P: return recent
            sel = 4 if t["new"] else t["rep"]
            for j in range(min(sel, 3), 0, -1): recent[j] = recent[j - 1]
            recent[0] = t["dist"]
    return recent

for L2 in [4, 6, 7, 8]:
    prs = []
    for seed in range(200):
        if len(prs) >= 5: break
        dt = build5c(L2, seed)
        ee = enc(dt)
        outp, infop = replay_full(ee)
        if outp != dt: continue
        if recent_at_P(infop) != [40, 80, 70, 60]: continue
        mp = next((t for e in infop if e[0] != "raw" for t in e[1]
                   if "ti" in t and t["out_lit0"] == P), None)
        if mp is None: continue
        dn = nocomp5c(L2, seed)
        vn, infn, ddn, _, recn = decide_full(enc(dn), dn)
        if vn != "TAKE" or ddn != 64 or slot_of(recn, 64) != "new": continue
        pinf = (f"tok{mp['ti']}={mp['tok']}/{'n' if mp['new'] else 'r'+str(mp['rep'])}"
                f"/d{mp['dist']}/m{mp['out_m0']}+{mp['match_len']}/l{mp['lit_run']}")
        if mp["out_m0"] == P + 1 and mp["dist"] == 40: prs.append((seed, "GAP1", pinf, infn))
        elif mp["out_m0"] == P: prs.append((seed, "TAKE", pinf, infn))
        else: prs.append((seed, f"OTHER(m{mp['out_m0']}/d{mp['dist']})", pinf, infn))
    ng = sum(1 for p in prs if p[1] == "GAP1")
    nt = sum(1 for p in prs if p[1] == "TAKE")
    if not prs: line = f"L2={L2}: FAIL-nopair"
    elif ng == len(prs): line = f"L2={L2}: GAP1 {ng}/{len(prs)} P:{prs[0][2]} N:{prs[0][3]}"
    elif nt == len(prs): line = f"L2={L2}: TAKE {nt}/{len(prs)} P:{prs[0][2]} N:{prs[0][3]}"
    else: line = f"L2={L2}: MIXED GAP1={ng} TAKE={nt} " + " ".join(f"s{s}:{v}" for s, v, _, _ in prs)
    print(line, flush=True); LOG.write(line + "\n")
LOG.close()
