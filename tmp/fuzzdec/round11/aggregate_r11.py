#!/usr/bin/env python3
"""R11 triage: classes, R10->R11 closure, diff attribution, shapes."""
import json, re
from collections import Counter

R1 = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec"
R10 = R1 + "/round10"
R11 = R1 + "/round11"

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

r10 = load(R10)
r11 = load(R11)
print("R10 findings:", len(r10), "R11 findings:", len(r11))

cls = Counter()
for r in r11.values():
    cls[(r["bucket"], r["check"])] += 1
print("--- R11 classes (bucket, check) ---")
for k, c in cls.most_common():
    print("%6d %s" % (c, k))

# R11 valid-row outcomes
r6_valid_find = {(s, i, sel): r for (s, i, sel, m), r in r11.items() if m == "valid"}
print("R11 valid rows with findings:", len(r6_valid_find),
      Counter(r["bucket"] for r in r6_valid_find.values()))

# row-identity per bucket class R10 vs R11
for bucket in ("DEC_ZERO_ASYM", "DEC_DIFF", "REVERSE_ASYM", "CRASH", "NONDET"):
    k10 = {k for k, r in r10.items() if r["bucket"] == bucket}
    k11 = {k for k, r in r11.items() if r["bucket"] == bucket}
    print("--- %s: R10=%d R11=%d added=%d removed=%d" % (
        bucket, len(k10), len(k11), len(k11 - k10), len(k10 - k11)))
    keyfn = lambda k: (k[0], k[1], k[2], str(k[3]))
    for k in sorted(k11 - k10, key=keyfn)[:20]:
        r = r11[k]
        print("  ADDED", k, r["check"], r["mut"], r.get("detail", "")[:70])
    for k in sorted(k10 - k11, key=keyfn)[:40]:
        r = r10[k]
        print("  REMOVED", k, r["check"], r["mut"], r.get("detail", "")[:70])

# mutant-bytes stability on carried rows (same seeds proof)
stable = moved = 0
for k in set(r10) & set(r11):
    if r10[k].get("mut_sha") and r11[k].get("mut_sha"):
        if r10[k]["mut_sha"] == r11[k]["mut_sha"]:
            stable += 1
        else:
            moved += 1
            print("  SEED-MOVE", k)
print("carried mut rows: stable=%d moved=%d" % (stable, moved))

# shapes: R11 ZA remainder
za = [r for r in r11.values() if r["bucket"] == "DEC_ZERO_ASYM"]
print("--- ZA remainder by check ---", Counter(r["check"] for r in za))
print("--- ZA valid by selector ---",
      Counter(r["selector"] for r in za if r["check"] == "DEC_VALID"))
print("--- ZA mut by op ---",
      Counter(r["mut"] for r in za if r["check"] == "DEC_MUT").most_common())
print("--- ZA mut by selector ---",
      Counter(r["selector"] for r in za if r["check"] == "DEC_MUT"))

# DEC_DIFF attribution
print("--- DEC_DIFF rows (any) ---")
for (s, i, sel, m), r in sorted(r11.items()):
    if r["bucket"] == "DEC_DIFF":
        raw_sha, raw_len = pool[(s, i, sel)]
        print(" ", s, i, sel, r["check"], r["mut"], "m=%s" % str(m),
              "raw=%d" % raw_len, r.get("detail", ""))

# REVERSE_ASYM detail
print("--- REVERSE_ASYM rows ---")
for (s, i, sel, m), r in sorted(r11.items()):
    if r["bucket"] == "REVERSE_ASYM":
        raw_sha, raw_len = pool[(s, i, sel)]
        print(" ", s, i, sel, r["check"], r["mut"], "m=%s" % str(m),
              "raw=%d stream=%d mutlen=%s" % (
                  raw_len, r["stream_len"], r.get("mut_len", "-")))

# smallest repros per class
print("--- smallest per class ---")
best = {}
for (s, i, sel, m), r in r11.items():
    k = (r["bucket"], r["check"])
    ml = r.get("mut_len", r.get("stream_len", 9**9))
    if k not in best or ml < best[k][0]:
        best[k] = (ml, s, i, sel, m, r["mut"])
for k in sorted(best):
    print(" ", k, best[k])
