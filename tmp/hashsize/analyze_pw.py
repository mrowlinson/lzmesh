#!/usr/bin/env python3
"""analyze_pw.py — parse prefix_whole.log into divergence matrix."""
import re, collections

log = open("prefix_whole.log").read().splitlines()
cur_file = cur_sel = None
# stats: (file, sel) -> list of (n, same_cl, K, Kident, fd, D0eq, ds_p, ds_w)
rows = []
for line in log:
    m = re.match(r"=== (\S+) sel=(0x\w+) N=\d+ out=\d+ ds_w=(\[.*?\])", line)
    if m:
        cur_file, cur_sel, ds_w = m.group(1), m.group(2), m.group(3)
        continue
    m2 = re.match(r"\s*n=\s*(\d+).*?same_cl=(\S+)\s+K=(\d+).*?D0eq=(\d)\s+fd=(-?\d+)\s+Kident=(\S+)", line)
    if m2 and cur_file:
        n = int(m2.group(1)); same_cl = m2.group(2); K = int(m2.group(3))
        D0eq = int(m2.group(4)); fd = int(m2.group(5)); Kident = m2.group(6)
        rows.append((cur_file, cur_sel, n, same_cl, K, Kident, fd, D0eq, line.strip()))

# summary per (file, sel)
from collections import defaultdict
groups = defaultdict(list)
for r in rows:
    groups[(r[0], r[1])].append(r)

for (f, sel), lst in sorted(groups.items()):
    total = len(lst)
    kge1 = [r for r in lst if r[4] >= 1]
    diff_hash = [r for r in lst if r[4] >= 1 and r[3] == "0"]
    same_hash = [r for r in lst if r[4] >= 1 and r[3] == "1"]
    na_hash = [r for r in lst if r[4] >= 1 and r[3] == "NA"]
    no_diff = [r for r in diff_hash if r[5] == "NO"]
    no_same = [r for r in same_hash if r[5] == "NO"]
    yes_diff = [r for r in diff_hash if r[5] == "YES"]
    print(f"{f} {sel}: total={total} K>=1={len(kge1)} diff_hash(K>=1)={len(diff_hash)} same_hash={len(same_hash)} NA={len(na_hash)}")
    print(f"  diff_hash+K>=1: YES={len(yes_diff)} NO={len(no_diff)}")
    if no_diff:
        for r in no_diff:
            print(f"    NO diff n={r[2]} K={r[4]} fd={r[6]} D0eq={r[7]}")
    if no_same:
        print(f"  same_hash+K>=1: NO={len(no_same)} (tail/fallback, not hash)")
        for r in no_same:
            print(f"    NO same n={r[2]} K={r[4]} fd={r[6]} D0eq={r[7]}")
    # list YES diff examples (evidence against)
    if yes_diff:
        ns = sorted(r[2] for r in yes_diff)
        print(f"  YES diff n list (first 10): {ns[:10]} ... total {len(ns)}")

# overall counts
diff_all = [r for r in rows if r[4] >= 1 and r[3] == "0"]
print(f"\nOVERALL diff_hash+K>=1: total={len(diff_all)} YES={sum(1 for r in diff_all if r[5]=='YES')} NO={sum(1 for r in diff_all if r[5]=='NO')} N/A={sum(1 for r in diff_all if r[5].startswith('N'))}")
print(f"NO details (diff_hash):")
for r in sorted(diff_all):
    if r[5] == "NO":
        print(f"  {r[0]} {r[1]} n={r[2]} K={r[4]} D0eq={r[7]} fd={r[6]}")
