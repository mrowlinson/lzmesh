#!/usr/bin/env python3
"""R10 triage: classes, R9->R10 closure, diff attribution, shapes."""
import json, re
from collections import Counter

R1 = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec"
R9 = R1 + "/round9"
R10 = R1 + "/round10"

# pools: (shard,input,sel) -> raw_sha, raw_len
pool = {}
for s in ["%02d" % i for i in range(8)]:
    for line in open("%s/shard%s.pool.jsonl" % (R1, s)):
        r = json.loads(line)
        pool[(s, r["input"], r["selector"])] = (r["raw_sha"], r["raw_len"])

def load(rounddir):
    out = {}
    for s in ["%02d" % i for i in range(8)]:
        for line in open("%s/shard%s/findings.jsonl" % (rounddir, s)):
            r = json.loads(line)
            r["_shard"] = s
            key = (s, r["input"], r["selector"], r.get("mut_idx", "valid"))
            out[key] = r
    return out

r5 = load(R9)
r6 = load(R10)
print("R9 findings:", len(r5), "R10 findings:", len(r6))

cls = Counter()
for r in r6.values():
    cls[(r["bucket"], r["check"])] += 1
print("--- R10 classes (bucket, check) ---")
for k, c in cls.most_common():
    print("%6d %s" % (c, k))

# R10 valid-row outcomes
r6_valid_find = {(s, i, sel): r for (s, i, sel, m), r in r6.items() if m == "valid"}
print("R10 valid rows with findings:", len(r6_valid_find),
      Counter(r["bucket"] for r in r6_valid_find.values()))

# row-identity per bucket class R9 vs R10
for bucket in ("DEC_ZERO_ASYM", "DEC_DIFF", "REVERSE_ASYM", "CRASH", "NONDET"):
    k5 = {k for k, r in r5.items() if r["bucket"] == bucket}
    k6 = {k for k, r in r6.items() if r["bucket"] == bucket}
    print("--- %s: R9=%d R10=%d added=%d removed=%d" % (
        bucket, len(k5), len(k6), len(k6 - k5), len(k5 - k6)))
    keyfn = lambda k: (k[0], k[1], k[2], str(k[3]))
    for k in sorted(k6 - k5, key=keyfn)[:20]:
        r = r6[k]
        print("  ADDED", k, r["check"], r["mut"], r.get("detail", "")[:70])
    for k in sorted(k5 - k6, key=keyfn)[:40]:
        r = r5[k]
        print("  REMOVED", k, r["check"], r["mut"], r.get("detail", "")[:70])

# mutant-bytes stability on carried rows (same seeds proof)
stable = moved = 0
for k in set(r5) & set(r6):
    if r5[k].get("mut_sha") and r6[k].get("mut_sha"):
        if r5[k]["mut_sha"] == r6[k]["mut_sha"]:
            stable += 1
        else:
            moved += 1
            print("  SEED-MOVE", k)
print("carried mut rows: stable=%d moved=%d" % (stable, moved))

# shapes: R10 ZA remainder
za = [r for r in r6.values() if r["bucket"] == "DEC_ZERO_ASYM"]
print("--- ZA remainder by check ---", Counter(r["check"] for r in za))
print("--- ZA valid by selector ---",
      Counter(r["selector"] for r in za if r["check"] == "DEC_VALID"))
print("--- ZA mut by op ---",
      Counter(r["mut"] for r in za if r["check"] == "DEC_MUT").most_common())
print("--- ZA mut by selector ---",
      Counter(r["selector"] for r in za if r["check"] == "DEC_MUT"))

# DEC_DIFF attribution
print("--- DEC_DIFF rows (any) ---")
for (s, i, sel, m), r in sorted(r6.items()):
    if r["bucket"] == "DEC_DIFF":
        raw_sha, raw_len = pool[(s, i, sel)]
        print(" ", s, i, sel, r["check"], r["mut"], "m=%s" % str(m),
              "raw=%d" % raw_len, r.get("detail", ""))

# REVERSE_ASYM detail
print("--- REVERSE_ASYM rows ---")
for (s, i, sel, m), r in sorted(r6.items()):
    if r["bucket"] == "REVERSE_ASYM":
        raw_sha, raw_len = pool[(s, i, sel)]
        print(" ", s, i, sel, r["check"], r["mut"], "m=%s" % str(m),
              "raw=%d stream=%d mutlen=%s" % (
                  raw_len, r["stream_len"], r.get("mut_len", "-")))

# smallest repros per class
print("--- smallest per class ---")
best = {}
for (s, i, sel, m), r in r6.items():
    k = (r["bucket"], r["check"])
    ml = r.get("mut_len", r.get("stream_len", 9**9))
    if k not in best or ml < best[k][0]:
        best[k] = (ml, s, i, sel, m, r["mut"])
for k in sorted(best):
    print(" ", k, best[k])
