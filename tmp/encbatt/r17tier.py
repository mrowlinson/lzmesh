#!/usr/bin/env python3
"""R17 tier: TIER-1/TIER-2 margin census on failset COMP blocks (ARCH-TIER).
Single-block: D=ds, outpos=fo+10, n=size. Margins m1=D-fo, m2=n-outpos.
Multi: per-block m1 + total m2. Out: r17work/tier.log"""
import json
from collections import Counter

WORK16 = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/r16work"
WORK = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/r17work"

def main():
    import os
    os.makedirs(WORK, exist_ok=True)
    rows = [json.loads(l) for l in open(WORK16 + "/struct.jsonl")]
    log = open(WORK + "/tier.log", "w")
    # oracle COMP blocks: m1 distribution
    m1o, m1p = [], []
    near1o = near1p = 0
    for r in rows:
        for b in r["o"]:
            if b["tag"] == "COMP":
                m1o.append(b["ds"] - b["fo"])
        for b in r["p"]:
            if b["tag"] == "COMP":
                m1p.append(b["ds"] - b["fo"])
    log.write("oracle COMP blocks=%d m1=D-fo: min=%d p1=%d med=%d\n" % (
        len(m1o), min(m1o), sorted(m1o)[len(m1o) // 100],
        sorted(m1o)[len(m1o) // 2]))
    log.write("port COMP blocks=%d m1: min=%d p1=%d med=%d\n" % (
        len(m1p), min(m1p), sorted(m1p)[len(m1p) // 100],
        sorted(m1p)[len(m1p) // 2]))
    log.write("oracle m1<=2: %d; port m1<=2: %d\n" % (
        sum(1 for m in m1o if m <= 2), sum(1 for m in m1p if m <= 2)))
    # TIER-2: single-block frames only (outpos=fo+10 exact there)
    m2o, m2p = [], []
    for r in rows:
        if len(r["o"]) == 1 and r["o"][0]["tag"] == "COMP":
            m2o.append(r["size"] - (r["o"][0]["fo"] + 10))
        if len(r["p"]) == 1 and r["p"][0]["tag"] == "COMP":
            m2p.append(r["size"] - (r["p"][0]["fo"] + 10))
    log.write("oracle COMP1 m2=n-outpos N=%d min=%d med=%d\n" % (
        len(m2o), min(m2o), sorted(m2o)[len(m2o) // 2]))
    log.write("port COMP1 m2 N=%d min=%d med=%d\n" % (
        len(m2p), min(m2p), sorted(m2p)[len(m2p) // 2]))
    log.write("oracle m2<=2: %d; port m2<=2: %d\n" % (
        sum(1 for m in m2o if m <= 2), sum(1 for m in m2p if m <= 2)))
    # OVER-EMIT margins: oracle RAW where port COMP kept
    oe = [r for r in rows if len(r["o"]) == 1 and r["o"][0]["tag"] == "RAW"
          and len(r["p"]) == 1 and r["p"][0]["tag"] == "COMP"]
    log.write("OVER-EMIT N=%d port-m1: %s port-m2: %s\n" % (
        len(oe),
        sorted(Counter(r["p"][0]["ds"] - r["p"][0]["fo"] for r in oe).items()),
        sorted(Counter(r["size"] - (r["p"][0]["fo"] + 10) for r in oe).items())))
    # oracle COMP1 with m2 < 0 (TIER-2 violation under approx?) — flag only
    neg = [r for r in rows if len(r["o"]) == 1 and r["o"][0]["tag"] == "COMP"
           and r["size"] - (r["o"][0]["fo"] + 10) < 0]
    log.write("oracle COMP1 m2<0: %d (approx-outpos caveat)\n" % len(neg))
    log.close()
    print(open(WORK + "/tier.log").read())

if __name__ == "__main__":
    main()
