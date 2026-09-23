#!/usr/bin/env python3
# R2: export EXACT battery smoke inputs (portrepo's own generator) for
# in-process leak/asan driving. No oracle contact; bytes only.
import os, sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/tests/battery")
import battery  # noqa: E402  (portrepo file, read-allowed)

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "smoke-inputs")
os.makedirs(OUT, exist_ok=True)
n = 0
for seed in range(77):
    for iid, data in battery.corpus_for_seed(seed, "smoke"):
        with open(os.path.join(OUT, iid + ".bin"), "wb") as f:
            f.write(data)
        n += 1
print(f"exported {n} smoke inputs to {OUT}")
