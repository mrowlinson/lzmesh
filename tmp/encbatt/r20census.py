#!/usr/bin/env python3
"""R20 offline census from r16work/struct.jsonl (bit-identical failset R16-R19).
U35-shape classes at e01; OVER-EMIT p-shape patterns; rep-chain contrast set;
MISS n-range; o-later vector check. Out: r20work/census.log"""
import json
from collections import Counter

SJ = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/r16work/struct.jsonl"
WORK = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/r20work"

rows = [json.loads(l) for l in open(SJ)]
print("rows", len(rows))


def single(blks):
    return blks[0] if len(blks) == 1 else None


def is_u35shape(b, n):
    # u35 forced parse: COMP tok=1 dist=0 lit=n (tc1 dc0 litc==ds)
    return (b.get("tag") == "COMP" and b.get("tok") == 1
            and b.get("dist") == 0 and b.get("lit") == n)


def is_raw1(blks):
    return len(blks) == 1 and blks[0].get("tag") == "RAW"


log = []


def emit(s):
    log.append(s)
    print(s)


# --- U35 at e01 ---
e01 = [r for r in rows if r["selector"] == "0xe01"]
o35 = [r for r in e01 if single(r["o"]) and is_u35shape(single(r["o"]), r["size"])]
p35 = [r for r in e01 if single(r["p"]) and is_u35shape(single(r["p"]), r["size"])]
ko = set((r["input"], r["selector"]) for r in o35)
kp = set((r["input"], r["selector"]) for r in p35)
emit("e01=%d O35=%d P35=%d both=%d O35-only=%d P35-only=%d"
     % (len(e01), len(o35), len(p35), len(ko & kp), len(ko - kp), len(kp - ko)))
emit("O35-only n: %s" % sorted(r["size"] for r in o35 if (r["input"], r["selector"]) not in kp)[:20])
emit("O35-only inputs: %s" % sorted(r["input"] for r in o35 if (r["input"], r["selector"]) not in kp)[:20])
emit("P35-only inputs: %s" % sorted(r["input"] for r in p35 if (r["input"], r["selector"]) not in ko)[:20])
emit("both inputs: %s" % sorted(r["input"] for r in o35 if (r["input"], r["selector"]) in kp)[:20])
# o35 p-side shapes on miss cells
emit("O35-only p-tags: %s" % Counter(
    tuple(sorted((b.get("tag"), b.get("tok"), b.get("dist")) for b in r["p"]))
    for r in o35 if (r["input"], r["selector"]) not in kp).most_common(8))

# --- OVER-EMIT: o RAW1 x p COMP1 ---
over = [r for r in rows if is_raw1(r["o"]) and single(r["p"])
        and r["p"][0].get("tag") == "COMP"]
emit("OVER=%d" % len(over))
emit("OVER by sel: %s" % Counter(r["selector"] for r in over))
emit("OVER n range: %s..%s" % (min(r["size"] for r in over), max(r["size"] for r in over)))
emit("OVER p-shape(tok,len,lit,dist,modes): %s" % Counter(
    (b["tok"], b["len"], b["lit"], b["dist"], b["modes"])
    for r in over for b in [r["p"][0]]).most_common(10))
emit("OVER p bo/fo: %s" % Counter(
    (b["bo"], b["fo"]) for r in over for b in [r["p"][0]]).most_common(10))
emit("OVER inputs sample: %s" % sorted(r["input"] for r in over)[:15])

# --- contrast: both-COMP1, p dist==0 family, o COMP ---
bothc = [r for r in rows if single(r["o"]) and r["o"][0].get("tag") == "COMP"
         and single(r["p"]) and r["p"][0].get("tag") == "COMP"]
emit("bothCOMP1=%d" % len(bothc))
pdist0 = [r for r in bothc if r["p"][0].get("dist") == 0]
emit("bothCOMP1 p-dist0=%d n: %s..%s sels: %s" % (
    len(pdist0), min(r["size"] for r in pdist0), max(r["size"] for r in pdist0),
    Counter(r["selector"] for r in pdist0)))
emit("p-dist0 p-shape: %s" % Counter(
    (b["tok"], b["len"], b["lit"], b["dist"]) for r in pdist0
    for b in [r["p"][0]]).most_common(10))
emit("p-dist0 o-dist>0: %d" % sum(1 for r in pdist0 if r["o"][0].get("dist", 0) > 0))

# --- MISS n range (o dist>0 & p dist==0) ---
miss = [r for r in bothc if r["o"][0].get("dist", 0) > 0 and r["p"][0].get("dist") == 0]
emit("MISS=%d n: %s..%s" % (len(miss), min(r["size"] for r in miss), max(r["size"] for r in miss)))
big = [r["size"] for r in miss if r["size"] > 257]
emit("MISS n>257: %d %s" % (len(big), sorted(big)[:10]))

import os
os.makedirs(WORK, exist_ok=True)
open(WORK + "/census.log", "w").write("\n".join(log) + "\n")
