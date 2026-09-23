#!/usr/bin/env python3
"""own input gen: alph éduc random bytes. usage: gen.py <alph> <seed> <n> <out>"""
import random, sys
alph, seed, n, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
r = random.Random(seed)
with open(out, "wb") as f:
    f.write(bytes(r.randrange(alph) for _ in range(n)))
print(f"wrote {n} alph{alph} seed{seed} -> {out}")
