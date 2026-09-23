#!/usr/bin/env python3
"""u1c.py — nail d4096 boundary: L3/L4/L5 x d 4093..65535 + P-variant controls."""
import subprocess, sys
D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/freshfrac2"
sys.path.insert(0, D)
from ff2replay import replay_stream
ENC = f"{D}/ff2enc"
LOG = open(f"{D}/u1/u1c_raw.log", "w")

def build(d, L, pbase=0xA0):
    P = bytes(pbase + i for i in range(L))
    return P + bytes([0xCC]) * (d - L) + P + bytes([0xDD]) * 16

def enc(data, sel=0xE05):
    open(f"{D}/u1/b.bin", "wb").write(data)
    subprocess.run([ENC, "enc", hex(sel), f"{D}/u1/b.bin", f"{D}/u1/b.enc"],
                   capture_output=True, text=True)
    return open(f"{D}/u1/b.enc", "rb").read()

def full(encb, d, L):
    outlen, evs, st = replay_stream(encb)
    if st != "ok": return st, ""
    for e in evs:
        if e[0] == "raw": return "RAWBLOCK", ""
        _, toks, _ = e
        for t in toks:
            if "ti" not in t: continue
            if t["out_m0"] <= d and t["out_m0"] + t["match_len"] >= d + L and t["dist"] == d:
                return "MATCH", f"tok{t['ti']}={t['tok']}"
        return "LITERAL", ""
    return "?", ""

print("d-L boundary (+P variants)", flush=True)
for d, L in [(4093,3),(4094,3),(4095,3),(4096,3),(4097,3),(4100,3),
             (5000,3),(8192,3),(16384,3),(65535,3),
             (4096,4),(5000,4),(8192,4),(16384,4),(65535,4),(65536,4),(70000,4),
             (4096,5),(65536,5),(70000,5),(1048576,4),(1048576,5)]:
    try:
        v, hit = full(enc(build(d, L)), d, L)
    except Exception as ex:
        v, hit = f"ERR:{ex}", ""
    line = f"d={d} L={L} {v} {hit}"
    print(line, flush=True); LOG.write(line + "\n")
print("P-variant @d4096/L3 + d4095/L3", flush=True)
for pb in [0xA0, 0xB0, 0x10, 0xE0]:
    for d in [4095, 4096]:
        v, hit = full(enc(build(d, 3, pb)), d, 3)
        line = f"d={d} L=3 pbase={pb:#x} {v} {hit}"
        print(line, flush=True); LOG.write(line + "\n")
LOG.close()
