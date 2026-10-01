#!/usr/bin/env python3
"""p24-memo A1 follow-up (exchange 2): len-5 h2 re-probe of the 10 HOLD cells.

Q: does h2 see interior i where h1 read o (tier asymmetry), or is i
nowhere stored? P24_LEN5FORCE=1 forces the len-5 q plant (h1 novel-key
miss, h2 decides). Same P/seeds as base grid (comparable H/plants).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ["P24_LEN5FORCE"] = "1"
from q1bed import one_cell  # noqa: E402

HOLDS = [(8, "mid", 4, 4, False), (8, "mid", 4, 64, False),
         (8, "last", 7, 64, False), (16, "last", 15, 64, False),
         (32, "last", 31, 64, False), (8, "mid", 4, 4, True),
         (8, "mid", 4, 64, True), (8, "last", 7, 64, True),
         (16, "last", 15, 64, True), (32, "last", 31, 64, True)]


def main():
    L = []
    for (LL, iname, ioff, gap, rep) in HOLDS:
        r = one_cell(LL, iname, ioff, gap, rep)
        tag = f"L={LL} {iname} gap={gap} {'REP' if rep else 'NEW'} len5"
        if r is None:
            L.append(f"{tag}: VOID(K exhausted)")
            continue
        ag = "AGREE" if r["pc"] == r["oc"] else "SPLIT"
        L.append(f"{tag}@P={r['P']}(k={r['k']}): port {r['pc']}{r['pr']} | "
                 f"orac {r['oc']}{r['or']} {ag}")
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                      "a1b.sum"), "w").write("\n".join(L) + "\n")
    print("\n".join(L), flush=True)


if __name__ == "__main__":
    sys.exit(main())
