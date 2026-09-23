#!/usr/bin/env python3
"""u1b.py — U1 followup: sb-boundary sweep at L=3 + dist symbols + controls.
d: 1017(sb7min) 1500 2040(sb7max) 2041(sb8min) 3000 4088(sb8max) 4089(sb9min) 5000
+ full-token redump of U1 grid + control (tail-last-byte flip) per grid cell.
"""
import subprocess, sys
D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/freshfrac2"
sys.path.insert(0, D)
from ff2replay import replay_stream
ENC = f"{D}/ff2enc"
LOG = open(f"{D}/u1/u1b_raw.log", "w")

def build(d, L):
    P = bytes(0xA0 + i for i in range(L))
    return P + bytes([0xCC]) * (d - L) + P + bytes([0xDD]) * 16

def enc(data, sel=0xE05):
    open(f"{D}/u1/b.bin", "wb").write(data)
    subprocess.run([ENC, "enc", hex(sel), f"{D}/u1/b.bin", f"{D}/u1/b.enc"],
                   capture_output=True, text=True)
    return open(f"{D}/u1/b.enc", "rb").read()

def full(enc, d, L):
    outlen, evs, st = replay_stream(enc)
    if st != "ok": return st, "", ""
    for e in evs:
        if e[0] == "raw": return "RAWBLOCK", "", ""
        _, toks, tail = e
        s = []
        hit = ""
        for t in toks:
            if "ti" not in t: continue
            s.append(f"t{t['ti']}={t['tok']}/{'n' if t['new'] else 'r'+str(t['rep'])}"
                     f"/d{t['dist']}/m{t['out_m0']}+{t['match_len']}/l{t['lit_run']}")
            if t["out_m0"] <= d and t["out_m0"] + t["match_len"] >= d + L and t["dist"] == d:
                hit = f"tok{t['ti']}={t['tok']}"
        v = "MATCH" if hit else "LITERAL"
        return v, hit, " ".join(s) + f" outlen={outlen}/{tail['ds']}"

def dsym(enc):
    from ff2parse import walk, split_byteregion
    blocks, _ = walk(enc)
    for b in blocks:
        if b.get("tag") == 1:
            sp = split_byteregion(enc, b)
            if isinstance(sp["dist"], bytes):
                return " ".join(f"{x:02x}" for x in sp["dist"])
    return "?"

print("== sb boundary @L3 ==", flush=True)
for d in [1017, 1500, 2040, 2041, 3000, 4088, 4089, 5000]:
    e = enc(build(d, 3))
    v, hit, toks = full(e, d, 3)
    line = f"d={d} L=3 {v} {hit} dsym={dsym(e)} enclen={len(e)} || {toks}"
    print(line, flush=True); LOG.write(line + "\n")

print("== grid redump full tokens + control ==", flush=True)
for d in [65, 128, 256, 1024, 4096]:
    for L in [3, 4, 5, 6, 7, 8]:
        data = build(d, L)
        e = enc(data)
        v, hit, toks = full(e, d, L)
        # control: flip last tail byte
        c = bytearray(data); c[d + L - 1] ^= 0xFF
        ec = enc(bytes(c))
        vc, _, _ = full(ec, d, L)
        line = (f"d={d} L={L} {v} {hit} dsym={dsym(e)} enclen={len(e)} "
                f"ctrlen={len(ec)} ctr={vc} || {toks}")
        print(line, flush=True); LOG.write(line + "\n")
LOG.close()
