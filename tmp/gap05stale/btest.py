#!/usr/bin/env python3
"""test B: pad == rev8(lastL)>>m ? + trigger? Own harness only."""
import sys, json, collections
sys.path.insert(0, '.')
from probe import enc_bytes, dec_bytes, walk, parse_comp, analyze_block, GENS

def rev8(x):
    r = 0
    for _ in range(8):
        r = (r << 1) | (x & 1); x >>= 1
    return r

B = json.load(open("L00B.json"))
bkeys = set((x[0], x[1], x[2], x[3], x[4]) for x in B if x[0] != "BITC1!")
print(f"B lanes to test: {len(bkeys)}")
match = miss = 0
lastL_B = collections.Counter()
lastL_clean = collections.Counter()
missrows = []
# group by (corp,N,seed) to avoid re-encode per lane
from collections import defaultdict
groups = defaultdict(list)
for k in bkeys:
    groups[k[:3]].append(k)
tested = 0
for (corp, N, seed), keys in sorted(groups.items()):
    data = GENS[corp](N, seed)
    e = enc_bytes(data, 0xE00)
    blocks, ok, _ = walk(e)
    assert ok
    wantbi = set(k[3] for k in keys)
    for bi, b in enumerate(blocks):
        if b["tag"] != 1: continue
        pb = parse_comp(e, b)
        ab = analyze_block(e, pb)
        assert ab["decode"] == "ok"
        lastL = ab["snaps"]["lastL"]
        for ld in ab["lanes_detail"]:
            if ld["L"] == 0 or ld["k"] == 0: continue
            key = (corp, N, seed, bi, ld["lane"])
            m = 8 - ld["k"]
            pred = rev8(lastL[ld["lane"]]) >> m if lastL[ld["lane"]] else None
            if key in bkeys:
                tested += 1
                lastL_B[lastL[ld["lane"]]] += 1
                if pred == ld["pad"]: match += 1
                else:
                    miss += 1
                    missrows.append((key, ld["k"], ld["final"], ld["pad"], lastL[ld["lane"]], pred))
            else:
                lastL_clean[lastL[ld["lane"]]] += 1
print(f"tested={tested} match={match} miss={miss}")
print("lastL on B-lanes:", sorted(lastL_B.items()))
print("lastL on clean L00 lanes:", sorted(lastL_clean.items()))
for r in missrows[:25]: print("MISS:", r)
