#!/usr/bin/env python3
"""u1.py — U1 grid: d>64 fresh-3..8. MATCH or literal? token bytes.
Micro-input: P(L distinct 0xA0+i) + CC*(d-L) + P + DD*16.
Verdict: replay; MATCH iff a token match-span covers tail [d,d+L) with dist==d.
"""
import os, subprocess, sys
D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/freshfrac2"
sys.path.insert(0, D)
from ff2replay import replay_stream
from ff2parse import walk, split_byteregion

ENC = f"{D}/ff2enc"
os.makedirs(f"{D}/u1", exist_ok=True)
DS = [65, 128, 256, 1024, 4096]
LS = [3, 4, 5, 6, 7, 8]
LOG = open(f"{D}/u1/u1_raw.log", "w")

def build(d, L):
    P = bytes(0xA0 + i for i in range(L))
    return P + bytes([0xCC]) * (d - L) + P + bytes([0xDD]) * 16

def enc_sel(data, sel):
    ib = f"{D}/u1/cell.bin"; ob = f"{D}/u1/cell.enc"
    open(ib, "wb").write(data)
    r = subprocess.run([ENC, "enc", hex(sel), ib, ob], capture_output=True, text=True)
    return open(ob, "rb").read(), r.stdout.strip()

def verdict(enc, d, L):
    outlen, evs, st = replay_stream(enc)
    if st != "ok": return st, "", ""
    for e in evs:
        if e[0] == "raw": return "RAWBLOCK", "", ""
        _, toks, _ = e
        tosses = []
        for t in toks:
            if "ti" not in t: continue
            tosses.append(f"t{t['ti']}={t['tok']}/{'new' if t['new'] else 'rep'+str(t['rep'])}"
                          f"/d{t['dist']}/m{t['out_m0']}+{t['match_len']}/l{t['lit_run']}")
            m0, ml = t["out_m0"], t["match_len"]
            # tail range [d, d+L): match covers iff m0<=d and m0+ml>=d+L
            if m0 <= d and m0 + ml >= d + L and t["dist"] == d:
                return "MATCH", " ".join(tosses), f"tok{t['ti']}={t['tok']}"
    # check tail emitted as literals: find token whose lit span covers d
    return "LITERAL", " ".join(tosses), ""

print("d\tL\tverdict\ttokenbytes\ttokens...", flush=True)
LOG.write("U1 grid E05\n")
for d in DS:
    for L in LS:
        data = build(d, L)
        enc, info = enc_sel(data, 0xE05)
        v, toks, hit = verdict(enc, d, L)
        blocks, _ = walk(enc)
        ncomp = sum(1 for b in blocks if b.get("tag") == 1)
        line = f"{d}\t{L}\t{v}\t{hit}\tblks={ncomp} enclen={len(enc)} {info} || {toks}"
        print(line, flush=True); LOG.write(line + "\n")
LOG.close()
