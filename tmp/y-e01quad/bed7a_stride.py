#!/usr/bin/env python3
"""y-e01quad bed7a: port stride-visit simulation in s12/s13 seas.

step = 1+(litrun>>8) on miss; rep-immediate take at first visited pos
with len>=2 match (rep0). Intersect visits with oracle take sites +
content opps. Decides stride-jump-over vs suppression.
"""
import sys
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/port/tests/battery")
sys.path.insert(0, R + "/tmp/hint-um1")
from battery import corpus_for_seed

def get_input(seed, size, pat):
    for iid, data in corpus_for_seed(seed, "full"):
        parts = iid.split("-")
        if len(parts) != 3 or "p" in parts[1]:
            continue
        if int(parts[0][1:]) == seed and int(parts[1][1:]) == size \
           and parts[2] == pat:
            return data
    raise KeyError((seed, size, pat))

def d1len(data, p):
    if p < 1 or p + 1 >= len(data):
        return 0
    if data[p] != data[p - 1] or data[p + 1] != data[p]:
        return 0
    L = 2
    n = len(data)
    while p + L < n and data[p + L] == data[p - 1 + L]:
        L += 1
    return L

for (seed, size, start, end, orsites) in (
        (13, 65535, 9885, 17881, (16425, 16520, 17881)),
        (12, 65536, 13548, 18835, (16408, 16524, 16625, 18835))):
    data = get_input(seed, size, "alphabet")
    # opps: d1len>=2 in (start,end)
    opps = [p for p in range(start + 1, end) if d1len(data, p) >= 2]
    # simulate visits
    visits = []
    pos = start
    while pos < end:
        visits.append(pos)
        lr = pos - start
        step = 1 + (lr >> 8)
        pos += step
    vset = set(visits)
    print(f"=== s{seed:02d} sea [{start},{end}): {len(visits)} visits, "
          f"{len(opps)} d1-opps")
    print(f"  oracle sites in visits: "
          f"{[(s, s in vset) for s in orsites]}")
    hit_opps = [p for p in opps if p in vset]
    print(f"  opps LANDED: {len(hit_opps)} {hit_opps[:12]}")
    # rep-immediate check: first landed opp would take (if no suppression)
    if hit_opps:
        print(f"  FIRST landed opp @{hit_opps[0]} (port took nothing -> "
              f"SUPPRESSION gap, not stride)")
    else:
        print(f"  stride avoids all {len(opps)} opps -> STRIDE phase gap")
    # visit landing detail near oracle sites
    for s in orsites:
        near = [v for v in visits if abs(v - s) <= 30]
        print(f"  visits within 30 of {s}: {near}")
    sys.stdout.flush()
