#!/usr/bin/env python3
"""R6 E2b/E2c shape deep-dive (live CLI, own vectors only)."""
import json, os, struct, subprocess, zipfile, collections
FB = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fullbattery/"
R = FB + "round9/run/"
ORA = FB + "oracle_probe"
PORT = FB + "round9/bin-port-r9-1709-128248"
CACHE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/oraclecache/"
lv_of = {"0xe00": "e00", "0xe01": "e01", "0xe05": "e05", "0xe09": "e09"}

def enc(cli, sel, data):
    p = subprocess.run([cli, "enc", format(sel, "x")], input=data,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return p.stdout if p.returncode == 0 else None

rows = [json.loads(l) for l in open(R + "findings.jsonl")]
enc_rows = [r for r in rows if r["bucket"] == "ENC_DIFF"]
zips = {lv: zipfile.ZipFile(CACHE + lv + ".zip") for lv in ("e00", "e01", "e05", "e09")}
fd = collections.Counter()
bofo = collections.Counter()
shown_b, shown_c = 0, 0
for r in enc_rows:
    if r["p_len"] == r["size"] + 6:
        continue
    lv = lv_of[r["selector"]]; sel = int(r["selector"], 16)
    data = open(R + "vectors/%s-%s.bin" % (r["input"], lv), "rb").read()
    ob, pb = enc(ORA, sel, data), enc(PORT, sel, data)
    ot, pt = ob[:1].hex(), pb[:1].hex()
    i = next((i for i, (a, b) in enumerate(zip(ob, pb)) if a != b), min(len(ob), len(pb)))
    if ot == "01" and pt == "01":
        c = "E2b"
        obo, ofo = struct.unpack("<HH", ob[5:9])
        pbo, pfo = struct.unpack("<HH", pb[5:9])
        bofo[("o", obo, ofo)] += 1
        bofo[("p", pbo, pfo)] += 1
    elif ot == "00" and pt == "01":
        c = "E2c"
    else:
        c = "OTHER-%s%s" % (ot, pt)
    fd[(c, lv, i)] += 1
    if c == "E2b" and shown_b < 3:
        print("E2b %s %s n=%d o=%d p=%d firstdiff@%d" % (r["input"], lv, len(data), len(ob), len(pb), i))
        print("  o:", ob.hex())
        print("  p:", pb.hex())
        shown_b += 1
    if c == "E2c" and shown_c < 3:
        print("E2c %s %s n=%d o=%d[%s] p=%d[%s] firstdiff@%d" % (r["input"], lv, len(data), len(ob), ot, len(pb), pt, i))
        print("  o:", ob.hex())
        print("  p:", pb.hex())
        shown_c += 1
print("firstdiff (class,sel,pos):")
for k in sorted(fd): print("  ", k, fd[k])
print("E2b bo/fo census:")
for k in sorted(bofo): print("  ", k, bofo[k])
