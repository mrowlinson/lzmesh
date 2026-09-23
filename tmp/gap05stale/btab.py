#!/usr/bin/env python3
"""B table: (lastL,k)->P + lastS for ambiguous. Own harness only."""
import sys, json, collections
sys.path.insert(0, '.')
from probe import enc_bytes, dec_bytes, walk, parse_comp, analyze_block, GENS

B = json.load(open("L00B.json"))
bkeys = set((x[0], x[1], x[2], x[3], x[4]) for x in B if x[0] != "BITC1!")
from collections import defaultdict
groups = defaultdict(list)
for k in bkeys:
    groups[k[:3]].append(k)
tab = collections.Counter()
amb = []
for (corp, N, seed), keys in sorted(groups.items()):
    data = GENS[corp](N, seed)
    e = enc_bytes(data, 0xE00)
    blocks, ok, _ = walk(e)
    assert ok
    for bi, b in enumerate(blocks):
        if b["tag"] != 1: continue
        pb = parse_comp(e, b)
        ab = analyze_block(e, pb)
        lastL = ab["snaps"]["lastL"]; lastS = ab["snaps"]["lastS"]
        for ld in ab["lanes_detail"]:
            if ld["L"] == 0 or ld["k"] == 0: continue
            if (corp, N, seed, bi, ld["lane"]) in bkeys:
                tab[(lastL[ld["lane"]], ld["k"], ld["pad"])] += 1
                amb.append((corp, N, seed, bi, ld["lane"], lastL[ld["lane"]],
                            lastS[ld["lane"]], ld["C"], ld["L"], ld["k"],
                            ld["final"], ld["pad"]))
print("(lastL,k,pad)->n:")
for k in sorted(tab): print("  ", k, tab[k])
print("== rows with lastL=7,k=7 and lastL=10,k=6 (multi-P?) ==")
for r in amb:
    if (r[5], r[9]) in ((7, 7), (10, 6), (7, 6)):
        print(f"  corp={r[0]} N={r[1]} S={r[2]} bi={r[3]} lane={r[4]} lastL={r[5]} "
              f"lastS={r[6]:#04x} C={r[7]} L={r[8]} k={r[9]} fin={r[10]:#04x} pad={r[11]}")
