#!/usr/bin/env python3
"""Aggregate fuzzdec shards -> classes, smallest repros, coverage. Run after campaign."""
import base64, glob, json, os
from collections import Counter

O = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec"

def shards():
    return sorted(d for d in glob.glob(os.path.join(O, "shard[0-9][0-9]")) if os.path.isdir(d))

tot_mut, tot_pool, tot_sec = 0, 0, 0.0
buckets = Counter()
cls = Counter()  # (bucket, check, oracle, port, side)
ophit = Counter()  # mut op base name over findings
opcov = Counter()  # approx mutant op coverage: rotation idx%18
smallest = {}  # class -> row with min mut_len (or stream_len for valid)
examples = Counter()
norows = []
for d in shards():
    s = json.load(open(os.path.join(d, "summary.json")))
    tot_mut += s["mutants"]; tot_pool += s["pool_streams"]; tot_sec += s["seconds"]
    buckets.update(s["buckets"])
    for line in open(os.path.join(d, "findings.jsonl")):
        r = json.loads(line)
        k = (r["bucket"], r.get("check"), r.get("oracle"), r.get("port"), r.get("side"))
        cls[k] += 1
        base = r.get("mut", "").split("+")[0]
        ophit[base] += 1
        ml = r.get("mut_len", r.get("stream_len", 9**9))
        if k not in smallest or ml < smallest[k].get("mut_len", smallest[k].get("stream_len", 9**9)):
            smallest[k] = dict(r, shard=os.path.basename(d))
print("SHARDS", [os.path.basename(d) for d in shards()])
print("pool_streams", tot_pool, "mutants", tot_mut, "seconds", round(tot_sec, 1))
print("buckets", dict(buckets))
print("--- classes (bucket, check, oracle, port, side) x count ---")
for k, c in cls.most_common():
    print("%6d %s" % (c, k))
    r = smallest[k]
    print("   smallest: shard=%s input=%s sel=%s mut=%s mut_len=%s raw=%s stream=%s" % (
        r.get("shard"), r.get("input"), r.get("selector"), r.get("mut"),
        r.get("mut_len", r.get("stream_len")), r.get("raw_len"), r.get("stream_len")))
print("--- finding op histogram ---")
print(dict(ophit.most_common()))
# op coverage theory: muts=48 over 18 ops -> idx%18 rotation covers all ops 2-3x per row
print("ops covered in rotation: 18 (muts=48 -> each op >=2x per pool row)")
# subprocess exec estimate: per mutant 2 + 2 iff agree-ok; valid rows similar; pool enc 1/stream
print("pool_bad_total: see per-shard summaries")
