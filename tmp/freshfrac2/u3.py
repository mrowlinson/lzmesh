#!/usr/bin/env python3
"""u3.py — U3: rep-slot minima. Ladder sets recent (slot s holds 200),
probe [300,300+L) = X, source [100,100+L) = X. Verdict: token at 300
takes rep_s len L (MATCH) / new (FRESH) / literal (LIT).
Sweep L=8..2 per slot. Guard-skip + end-to-end verify (recent exact + P)."""
import random, sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/freshfrac2")
from u2 import enc, decide_full, P
from ff2full import replay_full
D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/freshfrac2"
LOG = open(f"{D}/u3_raw.log", "w")

def build_u3(slot, L, seed):
    r = random.Random(seed)
    tot = P + L + 1 + 16
    b = bytearray(r.randrange(0x00, 0x20) for _ in range(tot))
    # ladder contents [280,300): G0 [280,285) G1 [285,290) G2 [290,295) G3 [295,300)
    ds = {0: [60, 70, 80, 200], 1: [60, 70, 200, 40],
          2: [60, 200, 80, 40], 3: [200, 70, 80, 40]}[slot]
    starts = [280, 285, 290, 295]
    for st, dd in zip(starts, ds):
        for i in range(5): b[st - dd + i] = b[st + i]
    # probe
    X = [0xA0 + i for i in range(L)]
    for i, v in enumerate(X):
        b[P + i] = v
        b[100 + i] = v
    if b[100 + L] == b[P + L]:
        b[100 + L] = (b[100 + L] + 1) & 0x1F
    return bytes(b), ds

def recent_before_P(info):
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

def verdict(dt):
    out, info = replay_full(enc(dt))
    if out is None or out != dt: return "REPLAY-FAIL", "", []
    for e in info:
        if e[0] == "raw": continue
        _, toks, _ = e
        for t in toks:
            if "ti" not in t: continue
            if t["out_lit0"] == P:
                rec = recent_before_P(info)
                m0 = t["out_m0"]
                s = (f"tok{t['ti']}={t['tok']}/{'n' if t['new'] else 'r'+str(t['rep'])}"
                     f"/d{t['dist']}/m{m0}+{t['match_len']}/l{t['lit_run']}")
                return ("AT-P", s, rec)
    return "NOALIGN", "", []

print("slot L verdict info recent", flush=True)
for slot in [0, 1, 2, 3]:
    for L in [8, 7, 6, 5, 4, 3, 2]:
        hits = []
        for seed in range(200):
            dt, ds = build_u3(slot, L, seed)
            exp = [ds[3], ds[2], ds[1], ds[0]]
            v, info, rec = verdict(dt)
            if v != "AT-P": continue
            if rec != exp: continue  # ladder must deliver exact recent
            # classify token at P
            # info: tok../n|r./d../m..+../l..
            hits.append(info)
            if len(hits) >= 3: break
        # classify: rep_s with len>=L covering P?
        line = f"{slot} {L} pairs={len(hits)} " + " | ".join(hits)
        print(line, flush=True); LOG.write(line + "\n")
LOG.close()
