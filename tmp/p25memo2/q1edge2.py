#!/usr/bin/env python3
"""q1edge2: s76 PEEK-win census + NOPEEK wins at BEN-served m's."""
import csv
import os
import sys
import tempfile

import sweep
import drill

HERE = os.path.dirname(os.path.abspath(__file__))


def wins_for(tag, env):
    data, sel = drill.cell_input(tag)
    d = tempfile.mkdtemp(prefix="q1e2-")
    prv = os.path.join(d, "p.tsv")
    sb, _ = sweep.run([sweep.PROBE, "enc", sel], data,
                      env={"LZMESH_PROV": prv, **env}, timeout=300)
    assert sb == "ok", tag
    wins, _ = drill.parse_wins(prv)
    return wins


def main():
    sweep.build_aux()
    feat = {r["cell"]: r for r in
            csv.DictReader(open(f"{HERE}/q1feat.tsv"), delimiter="\t")}
    for t in ("s76-n58-alphabet-e09", "s32-n1025-alphabet-e09",
              "s09-n16384-alphabet-e09", "s26-n32768-alphabet-e09",
              "s2002-n1025-textlike-e09"):
        r = feat[t]
        print(f"{t} group={r['group']} cw={r['cw']} nc={r['nc']} "
              f"rd4={r['rd4']} st4={r['st4']} hit4={r['hit4']}")
    # s76: all base PEEK wins
    w = wins_for("s76-n58-alphabet-e09", {})
    p4 = [(m, x) for m, wl in w.items() for x in wl if x[1] == 4]
    print(f"s76 base PEEK wins n={len(p4)}:")
    for m, x in sorted(p4)[:20]:
        print(f"  m={m} leg={x[0]} q={x[2]} len={x[3]} dist={x[4]} "
              f"relax={x[5]}")
    # BEN-served: NOPEEK wins at served m
    for r in csv.DictReader(open(f"{HERE}/q1served.tsv"), delimiter="\t"):
        tag = r["tag"]
        if tag not in ("s21-n16384-alphabet-e09", "s23-n129-alphabet-e09",
                       "s57-n65536-sparse-e09"):
            continue
        m = int(r["m"])
        wn = wins_for(tag, {"LZMESH_P25_NOPEEK": "1"})
        print(f"{tag} NOPEEK wins@{m}:")
        for x in wn.get(m, []):
            print(f"  leg={x[0]} cls={x[1]} q={x[2]} len={x[3]} "
                  f"dist={x[4]} relax={x[5]}")
        wb = wins_for(tag, {})
        print(f"{tag} BASE wins@{m}:")
        for x in wb.get(m, []):
            print(f"  leg={x[0]} cls={x[1]} q={x[2]} len={x[3]} "
                  f"dist={x[4]} relax={x[5]}")


if __name__ == "__main__":
    main()
