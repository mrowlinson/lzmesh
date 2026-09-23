#!/usr/bin/env python3
"""gen_sweep.py own — period sweep 1..17 at n=4096 (+16384 for robustness on misses)."""
import os
D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/idxhist3"
man = []
for p in range(1, 18):
    data = bytes((i % p) for i in range(4096))
    fn = f"sw_per{p}_4096"
    fp = os.path.join(D, "sweep", fn)
    os.makedirs(os.path.join(D, "sweep"), exist_ok=True)
    open(fp, "wb").write(data)
    man.append(fp)
open(os.path.join(D, "manifest_sweep.txt"), "w").write("\n".join(man) + "\n")
print("sweep", len(man))
