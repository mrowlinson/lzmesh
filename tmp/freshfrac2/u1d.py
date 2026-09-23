#!/usr/bin/env python3
"""u1d.py — L5 upper bound + L6/L8 far + L2 probe."""
import subprocess, sys
D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/freshfrac2"
sys.path.insert(0, D)
from ff2replay import replay_stream
ENC = f"{D}/ff2enc"
LOG = open(f"{D}/u1/u1d_raw.log", "w")

def build(d, L, pbase=0xA0):
    P = bytes(pbase + i for i in range(L))
    return P + bytes([0xCC]) * (d - L) + P + bytes([0xDD]) * 16

def enc(data, sel=0xE05):
    open(f"{D}/u1/b.bin", "wb").write(data)
    r = subprocess.run([ENC, "enc", hex(sel), f"{D}/u1/b.bin", f"{D}/u1/b.enc"],
                       capture_output=True, text=True)
    return open(f"{D}/u1/b.enc", "rb").read(), r.stdout.strip()

def full(encb, d, L):
    outlen, evs, st = replay_stream(encb)
    if st != "ok": return st, ""
    for e in evs:
        if e[0] == "raw": continue
        _, toks, _ = e
        for t in toks:
            if "ti" not in t: continue
            if t["out_m0"] <= d and t["out_m0"] + t["match_len"] >= d + L and t["dist"] == d:
                return "MATCH", f"tok{t['ti']}={t['tok']}"
    return "LITERAL", ""

for d, L in [(262144,5),(524288,5),(1048575,5),(1048576,5),(1048577,5),
             (2097152,5),(2097152,6),(2097152,8),
             (8,2),(100,2),(4096,2),(9,2)]:
    try:
        e, info = enc(build(d, L))
        v, hit = full(e, d, L)
    except Exception as ex:
        v, hit, info = f"ERR:{ex}", "", ""
    line = f"d={d} L={L} {v} {hit} {info} enclen={len(e) if 'e' in dir() else '?'}"
    print(line, flush=True); LOG.write(line + "\n")
LOG.close()
