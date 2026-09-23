#!/usr/bin/env python3
"""R6 interim triage pre-analysis (own findings only)."""
import json, collections
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fullbattery/round9/run/"
rows = [json.loads(l) for l in open(R + "findings.jsonl")]
print("rows:", len(rows))
print("buckets:", collections.Counter(r["bucket"] for r in rows))
print("checks:", collections.Counter(r["check"] for r in rows))
enc = [r for r in rows if r["bucket"] == "ENC_DIFF"]
print("enc per-sel:", collections.Counter(r["selector"] for r in enc))
if enc:
    print("enc sizes: min", min(r["size"] for r in enc), "max", max(r["size"] for r in enc))
    sz = collections.Counter()
    for r in enc:
        n = r["size"]
        b = "n<22" if n < 22 else ("n22-99" if n < 100 else ("n100-999" if n < 1000 else ("n1k-16k" if n < 16384 else "n16k+")))
        sz[(r["selector"], b)] += 1
    for k in sorted(sz): print("  ", k, sz[k])
    cmp = collections.Counter()
    for r in enc:
        cmp["p>o" if r["p_len"] > r["o_len"] else ("p<o" if r["p_len"] < r["o_len"] else "p==o")] += 1
    print("plen-vs-olen:", cmp)
    raw = sum(1 for r in enc if r["p_len"] == r["size"] + 6)
    print("port RAW-shaped (p==n+6):", raw, "/", len(enc))
    for sel in ("0xe00", "0xe01", "0xe05", "0xe09"):
        sub = [r for r in enc if r["selector"] == sel]
        if not sub:
            print("  smallest", sel, "NONE (selector clean!)")
            continue
        m = min(r["size"] for r in sub)
        ex = next(r for r in sub if r["size"] == m)
        print("  smallest", sel, "n=%d" % m, ex["input"], "o=%d p=%d" % (ex["o_len"], ex["p_len"]))
shown = 0
for r in rows:
    if r["bucket"] != "ENC_DIFF":
        print("NON-ENC:", json.dumps(r)[:300])
        shown += 1
        if shown >= 10: break
else:
    print("non-ENC rows: 0")
