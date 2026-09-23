#!/usr/bin/env python3
"""u5.py — U5: gap2 deferral (rep0-L2 @ P+2 vs fresh M_p (dc,L) @ P).
Layout: ladder (rep0=40) + M_p (dc) + Mp2 plant [262,262+L2)=X[2:].
Verdict: GAP2 (m0=P+2, rep0) / TAKE (m0=P) / OTHER. Differential vs nocomp."""
import random, subprocess, sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/freshfrac2")
from u2 import enc, decide_full, slot_of, P
from ff2full import replay_full
D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/freshfrac2"
LOG = open(f"{D}/u5_raw.log", "w")

def pick(*forbid):
    v = 0
    while v in forbid: v += 1
    return v

def build5(dc, L, L2, seed):
    r = random.Random(seed)
    tot = P + 2 + L2 + 2 + 16
    XLEN = 2 + L2 + 2
    if dc == 8:
        X = [(0xA0 + (i % 8)) for i in range(XLEN)]
        X[L] = 0xBB
    else:
        X = [0xA0 + i for i in range(XLEN)]
    b = bytearray(r.randrange(0x00, 0x20) for _ in range(tot))
    for i, v in enumerate(X): b[P + i] = v
    if dc == 8:
        for i in range(min(L, 8)): b[P - 8 + i] = X[i]
        if b[P - 8 + L] == X[L]: b[P - 8 + L] ^= 0x01
        if b[P - 9] == b[P - 1]: b[P - 9] ^= 0x01
    else:
        for i in range(L): b[P - dc + i] = X[i]
        if b[P - dc + L] == X[L]: b[P - dc + L] ^= 0x01
        if b[P - dc - 1] == b[P - 1]: b[P - dc - 1] ^= 0x01
    # Mp2 plant (rep0=40)
    for i in range(L2): b[262 + i] = X[2 + i]
    if b[262 + L2] == X[2 + L2]: b[262 + L2] ^= 0x01
    # ladder G0..G3 d60/70/80/40 LAST
    for st, dd in zip([280, 285, 290, 295], [60, 70, 80, 40]):
        for i in range(5): b[st - dd + i] = b[st + i]
    return bytes(b)

def nocomp5(dc, L, L2, seed):
    bb = bytearray(build5(dc, L, L2, seed))
    rr = random.Random(1000 + seed)
    for i in range(L2):
        v = rr.randrange(0x1F)
        if v == bb[262 + i - 1]: v = (v + 1) & 0x1F
        bb[262 + i] = v
    return bytes(bb)

def run(dc, L, L2, seeds=200, need=5):
    prs = []
    for seed in range(seeds):
        if len(prs) >= need: break
        dt = build5(dc, L, L2, seed)
        ee = enc(dt)
        vp, infp, ddp, _, recp = decide_full(ee, dt)
        if slot_of(recp, dc) != "new" and vp != "NOALIGN": pass
        outp, infop = replay_full(ee)
        if outp != dt: continue
        mp2 = None; dd2 = None; nw2 = None
        for e in infop:
            if e[0] == "raw": continue
            for t in e[1]:
                if "ti" not in t: continue
                if t["out_lit0"] == P:
                    mp2 = t["out_m0"]; dd2 = t["dist"]; nw2 = t["new"]
        if mp2 is None: continue
        if slot_of(recp, dc) != "new": continue
        dn = nocomp5(dc, L, L2, seed)
        vn, infn, ddn, _, recn = decide_full(enc(dn), dn)
        if vn != "TAKE" or ddn != dc or slot_of(recn, dc) != "new": continue
        if mp2 == P + 2: prs.append((seed, f"GAP2(d{dd2}{'n' if nw2 else 'r'})", infp, infn))
        elif mp2 == P: prs.append((seed, "TAKE", infp, infn))
        else: prs.append((seed, f"OTHER(m0={mp2})", infp, infn))
    return prs

def show(tag, prs):
    ng = sum(1 for p in prs if p[1].startswith("GAP2"))
    nt = sum(1 for p in prs if p[1] == "TAKE")
    if not prs: line = f"{tag}: FAIL-nopair"
    elif ng == len(prs): line = f"{tag}: {prs[0][1]} {ng}/{len(prs)} P:{prs[0][2]} N:{prs[0][3]}"
    elif nt == len(prs): line = f"{tag}: TAKE {nt}/{len(prs)} P:{prs[0][2]} N:{prs[0][3]}"
    else: line = f"{tag}: MIXED GAP2={ng} TAKE={nt} " + " ".join(f"s{s}:{v}" for s, v, _, _ in prs)
    print(line, flush=True); LOG.write(line + "\n")

print("== gap2 dc64 L20 ==", flush=True)
for L2 in [21, 22, 24, 26, 28, 30, 32, 36]:
    show(f"dc64 L20 L2={L2}", run(64, 20, L2))
print("== gap2 dc64 L10/30 spot ==", flush=True)
for L, L2 in [(10, 12), (10, 18), (10, 26), (30, 32), (30, 38), (30, 46)]:
    show(f"dc64 L{L} L2={L2}", run(64, L, L2))
print("== gap2 dc8 L20 ==", flush=True)
for L2 in [22, 26, 30, 36]:
    show(f"dc8 L20 L2={L2}", run(8, 20, L2))
LOG.close()
