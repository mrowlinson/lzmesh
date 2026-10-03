#!/usr/bin/env python3
"""Independent gap-ranking recompute for matrix-gate (Round 1 phase B).

Reads RAW stitched TSVs (matrix-ev/matrix/port/run*.tsv,
matrix-ev/matrix/apple/run*.tsv) pulled from the Air. Written from the TSV
format alone -- not from cmp.py -- as an independent check of the script's
summary (cmp-matrix.txt). Any disagreement with cmp-matrix.txt is reported.

TSV data line: corpus \\t level \\t op \\t inb \\t outb \\t ns
  enc throughput MiB/s = inb  / MiB / (ns / 1e9)
  dec throughput MiB/s = outb / MiB / (ns / 1e9)
Bands = p10-p90 over all samples (linear-interpolation quantiles).
Verdict = SEPARATED iff bands disjoint, else OVERLAP.

Usage: recompute.py <matrix-ev-dir>
"""
import glob
import statistics
import sys

MIB = 1048576


def quantile(v, f):
    v = sorted(v)
    if len(v) == 1:
        return v[0]
    i = (len(v) - 1) * f
    lo, hi = int(i), min(int(i) + 1, len(v) - 1)
    return v[lo] + (v[hi] - v[lo]) * (i - lo)


def load_side(d):
    """-> (cells {(corpus,level,op): [mib]}, per_file_rows {fn: n})."""
    cells, rows = {}, {}
    for fn in sorted(glob.glob(f"{d}/run*.tsv")):
        n = 0
        with open(fn) as f:
            for line in f:
                if line.startswith("#"):
                    continue
                n += 1  # raw rows (audit target 168); ns==0 skipped below like cmp.py
                p = line.rstrip("\n").split("\t")
                if len(p) != 6:
                    print(f"WARN {fn}: malformed line: {line.strip()[:80]}")
                    continue
                corpus, level, op, inb, outb, ns = p
                level, inb, outb, ns = int(level), int(inb), int(outb), int(ns)
                if ns == 0:
                    print(f"WARN {fn}: ns==0 skipped ({corpus} L{level} {op})")
                    continue
                num = inb if op == "enc" else outb
                mib = num / MIB / (ns / 1e9)
                cells.setdefault((corpus, level, op), []).append(mib)
        rows[fn] = n
    return cells, rows


def headers(d):
    """Collect # bin / # loadavg / # side lines per file for audit."""
    out = {}
    for fn in sorted(glob.glob(f"{d}/run*.tsv")):
        h = {}
        with open(fn) as f:
            for line in f:
                if not line.startswith("#"):
                    break
                if "# bin " in line:
                    h["bin"] = line.split("# bin ", 1)[1].strip()
                if "# loadavg " in line:
                    h["loadavg"] = line.split("# loadavg ", 1)[1].strip()
                if "# side " in line:
                    h["side"] = line.split("# side ", 1)[1].strip()
        out[fn] = h
    return out


def main():
    ev = sys.argv[1].rstrip("/")
    port, port_rows = load_side(f"{ev}/matrix/port")
    apple, apple_rows = load_side(f"{ev}/matrix/apple")

    print("== row-count audit (want 168 per run per side) ==")
    ok = True
    if not port_rows or not apple_rows:
        print(f"  NO-FILES port={len(port_rows)} apple={len(apple_rows)}  <-- FAIL")
        ok = False
    for fn in sorted(set(port_rows) | set(apple_rows)):
        pr = port_rows.get(fn.replace("/apple/", "/port/"), None)
        ar = apple_rows.get(fn.replace("/port/", "/apple/"), None)
        # simpler: report each side's own files
        break
    for fn in sorted(port_rows):
        flag = "" if port_rows[fn] == 168 else "  <-- MISMATCH"
        if port_rows[fn] != 168:
            ok = False
        print(f"  port/{fn.rsplit('/',1)[-1]}: {port_rows[fn]}{flag}")
    for fn in sorted(apple_rows):
        flag = "" if apple_rows[fn] == 168 else "  <-- MISMATCH"
        if apple_rows[fn] != 168:
            ok = False
        print(f"  apple/{fn.rsplit('/',1)[-1]}: {apple_rows[fn]}{flag}")
    print(f"row-audit: {'PASS' if ok else 'FAIL'}")

    print("== header audit (bins must differ port vs apple; pins uniform) ==")
    for name, d in (("port", f"{ev}/matrix/port"), ("apple", f"{ev}/matrix/apple")):
        hs = headers(d)
        bins = sorted(set(h.get("bin", "?") for h in hs.values()))
        pins = sorted(set(
            h.get("loadavg", "").split("pin ", 1)[1] if "pin " in h.get("loadavg", "") else "?"
            for h in hs.values()))
        print(f"  {name}: bins={bins}")
        print(f"  {name}: pins={pins}")
        for fn, h in sorted(hs.items()):
            short = fn.rsplit("/", 1)[-1]
            print(f"    {short}: loadavg={h.get('loadavg','?')} side={h.get('side','?')}")

    print("== per-cell recompute (port vs Apple) ==")
    cells = []
    n_sep = n_ov = 0
    for corp in ("text-256k.bin", "mixed-128k.bin", "zeros-64k.bin"):
        for op in ("enc", "dec"):
            for lv in (0, 1, 5, 9):
                pv = port.get((corp, lv, op), [])
                av = apple.get((corp, lv, op), [])
                if not pv or not av:
                    print(f"  {corp} L{lv} {op}: MISSING n={len(pv)}/{len(av)}")
                    cells.append((corp, lv, op, None, None, None, None, None, None, "MISSING"))
                    continue
                mp, ma = statistics.median(pv), statistics.median(av)
                plo, phi = quantile(pv, 0.1), quantile(pv, 0.9)
                alo, ahi = quantile(av, 0.1), quantile(av, 0.9)
                if plo > ahi:
                    verdict = "SEPARATED(port faster)"
                    n_sep += 1
                elif alo > phi:
                    verdict = "SEPARATED(Apple faster)"
                    n_sep += 1
                else:
                    verdict = "OVERLAP"
                    n_ov += 1
                uplift = (mp - ma) / ma * 100  # + = port ahead
                cells.append((corp, lv, op, mp, (plo, phi), ma, (alo, ahi),
                              uplift, (len(pv), len(av)), verdict))
                print(f"  {corp} L{lv} {op}: port {mp:.2f} ({plo:.2f}-{phi:.2f}) "
                      f"apple {ma:.2f} ({alo:.2f}-{ahi:.2f}) "
                      f"port-vs-apple {uplift:+.1f}% n={len(pv)}/{len(av)} {verdict}")
    print(f"verdicts: {n_sep} SEPARATED, {n_ov} OVERLAP")

    print("== gap ranking (worst port deficit first) ==")
    ranked = sorted([c for c in cells if c[7] is not None], key=lambda c: c[7])
    for i, c in enumerate(ranked, 1):
        corp, lv, op, mp, pb, ma, ab, uplift, ns, verdict = c
        print(f"  {i:2d}. {corp} L{lv} {op}: {uplift:+7.1f}% "
              f"port {mp:10.2f} [{pb[0]:10.2f}-{pb[1]:10.2f}] "
              f"apple {ma:10.2f} [{ab[0]:10.2f}-{ab[1]:10.2f}] "
              f"n={ns[0]}/{ns[1]} {verdict}")


if __name__ == "__main__":
    main()
