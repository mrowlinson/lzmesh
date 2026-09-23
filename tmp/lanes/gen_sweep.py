#!/usr/bin/env python3
"""Size sweep to hunt ib values: compressible text at many sizes."""
import subprocess, os

base = ("the quick brown fox jumps over the lazy dog near the river bank where willows grow "
        "and the old mill wheel turns slowly in the evening light ").encode()
# also skewed binary for different compressibility
import random
random.seed(42)

def gen_text(n):
    rep = (base * (n//len(base)+1))[:n]
    # add variation: mutate 5% bytes to force literal variety
    b = bytearray(rep)
    for i in range(0, n, 20):
        b[i] = 97 + ((i*7)%26)
    return bytes(b)

sizes = [100,200,300,500,800,1000,1500,2000,3000,5000,8000,12000,20000,30000,50000,80000,120000,200000,400000,800000]
for n in sizes:
    fn=f"sweep_text_{n}.bin"
    open(fn,'wb').write(gen_text(n))
    r=subprocess.run(["./enc_probe",fn,fn.replace(".bin",".lz")],capture_output=True,text=True)
    # enc_probe writes walk to stderr; check rc
    if r.returncode!=0:
        print(f"n={n} FAIL rc={r.returncode} {r.stderr[:200]}")
    else:
        first=r.stderr.splitlines()[0]
        print(f"n={n} {first}")
