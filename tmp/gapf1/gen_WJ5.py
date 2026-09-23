#!/usr/bin/env python3
"""F1 WJ5 last: code-d (rival+tie+L0-3 smallΔ), WF-b3 RAW sizes S=1022..2048. Own code."""
import os, json, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from f1_common import *
from gen_A_D import build_order, try_build, save, OUT

def build_head_size(S, seed=0):
    # fixed 200B head (2 matches) + zero tail to S. First block RAW-TOK comparable.
    assert S > 210
    head = ramp(200, seed)
    plant(head, 60, 40, 12); cap_after(head, 60, 40, 12); cap_before(head, 60, 40)
    plant(head, 140, 50, 12); cap_after(head, 140, 50, 12); cap_before(head, 140, 50)
    b = bytearray(head) + bytearray(S - 200)
    return b, {"S": S, "seed": seed}

def main():
    man = []
    b, m = try_build(build_order, 6, 6, cell="F1-N01", L0=3, Df=100)
    m["wave"] = "WJ-code"; m["pred"] = "NEW?(rival-gate)/REP?(d-cap)"; m["kind"] = "tie-small"
    man.append(save("F1-N01", b, m))
    for i, S in enumerate([1022, 1023, 1024, 1025, 2046, 2047, 2048]):
        _b, _m = build_head_size(S)
        _m.update({"wave": "WF-b3", "pred": "tok-SAME?", "nosuffix": True})
        man.append(save(f"F1-N{i+2:02d}-S{S}", _b, _m))
    json.dump(man, open(os.path.join(OUT, "manifest_WJ5.json"), 'w'), indent=1)
    print(f"wrote {len(man)} entries WJ5")

if __name__ == "__main__":
    main()
