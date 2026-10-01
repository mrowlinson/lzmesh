#!/usr/bin/env python3
# storebed.py -- oracle e00 behavior beds for QUESTION-r2store-1/2.
# Crafted inputs (seeded) + oracle_probe enc e00: tags (framing split),
# out sizes, piped-time slopes (shape only: spawn overhead constant).
# Box local. Oracle = black-box bytes; no reference internals.
import struct, subprocess, sys, time, random

ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
TEXT = "port/bench/corpus/text-256k.bin"
MIXED = "port/bench/corpus/mixed-128k.bin"
OUT = "tmp/r2memo/store"

def split(b):
    out = []; off = 0
    while off < len(b):
        t = b[off]
        if t == 0xFF:
            out.append(("END", off, 1, 0, 0, 0)); off += 1; break
        elif t == 0x00:
            ds = struct.unpack_from("<I", b, off + 1)[0]
            out.append(("RAW", off, 5 + ds, ds, 0, 0)); off += 5 + ds
        elif t == 0x01:
            ds, bo, fo = struct.unpack_from("<IHH", b, off + 1)
            out.append(("COMP", off, fo + 10, ds, bo, fo)); off += fo + 10
        else:
            out.append(("BAD", off, len(b) - off, 0, 0, 0)); break
    return out

def oenc(data, sel="e00"):
    p = subprocess.run([ORACLE, "enc", sel], input=data,
                       capture_output=True, timeout=300)
    assert p.returncode == 0, p.stderr[:200]
    return p.stdout

def ptime(data, sel="e00", reps=21):
    oenc(data, sel)  # warmup
    ts = []
    for _ in range(reps):
        t0 = time.perf_counter_ns()
        o = oenc(data, sel)
        ts.append(time.perf_counter_ns() - t0)
    ts.sort()
    return ts[len(ts) // 2], min(ts), max(ts), len(o)

def main():
    import os
    os.makedirs(OUT, exist_ok=True)
    text = open(TEXT, "rb").read()
    mixed = open(MIXED, "rb").read()
    assert len(text) == 262144 and len(mixed) == 131072
    rng = random.Random(0xE00)
    rand256 = bytes(rng.randrange(256) for _ in range(262144))
    # Q1a: rand slope inputs
    for n in (65536, 131072, 262144):
        open("%s/rand-%d.bin" % (OUT, n), "wb").write(rand256[:n])
    # Q1b: entropy ramp (byte-level, seeded, p=rand fraction)
    for f in (0, 25, 50, 75, 100):
        r2 = random.Random(0xE00 + f)
        rb = bytes(r2.randrange(256) for _ in range(262144))
        th = int(f * 256 / 100)
        pick = bytes(r2.randrange(256) for _ in range(262144))
        open("%s/ramp-%d.bin" % (OUT, f), "wb").write(
            bytes(rb[i] if pick[i] < th else text[i] for i in range(262144)))
    # Q1c: splice 64k rand window @98304 in text
    open("%s/splice.bin" % OUT, "wb").write(
        text[:98304] + rand256[:65536] + text[98304 + 65536:])
    # Q2: content ladder (prefixes; period-64; soup=seeded uniform)
    per64 = bytes((i * 37 + 11) % 256 for i in range(64))
    for n in (65536, 131072, 262144):
        open("%s/lad-text-%d.bin" % (OUT, n), "wb").write(text[:n])
        open("%s/lad-per64-%d.bin" % (OUT, n), "wb").write(
            (per64 * (n // 64 + 1))[:n])
        open("%s/lad-soup-%d.bin" % (OUT, n), "wb").write(rand256[:n])
    for n in (65536, 131072):
        open("%s/lad-mixed-%d.bin" % (OUT, n), "wb").write(mixed[:n])
    print("inputs written")

if __name__ == "__main__":
    main()
