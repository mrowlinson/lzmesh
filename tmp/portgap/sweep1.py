#!/usr/bin/env python3
"""Byte-value sweep at gap positions: which values does each side accept?"""
import random, subprocess, os
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
PORT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/port_cli"
import importlib.util
spec = importlib.util.spec_from_file_location("g", "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portgap/repro1.py")
# reuse gen via direct import of code below instead (repro1 runs on import); inline gen:
def gen_input(rng, size, pattern):
    if size == 0: return b""
    if pattern == "run": return bytes([rng.randrange(256)]) * size
    if pattern == "period":
        p = rng.choice([1, 2, 3, 4, 8, 16, 64])
        u = bytes(rng.randrange(256) for _ in range(p))
        return (u * ((size // p) + 1))[:size]
    if pattern == "alphabet":
        k = rng.choice([2, 4, 16, 256])
        a = bytes(rng.randrange(256) for _ in range(k))
        return bytes(rng.choice(a) for _ in range(size))
    if pattern == "textlike":
        w = ["the","mesh","block","token","stream","Apple","codec","seed","bytes"]
        o = bytearray()
        while len(o) < size: o += rng.choice(w).encode() + b" "
        return bytes(o[:size])
    if pattern == "sparse":
        b = bytearray(size)
        for _ in range(max(1, size // 64)): b[rng.randrange(size)] = rng.randrange(1, 256)
        return bytes(b)

def run(argv, op, sel, data, dec_size):
    cmd = [argv, op, format(sel, "x")]
    env = dict(os.environ, DECODE_SIZE=str(dec_size + 1024)) if op == "dec" else None
    p = subprocess.run(cmd, input=data, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20, env=env)
    if p.returncode == 0: return ("ok", p.stdout)
    if p.returncode == 10: return ("refused", b"")
    return ("crash", b"")

SIZES = (0, 1, 64, 1000, 4096)
PATS = ("run", "period", "alphabet", "random", "textlike", "sparse")
def seed(si, pi): return 1000 + si * 131 + pi * 17

jobs = [(0xe01, 64, "period", [28, 29, 30, 31, 32]), (0xe00, 1000, "run", [9, 10, 11, 12, 13, 14, 15])]
for sel, size, pat, poses in jobs:
    si, pi = SIZES.index(size), PATS.index(pat)
    raw = gen_input(random.Random(seed(si, pi)), size, pat)
    st, blob = run(ORACLE, "enc", sel, raw, 0)
    assert st == "ok"
    print(f"=== sel={hex(sel)} size={size} pat={pat} blen={len(blob)} blob={blob.hex()}")
    for pos in poses:
        oacc, pacc, both_same_orig = [], [], 0
        for v in range(256):
            mb = bytearray(blob); mb[pos] = v; mb = bytes(mb)
            so, bo = run(ORACLE, "dec", sel, mb, len(raw))
            sp, bp = run(PORT, "dec", sel, mb, len(raw))
            if so == "ok": oacc.append(v)
            if sp == "ok": pacc.append(v)
        print(f"pos={pos} orig=0x{blob[pos]:02x} oracle_accepts={len(oacc)} port_accepts={len(pacc)}")
        if len(oacc) < 256: print(f"  oracle rejects: {[hex(v) for v in range(256) if v not in oacc][:20]}")
        if len(pacc) < 256: print(f"  port rejects: {[hex(v) for v in range(256) if v not in pacc][:20]}")
