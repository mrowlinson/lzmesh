#!/usr/bin/env python3
"""R3: residual veto-reason histogram over R2 period ENC_DIFF cells."""
import glob, json, os, sys

sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt")
from hunts3 import (period_in, rep2, slots_detail, predict_layout, hb,
                    load, h1, h2, h3, C1, C2, C3, M64)  # noqa: E402
PR = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo"
sys.path.insert(0, os.path.join(PR, "tests/battery"))
from battery import corpus_for_seed  # noqa: E402

def matched_detail(s, p, level):
    """True if any live query has a matched-head (prefix>=3) i>=1 alias."""
    n = len(s)
    for nn in (n, n - p):
        h = hb(nn, level)
        if h == 0 or h > 21: continue
        qs = [(7, h1, 0)]
        if level != 1:
            if p + 5 <= n: qs.append((5, h2, 1))
        else:
            if p + 7 > n: continue
        for (Lq, fq, qidx) in qs:
            if p + Lq > n: continue
            S = fq(load(s, p, Lq), h)
            for i in range(p):
                for (Lh, fh, hidx) in ((7, h1, 0), (5, h2, 1)):
                    if level == 1 and hidx > 0: break
                    if i + Lh > n: continue
                    if i == 0: continue
                    if fh(load(s, i, Lh), h) != S: continue
                    a, b = s[i:i+Lh], s[p:p+Lq]
                    k = 0
                    for x, y in zip(a, b):
                        if x != y: break
                        k += 1
                    if k >= 3: return True
        if level != 1 and p + 3 <= n:
            S = h3(load(s, p, 3) & 0xFFFFFFFF)
            for i in range(1, p):
                if i + 3 > n: continue
                if h3(load(s, i, 3) & 0xFFFFFFFF) != S: continue
                a, b = s[i:i+3], s[p:p+3]
                k = 0
                for x, y in zip(a, b):
                    if x != y: break
                    k += 1
                if k >= 3: return True
    return False

def main():
    diffs = []
    for f in sorted(glob.glob(os.path.join(PR, "results/encbatt-r2/shard*",
                                           "findings.jsonl"))):
        for line in open(f):
            d = json.loads(line)
            if d.get("bucket") == "ENC_DIFF" and "-period" in d["input"]:
                diffs.append(d)
    cache = {}
    hist = {}
    for d in diffs:
        seed = int(d["input"].split("-")[0][1:])
        if d["selector"] == "0xe00":
            hist.setdefault(("0xe00", "L0", "L0-nonrun-RAW"), 0)
            hist[("0xe00", "L0", "L0-nonrun-RAW")] += 1
            continue
        level = {"0xe01": 1, "0xe05": 5, "0xe09": 9}[d["selector"]]
        if seed not in cache:
            cache[seed] = {i: b for i, b in corpus_for_seed(seed, "full")}
        s = cache[seed][d["input"]]
        n = len(s)
        p12 = period_in(s, 2, 8)
        p18 = period_in(s, 9, 56) if not p12 else 0
        p, cls = (p12, "u12") if p12 else ((p18, "u18") if p18 else (0, "none"))
        if not p:
            key = "nop ima"
        else:
            ml = n - p
            if ml < (6 if level == 1 else 3):
                key = "floor"
            elif ml <= 38 and (rep2(s, p) or rep2(s, p+1) or rep2(s, p+2)) and cls == "u12":
                key = "G4"
            else:
                cur, fixa, _ = slots_detail(s, p, level)
                pred = predict_layout(n, p, cls)
                keep = (pred["fo"] < n and pred["bo"] <= pred["fo"]
                        and n > pred["fo"] and pred["fo"] + 10 <= n)
                if not keep:
                    key = "tier"
                elif cur:
                    key = "slots-pass-but-diff?!"
                elif fixa:
                    key = "FIXA-fixes"
                elif matched_detail(s, p, level):
                    key = "matched-alias"
                else:
                    key = "no-hit-probe"
        hist.setdefault((d["selector"], cls, key), 0)
        hist[(d["selector"], cls, key)] += 1
    for k in sorted(hist):
        print("%s %s %-18s %d" % (k[0], k[1], k[2], hist[k]))

if __name__ == "__main__":
    main()
