#!/usr/bin/env python3
"""R6 final census: per-sel totals, p<o shapes, smallest repros, 4-way tag table."""
import json, collections, zipfile
FB = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fullbattery/"
R = FB + "round7/run/"
CACHE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/oraclecache/"
rows = [json.loads(l) for l in open(R + "findings.jsonl")]
enc = [r for r in rows if r["bucket"] == "ENC_DIFF"]
print("per-sel:", dict(collections.Counter(r["selector"] for r in enc)))
if enc:
    print("sizes: min", min(r["size"] for r in enc), "max", max(r["size"] for r in enc))
    plo = [r for r in enc if r["p_len"] < r["o_len"]]
    print("p<o shapes full:", collections.Counter(
        (r["selector"], r["o_len"], r["p_len"]) for r in plo).most_common(10))
    if plo:
        print("p<o size range:", min(r["size"] for r in plo), max(r["size"] for r in plo))
    for sel in ("0xe00", "0xe01", "0xe05", "0xe09"):
        sub = [r for r in enc if r["selector"] == sel]
        if not sub:
            print("smallest", sel, "NONE"); continue
        m = min(r["size"] for r in sub)
        ex = next(r for r in sub if r["size"] == m)
        print("smallest", sel, "n=%d" % m, ex["input"], "o=%d p=%d" % (ex["o_len"], ex["p_len"]))
oc = json.load(open(CACHE + "manifest.json"))
print("ocache version:", oc["version"], "cells:", len(oc["cells"]))
failset = set((r["input"], {"0xe00": "e00", "0xe01": "e01", "0xe05": "e05", "0xe09": "e09"}[r["selector"]]) for r in enc)
zips = {lv: zipfile.ZipFile(CACHE + lv + ".zip") for lv in ("e00", "e01", "e05", "e09")}
t = collections.Counter()
for (iid, lv, ish, osh, osz, ok, note) in oc["cells"]:
    blob = zips[lv].read("%s.%s.bin" % (iid, lv))
    t[((iid, lv) in failset, blob[:1].hex())] += 1
print("4-way (failing,tag):", dict(t))
lvfail = collections.Counter(lv for (iid, lv) in failset)
print("fail per level:", dict(lvfail))
