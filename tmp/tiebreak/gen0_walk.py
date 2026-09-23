#!/usr/bin/env python3
"""gen0 — walk verification + RAW-window discovery. Own inputs, own analysis."""
import os, subprocess, struct, sys
D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/tiebreak"
TIE = f"{D}/mesh_tie"
def run_case(name, data, dump=1, det=0):
    p = f"{D}/v_{name}.bin"
    open(p,"wb").write(data)
    r = subprocess.run([TIE, p, str(dump), str(det)], capture_output=True, text=True)
    print(f"===== {name} n={len(data)} =====")
    print(r.stdout)
    if r.stderr: print("STDERR:", r.stderr)
    return r.stdout

# walk verification basics
run_case("empty", b"")
run_case("oneA", b"A")
run_case("twoAB", b"AB")
for n in [10, 21, 22, 30, 100]:
    run_case(f"runA{n}", b"A"*n)
run_case("runA16M-check-small", b"A"*1000)
# periodic
run_case("ABx50", b"AB"*50)
run_case("ABCDx25", b"ABCD"*25)
# random-ish incompressible
import random
random.seed(1)
run_case("rand100", bytes(random.randrange(256) for _ in range(100)))
run_case("rand1000", bytes(random.randrange(256) for _ in range(1000)))
# text-like
run_case("text", (b"the quick brown fox jumps over the lazy dog. "*10))
