#!/usr/bin/env python3
"""u6b.py — U6 enrich: covering token(s) for LIT cells too."""
import subprocess, sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/freshfrac2")
from ff2full import replay_full
D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/freshfrac2"
ENC = f"{D}/ff2enc"
LOG = open(f"{D}/u6b_raw.log", "w")

def build(d, L):
    b = bytearray()
    for i in range(d + L): b.append(0xA0 + (i % d))
    b += bytes([0xDD]) * 200
    return bytes(b)

def verdict(e, d, L):
    out, info = replay_full(e)
    if out is None: return "REPLAY-FAIL", "?"
    cov = []
    for x in info:
        if x[0] == "raw": return "RAWBLOCK", "-"
        for t in x[1]:
            if "ti" not in t: continue
            if t["out_m0"] <= d and t["out_m0"] + t["match_len"] >= d + L and t["dist"] == d:
                k = "REP" if not t["new"] else "MATCH"
                return k, t["tok"]
            # covering [d,d+L) as lit or partial?
            lo, hi = t["out_lit0"], t.get("out_end", t["out_m0"] + t["match_len"])
            if lo < d + L and hi > d:
                cov.append(f"t{t['ti']}={t['tok']}/{'n' if t['new'] else 'r'+str(t['rep'])}/d{t['dist']}/[{lo},{hi})")
    return "LIT", " ".join(cov[:3])

print("sel L d verdict tok", flush=True)
for sel in [0xE00, 0xE01, 0xE05]:
    for L in [3, 4, 5, 6, 7, 8]:
        for d in [1, 2, 3, 4, 5, 6, 7, 8]:
            dt = build(d, L)
            open(f"{D}/u6b.bin", "wb").write(dt)
            subprocess.run([ENC, "enc", hex(sel), f"{D}/u6b.bin", f"{D}/u6b.enc"],
                           capture_output=True)
            e = open(f"{D}/u6b.enc", "rb").read()
            v, tok = verdict(e, d, L)
            line = f"{sel:#x} {L} {d} {v} {tok}"
            print(line, flush=True); LOG.write(line + "\n")
LOG.close()
