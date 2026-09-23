#!/usr/bin/env python3
"""probe_za_census — parse-only census of ZA-415: mutation site vs layout (oracle-only; no oracle calls)."""
import sys, json, hashlib, random, struct
from collections import Counter
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe')

R8 = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec/round8/'

def seed_rng(i, s, x):
    h = hashlib.sha256(("%s|%s|%d" % (i, s, x)).encode()).digest()
    return random.Random(int.from_bytes(h[:8], "big"))

rows = []
buckets = Counter()
for sh in range(8):
    for line in open(f"{R8}shard{sh:02d}/findings.jsonl"):
        r = json.loads(line)
        buckets[r.get("bucket")] += 1
        if "ZERO" in (r.get("bucket") or ""):
            rows.append((sh, r))
print("buckets:", dict(buckets))
print("ZA rows:", len(rows))

def sites_of(r, n):
    rng = seed_rng(r["input"], r["selector"], r["mut_idx"])
    op = r["mut"]
    if op == "swap2":
        i = rng.randrange(n - 1); return [i, i + 1], op
    if op == "byte1":
        return rng.sample(range(n), 1), op
    if op == "byte4":
        i = rng.randrange(n - 3); return [i, i + 1, i + 2, i + 3], op
    if op == "bit1":
        s = rng.randrange(n * 8); return [s // 8], op
    if op == "bit3":
        return sorted(set(s // 8 for s in rng.sample(range(n * 8), 3))), op
    return [], op

S = Counter()
algshape = Counter()
bofo = Counter()
ex = []
for sh, r in rows:
    m = open(f"{R8}shard{sh:02d}/vectors/{r['vector']}", 'rb').read()
    n = len(m)
    sites, op = sites_of(r, n)
    # parse framing
    tag = m[0] if n else -1
    if tag != 1 or n < 9:
        S[f"{op}:non-COMP(tag={tag:#x})"] += 1
        continue
    ds, bo, fo = struct.unpack_from("<IHH", m, 1)
    bofo["bo==fo" if bo == fo else "fo>bo"] += 1
    ib = idxs = None
    if fo > bo and n > fo - 1:
        ib = m[fo - 1] >> 3
        idxs = max(4, (7 * ib + 12) >> 3) if 1 <= ib <= 31 else None
    modes = tc = None
    if n >= fo + 10:
        modes, tc = struct.unpack_from("<HH", m, fo)
    algshape[f"e{r['selector'][2:]}-bo{'=' if bo == fo else '>'}fo-m{modes & 7 if modes is not None else '?'}"] += 1
    # classify each site
    for s in sites:
        if s < 9:
            S[f"{op}:hdr[{s}]"] += 1
        elif bo == fo and 9 <= s < bo:
            S[f"{op}:rep-pre[{s}]"] += 1
        elif bo == fo and bo <= s < bo + 10:
            S[f"{op}:footer[{s - bo}]"] += 1
        elif bo == fo:
            S[f"{op}:trailer[{s}]"] += 1
        elif 9 <= s < bo:
            S[f"{op}:rep-pre[{s}]"] += 1
        elif bo <= s < fo - (idxs or 0):
            S[f"{op}:payload[{s}]"] += 1
        elif idxs and fo - idxs <= s < fo:
            S[f"{op}:index[{s}]"] += 1
        elif fo <= s < fo + 10:
            S[f"{op}:footer[{s - fo}]"] += 1
        else:
            S[f"{op}:trailer[{s}]"] += 1
print("\nbo/fo:", dict(bofo))
print("\nalg/shape:", dict(algshape))
print("\nsite classes:")
for k in sorted(S):
    print(f"  {k}: {S[k]}")
