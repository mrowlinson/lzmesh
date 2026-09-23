#!/usr/bin/env python3
"""u5b.py — U5b: gap2 margin floors. (a) L10 near-ladder (rep0=40, VALID L<=19):
L2 in {9,10,11,12} (margins -1..+2). (b) L20 v2-ladder (rep0=120): L2 in
{19,20,21,22} (margins -1..+2). (c) rep0-dist compare: L10 L2=12 via v2 (d120)."""
import random, subprocess, sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/freshfrac2")
from u2 import enc, decide_full, slot_of, P
from ff2full import replay_full
D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/freshfrac2"
LOG = open(f"{D}/u5b_raw.log", "w")

def pick(*forbid):
    v = 0
    while v in forbid: v += 1
    return v

def build5b(dc, L, L2, seed, rep0dist):
    r = random.Random(seed)
    tot = P + 2 + L2 + 2 + 16
    XLEN = 2 + L2 + 2
    X = [0xA0 + i for i in range(XLEN)]
    b = bytearray(r.randrange(0x00, 0x20) for _ in range(tot))
    for i, v in enumerate(X): b[P + i] = v
    for i in range(L): b[P - dc + i] = X[i]
    if b[P - dc + L] == X[L]: b[P - dc + L] ^= 0x01
    if b[P - dc - 1] == b[P - 1]: b[P - dc - 1] ^= 0x01
    q2 = P + 2 - rep0dist
    for i in range(L2): b[q2 + i] = X[2 + i]
    if b[q2 + L2] == X[2 + L2]: b[q2 + L2] ^= 0x01
    if rep0dist == 40:
        for st, dd in zip([280, 285, 290, 295], [60, 70, 80, 40]):
            for i in range(5): b[st - dd + i] = b[st + i]
        exp = [40, 80, 70, 60]
    else:  # v2: G0 d110, G1 d120, G2 d70, G3 d120(rep1)
        for st, dd, pp in [(280, 110, 170), (285, 120, 165), (290, 70, 220), (295, 120, 175)]:
            for i in range(5): b[pp + i] = b[st + i]
        exp = [120, 70, 110]
    return bytes(b), exp

def nocomp5b(dc, L, L2, seed, rep0dist):
    bb, exp = build5b(dc, L, L2, seed, rep0dist)
    bb = bytearray(bb)
    q2 = P + 2 - rep0dist
    rr = random.Random(1000 + seed)
    for i in range(L2):
        v = rr.randrange(0x1F)
        if v == bb[q2 + i - 1]: v = (v + 1) & 0x1F
        bb[q2 + i] = v
    return bytes(bb), exp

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

def run(dc, L, L2, rep0dist, seeds=200, need=5):
    prs = []
    for seed in range(seeds):
        if len(prs) >= need: break
        dt, exp = build5b(dc, L, L2, seed, rep0dist)
        ee = enc(dt)
        outp, infop = replay_full(ee)
        if outp != dt: continue
        recp = recent_at_P(infop)
        if recp[:len(exp)] != exp or slot_of(recp, dc) != "new": continue
        mp2 = dd2 = None
        for e in infop:
            if e[0] == "raw": continue
            for t in e[1]:
                if "ti" not in t: continue
                if t["out_lit0"] == P: mp2, dd2 = t["out_m0"], t["dist"]
        if mp2 is None: continue
        dn, _ = nocomp5b(dc, L, L2, seed, rep0dist)
        vn, infn, ddn, _, recn = decide_full(enc(dn), dn)
        if vn != "TAKE" or ddn != dc or slot_of(recn, dc) != "new": continue
        # find planted token info string
        pinf = next((f"tok{t['ti']}={t['tok']}/{'n' if t['new'] else 'r'+str(t['rep'])}/d{t['dist']}/m{t['out_m0']}+{t['match_len']}/l{t['lit_run']}"
                     for e in infop if e[0] != "raw" for t in e[1]
                     if "ti" in t and t["out_lit0"] == P), "?")
        if mp2 == P + 2 and dd2 == rep0dist: prs.append((seed, "GAP2", pinf, infn))
        elif mp2 == P: prs.append((seed, "TAKE", pinf, infn))
        else: prs.append((seed, f"OTHER(m0={mp2}/d{dd2})", pinf, infn))
    return prs

def show(tag, prs):
    ng = sum(1 for p in prs if p[1] == "GAP2")
    nt = sum(1 for p in prs if p[1] == "TAKE")
    if not prs: line = f"{tag}: FAIL-nopair"
    elif ng == len(prs): line = f"{tag}: GAP2 {ng}/{len(prs)} P:{prs[0][2]} N:{prs[0][3]}"
    elif nt == len(prs): line = f"{tag}: TAKE {nt}/{len(prs)} P:{prs[0][2]} N:{prs[0][3]}"
    else: line = f"{tag}: MIXED GAP2={ng} TAKE={nt} " + " ".join(f"s{s}:{v}" for s, v, _, _ in prs)
    print(line, flush=True); LOG.write(line + "\n")

print("== a L10 rep0=40 ==", flush=True)
for L2 in [9, 10, 11, 12]:
    show(f"L10 L2={L2}", run(64, 10, L2, 40))
print("== b L20 rep0=120 ==", flush=True)
for L2 in [19, 20, 21, 22]:
    show(f"L20 L2={L2}", run(64, 20, L2, 120))
print("== c L10 L2=12 rep0=120 ==", flush=True)
show("L10 L2=12 r120", run(64, 10, 12, 120))
LOG.close()
