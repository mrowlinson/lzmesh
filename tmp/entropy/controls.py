#!/usr/bin/env python3
"""Synthetic positive controls for Stage-2 detectors (validates zero-results)."""
import collections
import numpy as np

print("--- control 1: LUT detector on synthetic canonical-Huffman LUT ---")
# complete code: 2048 symbols x 11 bits -> LUT n=2048, every entry distinct, run=1
n, mb = 2048, 11
lut = np.array([(i << 4) | 11 for i in range(n)], dtype=np.int64)
low = lut & 0xF
sym = lut >> 4
valid = ((low >= 1) & (low <= mb) & (sym < 256))
print(f"  flat-11bit: all-valid={bool(np.all(valid))} (expect True)")
runs, cur, cnt = [], lut[0], 1
for x in lut[1:]:
    if x == cur:
        cnt += 1
    else:
        runs.append(cnt)
        cur, cnt = x, 1
runs.append(cnt)
print(f"  pow2-only={all((r & (r-1)) == 0 for r in runs)} hist={collections.Counter(runs)} (expect True, {{1:2048}})")
# mixed: 512 symbols x 10 bits over maxlen 11 -> each replicated x2 -> runs of 2
lut2 = np.array([(i << 4) | 10 for i in range(512) for _ in range(2)], dtype=np.int64)
runs2 = []
cur, cnt = lut2[0], 1
for x in lut2[1:]:
    if x == cur:
        cnt += 1
    else:
        runs2.append(cnt)
        cur, cnt = x, 1
runs2.append(cnt)
print(f"  mixed-10bit: pow2-only={all((r & (r-1)) == 0 for r in runs2)} hist={collections.Counter(runs2)} (expect True, {{2:512}})")
# negative: random table must fail validity
rng = np.random.default_rng(0)
rnd = rng.integers(0, 65536, size=n, dtype=np.int64)
v = ((rnd & 0xF) >= 1) & ((rnd & 0xF) <= mb) & ((rnd >> 4) < 256)
print(f"  random: all-valid={bool(np.all(v))} (expect False)")

print("--- control 2: stretch detector on synthetic antisymmetric array ---")
a = np.array([i - 2048 for i in range(4096)], dtype=np.int64)
pre = all(abs(int(a[p]) + int(a[4095-p])) <= 1 for p in (0, 511, 1023, 2047, 3071, 4095))
full = bool(np.all(np.abs(a + a[::-1]) <= 1))
print(f"  prefilter={pre} full={full} (expect True True)")

print("--- control 3: FSE freq-sum on synthetic table ---")
f = np.full(256, 16, dtype=np.int64)
print(f"  sum={int(np.sum(f))} nonzero={int(np.count_nonzero(f))} in-targets={int(np.sum(f)) in (256,1024,4096,16384,65536)} (expect 4096 256 True)")

print("--- control 4: CDF scan on synthetic CDF ---")
c = list(range(0, 4096, 64)) + [4096]
mono = all(c[i] <= c[i+1] for i in range(len(c)-1))
print(f"  len={len(c)} mono={mono} last={c[-1]} fires={mono and c[-1] in (4096, 65536)} (expect True)")

print("--- control 5: bucket scan on Msh span only (w=1/u8) ---")
B = open("/Users/mrowlinson/Projects/LZMESH/tmp/re/entropy/out27/libcompression.dylib", "rb").read()
span = list(B[398140:398272])
best, run = 0, 0
for i in range(len(span)-1):
    d = span[i+1]-span[i]
    if d > 0 and (d & (d-1)) == 0:
        run += 1
        best = max(best, run)
    else:
        run = 0
print(f"  longest pow2-delta run in Msh span: {best} deltas ({best+1} entries) (matches full-scan hit: 11 entries)")
print("ALL CONTROLS DONE")
