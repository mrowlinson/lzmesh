#!/usr/bin/env python3
"""B matrix: (lastL,k)->{pad,CLEAN} all L00 lanes + main19 check. Own harness."""
import sys, json, collections
sys.path.insert(0, '.')
from probe import enc_bytes, dec_bytes, walk, parse_comp, analyze_block, GENS

B = json.load(open("L00B.json"))
bkeys = set((x[0], x[1], x[2], x[3], x[4]) for x in B if x[0] != "BITC1!")
mat = collections.Counter()   # (lastL,k, outcome) outcome=pad or 'CLEAN'
nB = 0
for corp in ["TEXT", "MIX"]:
    for N in [30000, 60000, 100000]:
        for seed in [1, 2, 3, 4, 5]:
            data = GENS[corp](N, seed)
            e = enc_bytes(data, 0xE00)
            blocks, ok, _ = walk(e)
            assert ok
            for bi, b in enumerate(blocks):
                if b["tag"] != 1: continue
                pb = parse_comp(e, b)
                ab = analyze_block(e, pb)
                assert ab["decode"] == "ok"
                lastL = ab["snaps"]["lastL"]
                for ld in ab["lanes_detail"]:
                    if ld["L"] == 0 or ld["k"] == 0: continue
                    hi = ld["pad"] >> 1
                    key = (corp, N, seed, bi, ld["lane"])
                    isB = key in bkeys
                    if isB: nB += 1
                    assert (hi != 0) == isB, key
                    out = ld["pad"] if isB else "CLEAN"
                    mat[(lastL[ld["lane"]], ld["k"], out)] += 1
print(f"B lanes re-found: {nB}")
print("== matrix (lastL,k,outcome)->n ==")
for lastL in sorted(set(k[0] for k in mat)):
    row = []
    for k in range(1, 8):
        cells = [(o, n) for (ll, kk, o), n in mat.items() if ll == lastL and kk == k]
        tot = sum(n for _, n in cells)
        if tot == 0:
            row.append(f"k{k}:--")
            continue
        desc = ",".join(f"{o}x{n}" for o, n in sorted(cells, key=str))
        row.append(f"k{k}:{desc}")
    print(f"lastL={lastL}: " + " ".join(row))
# main-19 vs table
TAB = {(7,6):32,(7,7):96,(9,4):8,(9,5):8,(9,6):8,(9,7):72,(10,4):8,(10,5):8,(10,6):40,(10,7):40}
ev = json.load(open("EVENTS.json"))
mainB = [x for x in ev if x["pad"] != 1]
print(f"main multibit: {len(mainB)}")
okm = 0
for x in mainB:
    # need lastL: recompute via harness
    data = GENS[x["corp"]](60000, x["seed"])
    ee = enc_bytes(data, 0xE00)
    blocks, okk, _ = walk(ee)
    b = [bb for bb in blocks if bb["tag"] == 1][x["bi"] - sum(1 for bb in blocks[:x["bi"]] if bb["tag"] == 0) * 0] \
        if False else None
    # bi indexes all blocks; find bi-th block overall then map
    bb = blocks[x["bi"]]
    assert bb["tag"] == 1
    ppb = parse_comp(ee, bb); aab = analyze_block(ee, ppb)
    ll = aab["snaps"]["lastL"][x["lane"]]
    pred = TAB.get((ll, x["k"]), "CLEAN?")
    okm += (pred == x["pad"])
    print(f"  {x['corp']}-S{x['seed']} bi={x['bi']} lane={x['lane']} lastL={ll} k={x['k']} pad={x['pad']} pred={pred} {'OK' if pred==x['pad'] else 'MISS'}")
print(f"main19 vs TAB: {okm}/{len(mainB)}")
