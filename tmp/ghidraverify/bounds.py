#!/usr/bin/env python3
"""Msh TEXT bounds from sorted nm. Next-symbol distance per 03 R3.22 (python3, no awk hex)."""
import subprocess, sys

def syms(path):
    out = subprocess.run(['nm', '-an', path], capture_output=True, text=True).stdout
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
    return rows

def main(path, needle):
    rows = syms(path)
    idx = {n: i for i, (a, t, n) in enumerate(rows)}
    # full sorted text-sym neighborhood: print all t/T syms within Msh span +/- a few
    msh_addrs = sorted(a for a, t, n in rows if ('Msh' in n or 'msh_' in n) and t in ('t', 'T'))
    pals = sorted(a for a, t, n in rows if ('Pal' in n or 'pal_' in n) and t in ('t', 'T'))
    targets = msh_addrs + pals
    lo, hi = min(targets) - 0x200, max(targets) + 0x400
    print(f"file: {path}")
    print(f"nm total: {len(rows)}")
    print("--- sorted TEXT syms in target span (addr size type name) ---")
    total = 0
    mrows = []
    for i, (a, t, n) in enumerate(rows):
        if t not in ('t', 'T'):
            continue
        if not (lo <= a <= hi):
            continue
        na = rows[i + 1][0] if i + 1 < len(rows) else a
        size = na - a
        mark = ''
        if ('Msh' in n or 'msh_' in n or 'Pal' in n or 'pal_' in n):
            mark = '  <-- TARGET'
            total += size
            mrows.append((a, size, n))
        print(f"{a:#012x} {size:7d} {t} {n}{mark}")
    print(f"--- TARGET total TEXT bytes: {total} ---")
    for a, s, n in mrows:
        print(f"BOUND {n} {a:#x} +{s} end={a+s:#x}")

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else '')
