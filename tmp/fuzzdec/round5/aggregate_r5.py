#!/usr/bin/env python3
"""R5 triage: classes, R4->R5 closure, diff attribution, shapes."""
import json, re
from collections import Counter

R1 = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec"
R4 = R1 + "/round4"
R5 = R1 + "/round5"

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

r4 = load(R4)
r5 = load(R5)
print("R4 findings:", len(r4), "R5 findings:", len(r5))

cls = Counter()
for r in r5.values():
    cls[(r["bucket"], r["check"])] += 1
print("--- R5 classes (bucket, check) ---")
for k, c in cls.most_common():
    print("%6d %s" % (c, k))

# R5 valid-row outcomes
r4_valid_find = {(s, i, sel): r for (s, i, sel, m), r in r5.items() if m == "valid"}
print("R5 valid rows with findings:", len(r4_valid_find),
      Counter(r["bucket"] for r in r4_valid_find.values()))

# row-identity per bucket class R4 vs R5
for bucket in ("DEC_ZERO_ASYM", "DEC_DIFF", "REVERSE_ASYM", "CRASH", "NONDET"):
    k3 = {k for k, r in r4.items() if r["bucket"] == bucket}
    k4 = {k for k, r in r5.items() if r["bucket"] == bucket}
    print("--- %s: R4=%d R5=%d added=%d removed=%d" % (
        bucket, len(k3), len(k4), len(k4 - k3), len(k3 - k4)))
    keyfn = lambda k: (k[0], k[1], k[2], str(k[3]))
    for k in sorted(k4 - k3, key=keyfn)[:20]:
        r = r5[k]
        print("  ADDED", k, r["check"], r["mut"], r.get("detail", "")[:70])
    for k in sorted(k3 - k4, key=keyfn)[:40]:
        r = r4[k]
        print("  REMOVED", k, r["check"], r["mut"], r.get("detail", "")[:70])

# mutant-bytes stability on carried rows (same seeds proof)
stable = moved = 0
for k in set(r4) & set(r5):
    if r4[k].get("mut_sha") and r5[k].get("mut_sha"):
        if r4[k]["mut_sha"] == r5[k]["mut_sha"]:
            stable += 1
        else:
            moved += 1
            print("  SEED-MOVE", k)
print("carried mut rows: stable=%d moved=%d" % (stable, moved))

# shapes: R5 ZA remainder
za = [r for r in r5.values() if r["bucket"] == "DEC_ZERO_ASYM"]
print("--- ZA remainder by check ---", Counter(r["check"] for r in za))
print("--- ZA valid by selector ---",
      Counter(r["selector"] for r in za if r["check"] == "DEC_VALID"))
print("--- ZA mut by op ---",
      Counter(r["mut"] for r in za if r["check"] == "DEC_MUT").most_common())
print("--- ZA mut by selector ---",
      Counter(r["selector"] for r in za if r["check"] == "DEC_MUT"))

# DEC_DIFF attribution
print("--- DEC_DIFF rows (any) ---")
for (s, i, sel, m), r in sorted(r5.items()):
    if r["bucket"] == "DEC_DIFF":
        raw_sha, raw_len = pool[(s, i, sel)]
        print(" ", s, i, sel, r["check"], r["mut"], "m=%s" % str(m),
              "raw=%d" % raw_len, r.get("detail", ""))

# REVERSE_ASYM detail
print("--- REVERSE_ASYM rows ---")
for (s, i, sel, m), r in sorted(r5.items()):
    if r["bucket"] == "REVERSE_ASYM":
        raw_sha, raw_len = pool[(s, i, sel)]
        print(" ", s, i, sel, r["check"], r["mut"], "m=%s" % str(m),
              "raw=%d stream=%d mutlen=%s" % (
                  raw_len, r["stream_len"], r.get("mut_len", "-")))

# smallest repros per class
print("--- smallest per class ---")
best = {}
for (s, i, sel, m), r in r5.items():
    k = (r["bucket"], r["check"])
    ml = r.get("mut_len", r.get("stream_len", 9**9))
    if k not in best or ml < best[k][0]:
        best[k] = (ml, s, i, sel, m, r["mut"])
for k in sorted(best):
    print(" ", k, best[k])
