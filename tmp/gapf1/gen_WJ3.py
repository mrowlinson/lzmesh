#!/usr/bin/env python3
"""F1 WJ3: s5b-d-1, s7b-d0, s7b-d-1, s5d L0=4..8, bx3c k=0 control. Own code."""
import os, json, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from f1_common import *
from gen_A_D import try_build, save, OUT
from gen_WJ2 import build_wc120, build_bx3

def main():
    man = []
    b, m = try_build(build_wc120, '+1', 9, -1, cell="F1-L01")
    m["wave"] = "WJ-s5b"; m["pred"] = "TAKE(Crep>=4?)"
    man.append(save("F1-L01", b, m))
    for i, d in enumerate([0, -1]):
        cell = f"F1-L{i+2:02d}"
        b, m = try_build(build_wc120, '+2', 9, d, cell=cell)
        m["wave"] = "WJ-s7b"; m["pred"] = "TAKE"
        man.append(save(cell, b, m))
    for i, L0 in enumerate([4, 5, 6, 7, 8]):
        cell = f"F1-L{i+4:02d}"
        b, m = try_build(build_wc120, '+1', L0, 3, cell=cell)
        m["wave"] = "WJ-s5d"; m["pred"] = "REP?/NEW?(T-hunt)"
        man.append(save(cell, b, m))
    b, m = try_build(build_bx3, 0, cell="F1-L09")
    m["wave"] = "WJ-bx3"; m["pred"] = "LAZY+1(control)"
    man.append(save("F1-L09", b, m))
    json.dump(man, open(os.path.join(OUT, "manifest_WJ3.json"), 'w'), indent=1)
    print(f"wrote {len(man)} entries WJ3")

if __name__ == "__main__":
    main()
