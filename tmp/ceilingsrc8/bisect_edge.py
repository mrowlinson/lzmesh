#!/usr/bin/env python3
"""bisect exact boundary: last n with pred true / first n with pred false.
usage: bisect_edge.py <alph> <seed> <level> <loTrue> <hiFalse> <mode>
mode: nb1 (nblocks==1), nb2, nb3, sr (singleRAW), nb4
Prints lastTrue/firstFalse with full over/ds detail."""
import sys
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from sweep import gen, probe
import os
D = os.path.dirname(os.path.abspath(__file__))

def pred(c, mode):
    if mode == "nb1": return c["nb"] == 1 and not c["sr"]
    if mode == "nb2": return c["nb"] == 2
    if mode == "nb3": return c["nb"] == 3
    if mode == "nb4": return c["nb"] == 4
    if mode == "sr": return c["sr"]
    raise ValueError(mode)

def main():
    alph, seed, level = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    lo, hi, mode = int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
    tmp = os.path.join(D, "bisect.bin")
    gen(alph, seed, lo, tmp); clo = probe(level, tmp)
    gen(alph, seed, hi, tmp); chi = probe(level, tmp)
    assert pred(clo, mode), f"lo not true: {clo}"
    assert not pred(chi, mode), f"hi not false: {chi}"
    while hi - lo > 1:
        mid = (lo + hi) // 2
        gen(alph, seed, mid, tmp); c = probe(level, tmp)
        if pred(c, mode): lo = mid; clo = c
        else: hi = mid; chi = c
    for lbl, c in (("lastTrue", clo), ("firstFalse", chi)):
        print(f"{lbl} mode={mode} n={c['n']} nb={c['nb']} sr={c['sr']} ds={c['ds']} over={c['over']}")
if __name__ == "__main__":
    main()
