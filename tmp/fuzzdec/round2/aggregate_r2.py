#!/usr/bin/env python3
"""R2 triage: classes, R1->R2 valid-row closure, diff attribution, shapes."""
import json, glob, re
from collections import Counter

R1 = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec"
R2 = R1 + "/round2"

# pools: (shard,input,sel) -> raw_sha, raw_len
pool = {}
for s in ["%02d" % i for i in range(8)]:
    for line in open("%s/shard%s.pool.jsonl" % (R1, s)):
        r = json.loads(line)
        pool[(s, r["input"], r["selector"])] = (r["raw_sha"], r["raw_len"])

# R1 valid-asym set
r1_valid_asym = set()
r1_mut_asym = 0
for s in ["%02d" % i for i in range(8)]:
    for line in open("%s/shard%s/findings.jsonl" % (R1, s)):
        r = json.loads(line)
        if r["bucket"] == "DEC_ZERO_ASYM" and r.get("check") == "DEC_VALID":
            r1_valid_asym.add((s, r["input"], r["selector"]))
        elif r["bucket"] == "DEC_ZERO_ASYM":
            r1_mut_asym += 1
print("R1 valid-asym rows:", len(r1_valid_asym), "R1 mut-asym rows:", r1_mut_asym)

# R2 findings
r2 = {}  # (shard,input,sel,mut_idx or 'valid') -> row
cls = Counter()
for s in ["%02d" % i for i in range(8)]:
    for line in open("%s/shard%s/findings.jsonl" % (R2, s)):
        r = json.loads(line)
        r["_shard"] = s
        key = (s, r["input"], r["selector"], r.get("mut_idx", "valid"))
        r2[key] = r
        cls[(r["bucket"], r["check"])] += 1
print("--- R2 classes (bucket, check) ---")
for k, c in cls.most_common():
    print("%6d %s" % (c, k))

# R2 valid-row outcomes
r2_valid_find = {(s, i, sel): r for (s, i, sel, m), r in r2.items() if m == "valid"}
print("R2 valid rows with findings:", len(r2_valid_find),
      Counter(r["bucket"] for r in r2_valid_find.values()))
n_valid_agree = 2240 - len(r2_valid_find)
print("R2 valid rows agreed (both-ok-equal or both-refused):", n_valid_agree)

# closure of R1 valid-asym set
closed = Counter()
still = []
for key in r1_valid_asym:
    if key in r2_valid_find:
        b = r2_valid_find[key]["bucket"]
        closed["now-" + b] += 1
        still.append((key, b))
    else:
        closed["now-agree"] += 1
print("--- R1 valid-asym closure ---")
print(dict(closed))
# NOTE: "now-agree" could be both-ok or both-refused; both-refused on a
# valid oracle-enc stream would mean oracle now refuses its own bytes.
# Disambiguate: re-drive the agreed ones? Those weren't saved. Instead count
# via R2 agree stats is impossible per-row. Do targeted re-drive below.

# shapes: R2 DEC_ZERO_ASYM remainder
za = [r for r in r2.values() if r["bucket"] == "DEC_ZERO_ASYM"]
print("--- ZA remainder by check ---", Counter(r["check"] for r in za))
print("--- ZA valid by selector ---",
      Counter(r["selector"] for r in za if r["check"] == "DEC_VALID"))
print("--- ZA valid raw_len hist ---")
print(sorted(Counter(
    pool[(r["_shard"], r["input"], r["selector"])][1]
    for r in za if r["check"] == "DEC_VALID").items()))
print("--- ZA mut by op ---",
      Counter(r["mut"] for r in za if r["check"] == "DEC_MUT").most_common())
print("--- ZA mut by selector ---",
      Counter(r["selector"] for r in za if r["check"] == "DEC_MUT"))

# DEC_DIFF attribution on valid rows: which side matches raw_sha?
print("--- DEC_DIFF valid attribution ---")
att = Counter()
diff_valid_inputs = []
for (s, i, sel, m), r in r2.items():
    if r["bucket"] == "DEC_DIFF" and m == "valid":
        raw_sha, raw_len = pool[(s, i, sel)]
        mm = re.search(r"olen=(\d+) plen=(\d+) o_sha=(\S+) p_sha=(\S+)", r["detail"])
        osha, psha = mm.group(3), mm.group(4)
        side = ("oracle_ok" if osha == raw_sha else "oracle_OFF") + "/" + \
               ("port_ok" if psha == raw_sha else "port_OFF")
        att[side] += 1
        diff_valid_inputs.append((s, i, sel, raw_len, mm.group(1), mm.group(2), side))
        print(" ", s, i, sel, "raw=%d olen=%s plen=%s %s" % (
            raw_len, mm.group(1), mm.group(2), side))
print(dict(att))
print("--- DEC_DIFF mut by op ---",
      Counter(r["mut"] for r in r2.values()
              if r["bucket"] == "DEC_DIFF" and r["check"] == "DEC_MUT").most_common())
print("--- DEC_DIFF mut by selector ---",
      Counter(r["selector"] for r in r2.values()
              if r["bucket"] == "DEC_DIFF" and r["check"] == "DEC_MUT"))
print("--- DEC_DIFF mut raw_len hist (top) ---")
print(Counter(
    pool[(r["_shard"], r["input"], r["selector"])][1]
    for r in r2.values()
    if r["bucket"] == "DEC_DIFF" and r["check"] == "DEC_MUT").most_common(12))

# REVERSE_ASYM detail
print("--- REVERSE_ASYM rows ---")
for (s, i, sel, m), r in sorted(r2.items()):
    if r["bucket"] == "REVERSE_ASYM":
        raw_sha, raw_len = pool[(s, i, sel)]
        print(" ", s, i, sel, r["check"], r["mut"], "m=%s" % str(m),
              "raw=%d stream=%d mutlen=%s" % (
                  raw_len, r["stream_len"], r.get("mut_len", "-")))

# smallest repros per new class
print("--- smallest per class ---")
best = {}
for (s, i, sel, m), r in r2.items():
    k = (r["bucket"], r["check"])
    ml = r.get("mut_len", r.get("stream_len", 9**9))
    if k not in best or ml < best[k][0]:
        best[k] = (ml, s, i, sel, m, r["mut"])
for k in sorted(best):
    print(" ", k, best[k])
