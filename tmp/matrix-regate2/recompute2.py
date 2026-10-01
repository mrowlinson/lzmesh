#!/usr/bin/env python3
"""Independent gap-matrix recompute from raw run TSVs (matrix-regate2).

Reads port/ + apple/ run*.tsv directly; computes per-cell medians, p10-p90
bands (linear-interp quantiles), separation verdicts, port-vs-apple gaps.
Compares vs R1 cmp-matrix.txt parsed machine-side (no hand transcription).

Usage: recompute2.py <evdir> <r1cmp>
  <evdir>  matrix-ev dir holding matrix/{port,apple,bytes}, cmp-matrix.txt
  <r1cmp>  R1 cmp-matrix.txt path
"""
import glob
import statistics
import sys
import re


def load_side(d):
    cells, rows = {}, {}
    for fn in sorted(glob.glob(f"{d}/run*.tsv")):
        n = 0
        with open(fn) as f:
            for line in f:
                if line.startswith("#"):
                    continue
                p = line.rstrip("\n").split("\t")
                if len(p) != 6:
                    continue
                corpus, level, op, inb, outb, ns = p
                level, inb, outb, ns = int(level), int(inb), int(outb), int(ns)
                n += 1
                if ns == 0:
                    continue
                nb = inb if op == "enc" else outb
                mib = nb / 1048576 / (ns / 1e9)
                cells.setdefault((corpus, level, op), []).append(mib)
        rows[fn] = n
    return cells, rows


def quantile(v, f):
    v = sorted(v)
    i = (len(v) - 1) * f
    lo, hi = int(i), min(int(i) + 1, len(v) - 1)
    return v[lo] + (v[hi] - v[lo]) * (i - lo)


def sep(pv, av):
    plo, phi = quantile(pv, 0.1), quantile(pv, 0.9)
    alo, ahi = quantile(av, 0.1), quantile(av, 0.9)
    if alo > phi:
        return "SEP Apple", plo, phi, alo, ahi
    if plo > ahi:
        return "SEP port", plo, phi, alo, ahi
    return "OVERLAP", plo, phi, alo, ahi


CELLS = [(c, lv, op) for c in ("text-256k.bin", "mixed-128k.bin", "zeros-64k.bin")
         for op in ("enc", "dec") for lv in (0, 1, 5, 9)]

SHORT = {"text-256k.bin": "text", "mixed-128k.bin": "mixed", "zeros-64k.bin": "zeros"}


def parse_cmp(path):
    """Parse cmp.py output -> {(cell): (bmed,blo,bhi,omed,olo,ohi,nb,no,verdict)}."""
    out, corp, op = {}, None, None
    for line in open(path):
        m = re.match(r"--- (\S+) (enc|dec) ---", line)
        if m:
            corp, op = m.group(1), m.group(2)
            continue
        m = re.match(r"\s+L(\d): base ([\d.]+) \(([\d.]+)-([\d.]+)\) opt ([\d.]+) "
                     r"\(([\d.]+)-([\d.]+)\) uplift ([+-]?[\d.]+)% n=(\d+)/(\d+) "
                     r"(SEPARATED\(opt (faster|slower)\)|OVERLAP.*)", line)
        if m and corp:
            lv = int(m.group(1))
            out[(corp, lv, op)] = (float(m.group(2)), float(m.group(3)),
                                   float(m.group(4)), float(m.group(5)),
                                   float(m.group(6)), float(m.group(7)),
                                   int(m.group(9)), int(m.group(10)),
                                   m.group(11).strip())
    return out


def main():
    ev, r1cmp = sys.argv[1], sys.argv[2]
    port, prows = load_side(f"{ev}/matrix/port")
    apple, arows = load_side(f"{ev}/matrix/apple")
    print(f"row-audit port: {[prows[k] for k in sorted(prows)]} "
          f"(want all 168, files={len(prows)})")
    print(f"row-audit apple: {[arows[k] for k in sorted(arows)]} "
          f"(want all 168, files={len(arows)})")
    ok_audit = (all(v == 168 for v in prows.values()) and len(prows) == 10
                and all(v == 168 for v in arows.values()) and len(arows) == 10)
    print("AUDIT", "PASS" if ok_audit else "FAIL")

    # cross-check vs script's own cmp output if present
    match = True
    try:
        cmpd = parse_cmp(f"{ev}/cmp-matrix.txt")
    except FileNotFoundError:
        cmpd = {}
        print("no cmp-matrix.txt to cross-check")
    res = {}
    for cell in CELLS:
        pv, av = port.get(cell, []), apple.get(cell, [])
        if not pv or not av:
            print(cell, "MISSING", len(pv), len(av))
            match = False
            continue
        v, plo, phi, alo, ahi = sep(pv, av)
        pm, am = statistics.median(pv), statistics.median(av)
        res[cell] = (pm, plo, phi, am, alo, ahi, len(pv), len(av), v)
        if cell in cmpd:
            c = cmpd[cell]
            same = (abs(pm - c[0]) < 0.005 + 1e-9 and abs(plo - c[1]) < 0.005 + 1e-9
                    and abs(phi - c[2]) < 0.005 + 1e-9 and abs(am - c[3]) < 0.005 + 1e-9
                    and abs(alo - c[4]) < 0.005 + 1e-9 and abs(ahi - c[5]) < 0.005 + 1e-9
                    and len(pv) == c[6] and len(av) == c[7])
            cv = ("SEP Apple" if c[8] == "SEPARATED(opt faster)"
                  else "SEP port" if c[8] == "SEPARATED(opt slower)" else "OVERLAP")
            if not same or cv != v:
                match = False
                print(f"MISMATCH {cell}: recompute {pm:.2f} {v} "
                      f"vs cmp {c[0]:.2f} {cv}")
    if cmpd:
        print("CMP-CROSSCHECK", "EXACT-24/24" if match else "MISMATCH-FOUND")

    r1 = parse_cmp(r1cmp)
    print(f"R1 cells parsed: {len(r1)} (want 24)")

    def gap(r):
        pm, _, _, am, _, _, _, _, _ = r
        return (pm - am) / am * 100

    order = sorted(CELLS, key=lambda c: gap(res[c]) if c in res else 1e18)
    print("\nrank | cell | port med (band) | apple med (band) | port-vs-apple | "
          "n | verdict || R1 port-vs-apple | R1 verdict | delta-pp")
    r1rank = {}
    r1order = sorted(r1, key=lambda c: (r1[c][0] - r1[c][3]) / r1[c][3] * 100)
    for i, c in enumerate(r1order, 1):
        r1rank[c] = i
    for i, c in enumerate(order, 1):
        pm, plo, phi, am, alo, ahi, nb, no, v = res[c]
        g = gap(res[c])
        corp, lv, op = c
        tag = f"{SHORT[corp]} L{lv} {op}"
        if c in r1:
            b = r1[c]
            g1 = (b[0] - b[3]) / b[3] * 100
            v1 = ("SEP Apple" if b[8] == "SEPARATED(opt faster)"
                  else "SEP port" if b[8] == "SEPARATED(opt slower)" else "OVERLAP")
            d = g - g1
            print(f"{i} | {tag} | {pm:.2f} ({plo:.2f}-{phi:.2f}) | {am:.2f} "
                  f"({alo:.2f}-{ahi:.2f}) | {g:+.1f}% | {nb}/{no} | {v} || "
                  f"{g1:+.1f}% (R1#{r1rank[c]}) | {v1} | {d:+.1f}pp")
        else:
            print(f"{i} | {tag} | {pm:.2f} | {am:.2f} | {g:+.1f}% | R1-MISSING")


if __name__ == "__main__":
    main()
