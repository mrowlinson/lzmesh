#!/usr/bin/env python3
"""u3b.py — U3 slot0 (rep0 minima). G3 d200 puts 200 in rep0; GAP byte [300]
kills backext; probe [301,301+L)=X source [101,101+L)=X. Verdict token@300."""
import random, sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/freshfrac2")
from u2 import enc, P
from ff2full import replay_full
D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/freshfrac2"
LOG = open(f"{D}/u3b_raw.log", "w")

def build_s0(L, seed):
    r = random.Random(seed)
    tot = P + 1 + L + 1 + 16
    b = bytearray(r.randrange(0x00, 0x20) for _ in range(tot))
    ds = [60, 70, 80, 200]
    for st, dd in zip([280, 285, 290, 295], ds):
        for i in range(5): b[st - dd + i] = b[st + i]
    X = [0xA0 + i for i in range(L)]
    for i, v in enumerate(X):
        b[301 + i] = v
        b[101 + i] = v
    if b[101 + L] == b[301 + L]: b[101 + L] = (b[101 + L] + 1) & 0x1F
    if b[300] == b[100]: b[300] = (b[300] + 1) & 0x1F  # anti-backext
    return bytes(b)

def verdict(dt):
    out, info = replay_full(enc(dt))
    if out is None or out != dt: return "REPLAY-FAIL", "", []
    for e in info:
        if e[0] == "raw": continue
        _, toks, _ = e
        for t in toks:
            if "ti" not in t: continue
            if t["out_lit0"] == P:
                s = (f"tok{t['ti']}={t['tok']}/{'n' if t['new'] else 'r'+str(t['rep'])}"
                     f"/d{t['dist']}/m{t['out_m0']}+{t['match_len']}/l{t['lit_run']}")
                return ("AT-P", s)
    return "NOALIGN", ""

print("L verdict", flush=True)
for L in [8, 7, 6, 5, 4, 3, 2]:
    hits = []
    for seed in range(200):
        dt = build_s0(L, seed)
        v, info = verdict(dt)
        if v != "AT-P": continue
        # require recent==[200,80,70,60]: check via replay? trust ladder (verify P token shape)
        hits.append(info)
        if len(hits) >= 3: break
    line = f"{L} pairs={len(hits)} " + " | ".join(hits)
    print(line, flush=True); LOG.write(line + "\n")
LOG.close()
