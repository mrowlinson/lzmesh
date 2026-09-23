#!/usr/bin/env python3
"""R6 full p<=o + tag00 census: live tags + both decode legs (own data only)."""
import json, os, subprocess, zipfile, collections
FB = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fullbattery/"
R = FB + "round7/run/"
ORA = FB + "oracle_probe"
PORT = FB + "round7/bin-port-r7-1308-109720"
CACHE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/oraclecache/"
lv_of = {"0xe00": "e00", "0xe01": "e01", "0xe05": "e05", "0xe09": "e09"}

def run(cli, op, sel, data, dec_size=0):
    env = dict(os.environ, DECODE_SIZE=str(dec_size + 1024)) if op == "dec" else None
    p = subprocess.run([cli, op, format(sel, "x")], input=data,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)
    if p.returncode == 0: return ("ok", p.stdout)
    if p.returncode == 10: return ("refused", b"")
    return ("crash%d" % p.returncode, b"")

rows = [json.loads(l) for l in open(R + "findings.jsonl")]
enc = [r for r in rows if r["bucket"] == "ENC_DIFF"]
zips = {lv: zipfile.ZipFile(CACHE + lv + ".zip") for lv in ("e00", "e01", "e05", "e09")}
print("enc:", len(enc), flush=True)

cls = collections.Counter()
per = collections.Counter()
e2c_ex, e2b_ex = [], []
legs_ok = legs_bad = 0
bad = []
n = 0
for r in enc:
    lv = lv_of[r["selector"]]; sel = int(r["selector"], 16)
    data = open(R + "vectors/%s-%s.bin" % (r["input"], lv), "rb").read()
    ob = zips[lv].read("%s.%s.bin" % (r["input"], lv))
    ot = ob[:1].hex()
    if r["p_len"] == r["size"] + 6:
        pt = "00"
    else:
        pst, pb = run(PORT, "enc", sel, data)
        assert pst == "ok" and len(pb) == r["p_len"], (r["input"], lv, pst)
        pt = pb[:1].hex()
    if pt == "00" and ot == "01": c = "E1"
    elif pt == "01" and ot == "01": c = "E2b"
    elif pt == "01" and ot == "00": c = "E2c"
    elif pt == "00" and ot == "00": c = "OTHER00"
    else: c = "OTHER?"
    cls[c] += 1
    per[(c, lv)] += 1
    if c == "E2c" and len(e2c_ex) < 8: e2c_ex.append((r["input"], lv, r["size"], len(ob), r["p_len"]))
    if c == "E2b" and len(e2b_ex) < 5: e2b_ex.append((r["input"], lv, r["size"], len(ob), r["p_len"]))
    # both decode legs on p<=o cells (E2b/E2c + p==o shapes)
    if r["p_len"] <= len(ob):
        n += 1
        pst, pb = run(PORT, "enc", sel, data)
        so1, bo1 = run(ORA, "dec", sel, pb, len(data))
        sp1, bp1 = run(PORT, "dec", sel, pb, len(data))
        so2, bo2 = run(ORA, "dec", sel, ob, len(data))
        sp2, bp2 = run(PORT, "dec", sel, ob, len(data))
        if so1 == sp1 == so2 == sp2 == "ok" and bo1 == bp1 == bo2 == bp2 == data:
            legs_ok += 1
        else:
            legs_bad += 1
            if len(bad) < 10: bad.append((r["input"], lv, so1, sp1, so2, sp2))
    if (len(cls) and (cls["E1"] + cls["E2b"] + cls["E2c"]) % 5000 == 0):
        pass
print("classes:", dict(cls), flush=True)
print("per (class,sel):", dict(sorted(per.items())), flush=True)
print("E2c examples:", e2c_ex, flush=True)
print("E2b examples:", e2b_ex, flush=True)
print("p<=o legs: checked=%d exact=%d bad=%d" % (n, legs_ok, legs_bad), flush=True)
print("bad legs:", bad, flush=True)
# E1 size range + smallest per sel
e1 = [r for r in enc if r["p_len"] == r["size"] + 6]
print("E1 range:", min(r["size"] for r in e1), max(r["size"] for r in e1), flush=True)
e2b = [r for r in enc if not (r["p_len"] == r["size"] + 6) and zips[lv_of[r["selector"]]].read("%s.%s.bin" % (r["input"], lv_of[r["selector"]]))[:1] == b"\x01"]
print("E2b range:", (min(r["size"] for r in e2b), max(r["size"] for r in e2b)) if e2b else None, "count:", len(e2b), flush=True)
e2c = [r for r in enc if not (r["p_len"] == r["size"] + 6) and zips[lv_of[r["selector"]]].read("%s.%s.bin" % (r["input"], lv_of[r["selector"]]))[:1] == b"\x00"]
print("E2c range:", (min(r["size"] for r in e2c), max(r["size"] for r in e2c)) if e2c else None, "count:", len(e2c), flush=True)
