#!/usr/bin/env python3
"""nm next-symbol bounds for Msh/Pal codec funcs. Own derivation, ghidraenc track."""
import subprocess, sys

def nm_bounds(dylib, needles):
    out = subprocess.run(["nm", "-an", dylib], capture_output=True, text=True, check=True).stdout
    rows = []
    for line in out.splitlines():
        p = line.split()
        if len(p) < 3:
            continue
        try:
            a = int(p[0], 16)
        except ValueError:
            continue
        rows.append((a, p[1], p[2]))
    rows.sort()
    # next-symbol distance for CODE syms matching needles (t/T only; tables excluded)
    want = [r for r in rows if r[1] in ("t", "T") and any(n in r[2] for n in needles)]
    idx = {id(r): i for i, r in enumerate(rows)}
    total = 0
    for r in want:
        i = rows.index(r)
        size = rows[i+1][0] - r[0] if i+1 < len(rows) else 0
        total += size
        print(f"{r[0]:#012x} +{size:<6d} {r[1]} {r[2]}")
    print(f"TOTAL {len(want)} funcs {total} B")

if __name__ == "__main__":
    dylib = sys.argv[1]
    needles = sys.argv[2:] or ["Msh", "msh_", "Pal", "pal_"]
    # restrict to function-ish entries: _msh/_Msh/_pal/_Pal at word boundary handled by caller grep; here filter t/T
    nm_bounds(dylib, needles)
