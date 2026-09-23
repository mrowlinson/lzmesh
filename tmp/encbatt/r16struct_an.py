#!/usr/bin/env python3
"""R16 struct analysis: BLK-1/BLK-2/PARSE-footer/over-emit."""
import json
from collections import Counter

WORK = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/r16work"
rows = [json.loads(l) for l in open(WORK + "/struct.jsonl")]

def is_multi(r, s):
    return len(r[s]) > 1

def is_comp1(r, s):
    return len(r[s]) == 1 and r[s][0]["tag"] == "COMP"

def is_raw1(r, s):
    return len(r[s]) == 1 and r[s][0]["tag"] == "RAW"

# BLK-2: e00 multi x multi geometry
e00mm = [r for r in rows if r["selector"] == "0xe00" and is_multi(r, "o")
         and is_multi(r, "p")]
print("BLK-2 e00 multi-multi N=%d" % len(e00mm))
same = sum(1 for r in e00mm
           if [b["ds"] for b in r["o"]] == [b["ds"] for b in r["p"]]
           and [b["tag"] for b in r["o"]] == [b["tag"] for b in r["p"]])
print("  same ds-seq+tags: %d/%d" % (same, len(e00mm)))
for r in e00mm[:8]:
    print("  n=%d o=%s p=%s" % (r["size"],
          [(b["tag"], b["ds"]) for b in r["o"]],
          [(b["tag"], b["ds"]) for b in r["p"]]))
# same-geometry subset: footer compare on block0
print("  same-geom block0 footer o-vs-p (first 5):")
shown = 0
for r in e00mm:
    if [b["ds"] for b in r["o"]] != [b["ds"] for b in r["p"]]:
        continue
    o0, p0 = r["o"][0], r["p"][0]
    if o0["tag"] == "COMP" and p0["tag"] == "COMP":
        print("  n=%d o=%s p=%s" % (r["size"],
              {k: o0[k] for k in ("bo", "fo", "modes", "tok", "len", "lit", "dist")},
              {k: p0[k] for k in ("bo", "fo", "modes", "tok", "len", "lit", "dist")}))
        shown += 1
        if shown >= 5:
            break

# BLK-1: oracle multi schedule census (L1/5/9)
om = [r for r in rows if is_multi(r, "o") and r["selector"] != "0xe00"]
print("BLK-1 oracle-multi at L1/5/9 N=%d" % len(om))
print("  by sel:", Counter(r["selector"] for r in om))
sh = Counter()
for r in rows:
    if is_multi(r, "o"):
        sh[(r["input"].split("-")[2], r["selector"])] += 1
print("  by shaper+sel:", dict(sh))
ds0 = Counter(r["o"][0]["ds"] for r in om)
print("  ds0 top:", ds0.most_common(8))
# full ds sequences for small sample
for r in om[:6]:
    print("  %s n=%d %s oseq=%s" % (r["selector"], r["size"], r["input"],
          [(b["tag"], b["ds"]) for b in r["o"]]))
# small-n oracle multis (n<=16393)?
small = [r for r in om if r["size"] <= 16393]
print("  oracle-multi with n<=16393: N=%d" % len(small))
for r in small[:10]:
    print("  %s n=%d %s oseq=%s" % (r["selector"], r["size"], r["input"],
          [(b["tag"], b["ds"]) for b in r["o"]]))

# PARSE: both-COMP1 footer compare
both = [r for r in rows if is_comp1(r, "o") and is_comp1(r, "p")]
print("PARSE both-COMP1 N=%d" % len(both))
keys = ("tok", "len", "lit", "dist", "modes")
sameparse = sum(1 for r in both
                if all(r["o"][0][k] == r["p"][0][k] for k in keys))
print("  identical footer(modes,tok,len,lit,dist): %d" % sameparse)
tokdiff = sum(1 for r in both if r["o"][0]["tok"] != r["p"][0]["tok"])
litdiff = sum(1 for r in both if r["o"][0]["lit"] != r["p"][0]["lit"])
distdiff = sum(1 for r in both if r["o"][0]["dist"] != r["p"][0]["dist"])
lendiff = sum(1 for r in both if r["o"][0]["len"] != r["p"][0]["len"])
modediff = sum(1 for r in both if r["o"][0]["modes"] != r["p"][0]["modes"])
print("  tok-diff=%d len-diff=%d lit-diff=%d dist-diff=%d modes-diff=%d"
      % (tokdiff, lendiff, litdiff, distdiff, modediff))
# oracle dist>0 while port dist==0 (missed-match / cert-bug hunt)
miss = [r for r in both if r["o"][0]["dist"] > 0 and r["p"][0]["dist"] == 0]
print("  oracle-dist>0 & port-dist==0: N=%d" % len(miss))
for r in miss[:8]:
    print("  %s n=%d %s o=%s p=%s" % (r["selector"], r["size"], r["input"],
          {k: r["o"][0][k] for k in ("tok", "len", "lit", "dist", "bo", "fo")},
          {k: r["p"][0][k] for k in ("tok", "len", "lit", "dist", "bo", "fo")}))
# port dist>0 while oracle dist==0
over = [r for r in both if r["p"][0]["dist"] > 0 and r["o"][0]["dist"] == 0]
print("  port-dist>0 & oracle-dist==0: N=%d" % len(over))
# bo/fo same but bytes differ (pure HUF-byte residue)?
samegeom = sum(1 for r in both if r["o"][0]["bo"] == r["p"][0]["bo"]
               and r["o"][0]["fo"] == r["p"][0]["fo"])
print("  same bo+fo: %d/%d" % (samegeom, len(both)))

# OVER-EMIT: oracle RAW1, port COMP1
oe = [r for r in rows if is_raw1(r, "o") and is_comp1(r, "p")]
print("OVER-EMIT oracleRAW1-portCOMP1 N=%d" % len(oe))
print("  by sel:", Counter(r["selector"] for r in oe))
print("  sizes:", sorted(Counter(r["size"] for r in oe).items())[:15])
for r in oe[:5]:
    p0 = r["p"][0]
    print("  %s n=%d %s p(fo=%d,blklen=%d,tok=%d,lit=%d,dist=%d)" % (
        r["selector"], r["size"], r["input"], p0["fo"], p0["fo"] + 10,
        p0["tok"], p0["lit"], p0["dist"]))
