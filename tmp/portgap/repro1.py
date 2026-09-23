#!/usr/bin/env python3
"""Repro smallest decoder gaps: regen blob, flip bit, decode both, compare."""
import random, subprocess, os, sys
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
PORT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/port_cli"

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
    if pattern == "random": return bytes(rng.randrange(256) for _ in range(size))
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
    return (f"exit{p.returncode}", p.stderr[:200])

SIZES = (0, 1, 64, 1000, 4096)
PATS = ("run", "period", "alphabet", "random", "textlike", "sparse")
def seed(si, pi): return 1000 + si * 131 + pi * 17

cases = [(0xe01, 64, "period", 30, 0x01), (0xe05, 64, "period", 30, 0x01),
         (0xe09, 64, "period", 30, 0x01), (0xe00, 1000, "run", 12, 0x01)]
for sel, size, pat, fpos, fx in cases:
    si, pi = SIZES.index(size), PATS.index(pat)
    raw = gen_input(random.Random(seed(si, pi)), size, pat)
    st, blob = run(ORACLE, "enc", sel, raw, 0)
    assert st == "ok", (sel, st)
    mb = bytearray(blob); mb[fpos] ^= fx; mb = bytes(mb)
    so, bo = run(ORACLE, "dec", sel, mb, len(raw))
    sp, bp = run(PORT, "dec", sel, mb, len(raw))
    print(f"sel={hex(sel)} size={size} pat={pat} flip{fpos}x{fx:02x} blen={len(blob)}")
    print(f"  oracle={so} len={len(bo)} match_orig={bo == raw}")
    print(f"  port={sp} len={len(bp)}")
    lo, hi = max(0, fpos - 16), min(len(blob), fpos + 16)
    print(f"  orig[{lo}:{hi}] = {blob[lo:hi].hex()}")
    print(f"  mut [{lo}:{hi}] = {mb[lo:hi].hex()}")
    if so == "ok" and bo != raw:
        nd = sum(1 for x, y in zip(bo, raw) if x != y) + abs(len(bo) - len(raw))
        print(f"  oracle out differs from orig in {nd} bytes; olen={len(bo)}")
