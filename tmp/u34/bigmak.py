#!/usr/bin/env python3
# u34 big-input maker v3: uniform mid-alpha + rejection (quad-free,
# compressible, non-periodic). Birthday math: u100 to ~20K, u150 to ~60K.
import random

U34 = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/u34"


def quads(s):
    seen = set()
    for i in range(len(s) - 3):
        q = bytes(s[i:i + 4])
        if q in seen:
            return True
        seen.add(q)
    return False


def early_runs(s):
    for p in range(1, min(258, len(s) - 1)):
        if s[p - 1] == s[p] == s[p + 1]:
            return True
    return False


def gen(n, alpha, seed):
    rnd = random.Random(seed)
    for t in range(60):
        s = bytes(rnd.randrange(1, alpha + 1) for _ in range(n))
        if not quads(s) and not early_runs(s):
            print(f"n={n} alpha={alpha} tries={t + 1}", flush=True)
            return s
    raise RuntimeError(f"rejection failed n={n} a={alpha}")


for nm, n, a, seed in [("big20000", 20000, 100, 1001),
                       ("big45000", 45000, 150, 2002),
                       ("big63000", 63000, 150, 3003)]:
    open(f"{U34}/vec_{nm}.bin", "wb").write(gen(n, a, seed))
