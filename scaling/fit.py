#!/usr/bin/env python3
"""fit.py — log-log slope fits for scaling TSVs (scaling lane R2-4).

Reads th TSV files (family level mode sizeMiB side round rep plen ns),
medians per cell, OLS log2(ns) ~ a + b*log2(sizeMiB) per
(family, level, mode, side). Prints markdown tables + CSV.
Usage: fit.py <tsv...>  (TSV rows merged; later files' # headers ignored)
"""
import sys, math, statistics, csv

rows = []
for path in sys.argv[1:]:
    for line in open(path):
        line = line.rstrip("\n")
        if not line or line.startswith("#"):
            continue
        f = line.split("\t")
        if len(f) != 9:
            print("BADLINE", path, line[:120], file=sys.stderr)
            continue
        fam, lev, mode, mib, side, rnd, rep, plen, ns = f
        rows.append((fam, lev, mode, int(mib), side, int(ns), int(plen)))

cells = {}
for fam, lev, mode, mib, side, ns, plen in rows:
    cells.setdefault((fam, lev, mode, mib, side), []).append(ns)

med = {k: statistics.median(v) for k, v in cells.items()}

def slope(pts):
    xs = [math.log2(m) for m, _ in pts]
    ys = [math.log2(t) for _, t in pts]
    n = len(xs)
    mx = sum(xs) / n; my = sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    b = sxy / sxx if sxx else float("nan")
    a = my - b * mx
    # R^2
    ss_tot = sum((y - my) ** 2 for y in ys)
    ss_res = sum((y - (a + b * x)) ** 2 for x, y in zip(xs, ys))
    r2 = 1 - ss_res / ss_tot if ss_tot else float("nan")
    return b, a, r2

fams = sorted(set(r[0] for r in rows))
print("## Slope fits (log2 time vs log2 sizeMiB, OLS on cell medians)\n")
print("| family | level | mode | side | slope | R2 | points |")
print("|---|---|---|---|---|---|---|")
fits = []
for fam in fams:
    for lev in ["e05", "e09"]:
        for mode in ["ST", "MT"]:
            for side in ["ours", "apple"]:
                pts = sorted((mib, med[k]) for k in med
                             for (f2, l2, mo2, mib, s2) in [k]
                             if f2 == fam and l2 == lev and mo2 == mode and s2 == side)
                if len(pts) < 3:
                    continue
                # for apple, ST/MT invocations both measure same thing;
                # caller should pool by passing mode=ALL files renamed.
                b, a, r2 = slope(pts)
                fits.append((fam, lev, mode, side, b, r2, pts))
                print(f"| {fam} | {lev} | {mode} | {side} | {b:.3f} | {r2:.4f} | {len(pts)} |")

print("\n## Median time ms (ours ST / ours MT / apple) and ns-per-byte\n")
print("| family | level | MiB | oursST ms | oursMT ms | apple ms | ST ns/B | MT ns/B | apple ns/B | ratioST | ratioMT |")
print("|---|---|---|---|---|---|---|---|---|---|---|")
def get(fam, lev, mode, mib, side):
    return med.get((fam, lev, mode, mib, side))
for fam in fams:
    for lev in ["e05", "e09"]:
        for mib in [1, 4, 16, 64, 256]:
            st = get(fam, lev, "ST", mib, "ours")
            mt = get(fam, lev, "MT", mib, "ours")
            ap = get(fam, lev, "MT", mib, "apple") or get(fam, lev, "ST", mib, "apple")
            nb = mib << 20
            def ms(x): return f"{x/1e6:.2f}" if x else "-"
            def nsb(x): return f"{x/nb:.3f}" if x else "-"
            def ratio(x): return f"{x/ap:.2f}x" if x and ap else "-"
            print(f"| {fam} | {lev} | {mib} | {ms(st)} | {ms(mt)} | {ms(ap)} | {nsb(st)} | {nsb(mt)} | {nsb(ap)} | {ratio(st)} | {ratio(mt)} |")

with open("/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/scaling/tmp-api-tmp/work/ev/scaling-fits.csv", "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["family", "level", "mode", "side", "slope", "R2", "points"])
    for fam, lev, mode, side, b, r2, pts in fits:
        w.writerow([fam, lev, mode, side, f"{b:.4f}", f"{r2:.4f}", len(pts)])
    w.writerow([])
    w.writerow(["family", "level", "MiB", "oursST_ms", "oursMT_ms", "apple_ms", "oursST_ns_per_byte", "oursMT_ns_per_byte", "apple_ns_per_byte"])
    for fam in fams:
        for lev in ["e05", "e09"]:
            for mib in [1, 4, 16, 64, 256]:
                st = get(fam, lev, "ST", mib, "ours"); mt = get(fam, lev, "MT", mib, "ours")
                ap = get(fam, lev, "MT", mib, "apple") or get(fam, lev, "ST", mib, "apple")
                nb = mib << 20
                w.writerow([fam, lev, mib,
                            f"{st/1e6:.4f}" if st else "",
                            f"{mt/1e6:.4f}" if mt else "",
                            f"{ap/1e6:.4f}" if ap else "",
                            f"{st/nb:.4f}" if st else "",
                            f"{mt/nb:.4f}" if mt else "",
                            f"{ap/nb:.4f}" if ap else ""])
print("\nwrote ev/scaling-fits.csv", file=sys.stderr)
