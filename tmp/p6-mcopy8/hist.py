#!/usr/bin/env python3
# hist.py — aggregate MCOPYSTAT dist-*.txt into joint (d,n) report.
# usage: python3 hist.py dist-*.txt > hist.txt
import sys, glob, re
from collections import defaultdict

def dlab(d):
    return "d%d" % d if d < 8 else ("d8-15" if d == 8 else "d16+")

files = sorted(sys.argv[1:])
print("W5 (d,n) joint distribution — bench -n 1 per cell, counts x2 (bench decodes 2x/rep).")
print("d: 1..7 exact, 8=d8-15, 9=d16+. n: 0..16 exact, 17=n17-31, 18=n32-63, 19=n64+.")
print()
grand_c = grand_b = 0
for f in files:
    cell = re.search(r"dist-(.*)\.txt", f).group(1)
    tot_c = tot_b = 0
    by_d = defaultdict(lambda: [0, 0])
    tgt_c = tgt_b = 0   # d>=8, n 8..15 (W5 word path)
    ov_c = ov_b = 0     # d 2..7 (overlap tuning; d1 = existing fill)
    d1_c = d1_b = 0
    neon_c = neon_b = 0  # d>=16, n>=16 (P3-N2 already covers)
    rows = []
    for line in open(f):
        m = re.match(r"MCOPYSTAT d=(\d+) n=(\d+) c=(\d+) b=(\d+)", line)
        if not m:
            continue
        d, n, c, b = map(int, m.groups())
        tot_c += c
        tot_b += b
        by_d[d][0] += c
        by_d[d][1] += b
        rows.append((d, n, c, b))
        if d >= 8 and 8 <= n <= 15:
            tgt_c += c
            tgt_b += b
        if 2 <= d <= 7:
            ov_c += c
            ov_b += b
        if d == 1:
            d1_c += c
            d1_b += b
        if d == 9 and (n >= 16 or n >= 17):
            neon_c += c
            neon_b += b
    grand_c += tot_c
    grand_b += tot_b
    print("== %s: calls=%d bytes=%d" % (cell, tot_c, tot_b))
    if tot_c == 0:
        continue
    ds = " ".join("%s:%d/%d" % (dlab(d), by_d[d][0], by_d[d][1])
                  for d in sorted(by_d))
    print("   by-d(calls/bytes): %s" % ds)
    print("   W5-word(d>=8,n8-15): calls=%d (%.1f%%) bytes=%d (%.1f%%)" % (
        tgt_c, 100.0 * tgt_c / tot_c, tgt_b, 100.0 * tgt_b / tot_b if tot_b else 0))
    print("   overlap(d2-7): calls=%d (%.1f%%) bytes=%d (%.1f%%)" % (
        ov_c, 100.0 * ov_c / tot_c, ov_b, 100.0 * ov_b / tot_b if tot_b else 0))
    print("   d1-fill: calls=%d bytes=%d | NEON-already(d16+,n16+): calls=%d bytes=%d (%.1f%%B)" % (
        d1_c, d1_b, neon_c, neon_b, 100.0 * neon_b / tot_b if tot_b else 0))
    # top n for d8/d9
    for d in (8, 9):
        top = sorted([(n, c, b) for (dd, n, c, b) in rows if dd == d],
                     key=lambda t: -t[1])[:6]
        if top:
            print("   %s top-n: %s" % (dlab(d), " ".join(
                "n%s:%d/%d" % (n if n <= 16 else (">=17" if n == 17 else ">=32"), c, b) for n, c, b in top)))
print()
print("GRAND calls=%d bytes=%d" % (grand_c, grand_b))
