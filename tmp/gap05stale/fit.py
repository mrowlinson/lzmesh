#!/usr/bin/env python3
"""fit bit-C rule from own logs. No other inputs."""
import json, glob, collections
# need lane bytes: re-derive lane payloads? logs lack raw bytes. Recompute bit C-1
# from saved (final, k): bit C-1 = LSB of data in final byte region = (final >> (8-k-1)) & 1 for k<8... careful k=0 skip.
# bit C = pad&1.
res = collections.Counter(); table = collections.Counter()
for p in sorted(glob.glob('logs/cell-*.json')):
    l = json.load(open(p))
    for b in l.get('blocks', []):
        for ld in b.get('lanes_detail') or []:
            if ld['L'] == 0 or ld['k'] == 0: continue
            k = ld['k']; f = ld['final']
            bitC = ld['pad'] & 1 if isinstance(ld['pad'], int) else None
            # bit C-1 = highest data bit in final byte = bit (8-k-1)
            bitCm1 = (f >> (8 - k - 1)) & 1 if k <= 7 else None
            bit0 = f & 1
            res[(bitC, bitCm1)] += 1
            table[(k, bitC, bitCm1)] += 1
print("(bitC,bitCm1)->n:", sorted(res.items()))
agree = res[(0,0)] + res[(1,1)]; tot = sum(res.values())
print(f"bitC==bitCm1: {agree}/{tot} = {agree/tot:.4f}")
print("by k:")
for k in range(1, 8):
    a = table[(k,0,0)] + table[(k,1,1)]; t = sum(table[(k,i,j)] for i in (0,1) for j in (0,1))
    print(f"  k={k}: agree {a}/{t} = {a/t:.4f} " +
          " ".join(f"({i},{j}):{table[(k,i,j)]}" for i in (0,1) for j in (0,1)))
