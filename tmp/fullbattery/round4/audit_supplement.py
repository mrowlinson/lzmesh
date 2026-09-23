#!/usr/bin/env python3
"""R4 supplemental cache audit: live oracle re-enc of EVERY failing vector
(all 77 seeds x 4 sels) vs cached bytes. Supplements slice-1 112/112 audit."""
import json, os, subprocess, zipfile, hashlib
FB = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fullbattery/"
R = FB + "round4/run/"
ORA = FB + "oracle_probe"
CACHE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/oraclecache/"
zips = {lv: zipfile.ZipFile(CACHE + lv + ".zip") for lv in ("e00", "e01", "e05", "e09")}
rows = [json.loads(l) for l in open(R + "findings.jsonl")]
enc = [r for r in rows if r["bucket"] == "ENC_DIFF"]
lv_of = {"0xe00": "e00", "0xe01": "e01", "0xe05": "e05", "0xe09": "e09"}
ok = fail = 0
fails = []
for i, r in enumerate(enc):
    lv = lv_of[r["selector"]]; sel = r["selector"]
    data = open(R + "vectors/%s-%s.bin" % (r["input"], lv), "rb").read()
    p = subprocess.run([ORA, "enc", format(int(sel, 16), "x")], input=data,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    cached = zips[lv].read("%s.%s.bin" % (r["input"], lv))
    if p.returncode == 0 and p.stdout == cached:
        ok += 1
    else:
        fail += 1
        if len(fails) < 10: fails.append([r["input"], lv, p.returncode])
    if (i + 1) % 5000 == 0: print("audit progress", i + 1, flush=True)
print("SUPPLEMENTAL AUDIT: match=%d fail=%d total=%d" % (ok, fail, len(enc)))
print("fails:", fails)
json.dump({"match": ok, "fail": fail, "total": len(enc), "fail_list": fails},
          open(R + "cache_audit_supplement.json", "w"), indent=1)
