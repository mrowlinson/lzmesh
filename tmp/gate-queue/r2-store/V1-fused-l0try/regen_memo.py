#!/usr/bin/env python3
# regen_memo.py -- regenerate the 32 r2-store memo spot inputs locally.
# Construction mirrors lanes/r2-memo tmp/r2memo/storebed.py input half
# (seed 0xE00 family); oracle half NOT needed (bytes come from port_cli).
import random, os, sys
TEXT = "port/bench/corpus/text-256k.bin"
MIXED = "port/bench/corpus/mixed-128k.bin"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/r2store/memo"
os.makedirs(OUT, exist_ok=True)
text = open(TEXT, "rb").read(); mixed = open(MIXED, "rb").read()
assert len(text) == 262144 and len(mixed) == 131072
rng = random.Random(0xE00)
rand256 = bytes(rng.randrange(256) for _ in range(262144))
for n in (65536, 131072, 262144):
    open("%s/rand-%d.bin" % (OUT, n), "wb").write(rand256[:n])
for f in (0, 25, 50, 75, 80, 85, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100):
    r2 = random.Random(0xE00 + f)
    rb = bytes(r2.randrange(256) for _ in range(262144))
    th = int(f * 256 / 100)
    pick = bytes(r2.randrange(256) for _ in range(262144))
    open("%s/ramp-%d.bin" % (OUT, f), "wb").write(
        bytes(rb[i] if pick[i] < th else text[i] for i in range(262144)))
open("%s/splice.bin" % OUT, "wb").write(
    text[:98304] + rand256[:65536] + text[98304 + 65536:])
per64 = bytes((i * 37 + 11) % 256 for i in range(64))
for n in (65536, 131072, 262144):
    open("%s/lad-text-%d.bin" % (OUT, n), "wb").write(text[:n])
    open("%s/lad-per64-%d.bin" % (OUT, n), "wb").write((per64 * (n // 64 + 1))[:n])
    open("%s/lad-soup-%d.bin" % (OUT, n), "wb").write(rand256[:n])
for n in (65536, 131072):
    open("%s/lad-mixed-%d.bin" % (OUT, n), "wb").write(mixed[:n])
print("32 memo inputs written to", OUT)
