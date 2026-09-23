#!/usr/bin/env python3
"""R5 deep triage (own findings + vectors + oraclecache only; no corpus reads)."""
import json, os, subprocess, zipfile, collections, glob, struct
FB = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fullbattery/"
R = FB + "round5/run/"
ORA = FB + "oracle_probe"
_CAND = sorted(glob.glob(FB + "round5/bin-port-r5-*"))
assert len(_CAND) == 1, _CAND
PORT = _CAND[0]
CACHE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/oraclecache/"

def run(cli, op, sel, data, dec_size=0):
    env = dict(os.environ, DECODE_SIZE=str(dec_size + 1024)) if op == "dec" else None
    p = subprocess.run([cli, op, format(sel, "x")], input=data,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)
    if p.returncode == 0: return ("ok", p.stdout)
    if p.returncode == 10: return ("refused", b"")
    return ("crash%d" % p.returncode, b"")

rows = [json.loads(l) for l in open(R + "findings.jsonl")]
enc = [r for r in rows if r["bucket"] == "ENC_DIFF"]
failset = set((r["input"], r["selector"]) for r in enc)
print("enc_rows:", len(enc), "uniq:", len(failset))

zips = {lv: zipfile.ZipFile(CACHE + lv + ".zip") for lv in ("e00", "e01", "e05", "e09")}
lv_of = {"0xe00": "e00", "0xe01": "e01", "0xe05": "e05", "0xe09": "e09"}
tag = collections.Counter()
for (iid, sel) in sorted(failset):
    lv = lv_of[sel]
    blob = zips[lv].read("%s.%s.bin" % (iid, lv))
    tag[blob[:1].hex()] += 1
print("oracle first-tag on FAIL cells:", dict(tag))

kind = collections.Counter()
for r in enc:
    parts = r["input"].split("-")
    k = parts[2] if len(parts) > 2 else "?"
    kind[(r["selector"], k)] += 1
for k in sorted(kind): print("  kind", k, kind[k])

plo = [r for r in enc if r["p_len"] < r["o_len"]]
print("p<o count:", len(plo))
shown = 0
lens = collections.Counter()
for r in sorted(plo, key=lambda r: (r["size"], r["input"]))[:60]:
    lv = lv_of[r["selector"]]; sel = int(r["selector"], 16)
    data = open(R + "vectors/%s-%s.bin" % (r["input"], lv), "rb").read()
    assert len(data) == r["size"], r["input"]
    ost, ob = run(ORA, "enc", sel, data)
    pst, pb = run(PORT, "enc", sel, data)
    assert ost == "ok" and pst == "ok"
    ot, pt = ob[:1].hex(), pb[:1].hex()
    lens[(ot, pt)] += 1
    if shown < 15:
        fd = next((i for i, (a, b) in enumerate(zip(ob, pb)) if a != b), min(len(ob), len(pb)))
        print("  p<o %s %s n=%d o=%d[%s] p=%d[%s] firstdiff@%d" %
              (r["input"], lv, len(data), len(ob), ot, len(pb), pt, fd))
        shown += 1
print("p<o (oracle-tag,port-tag):", dict(lens))
peq = [r for r in enc if r["p_len"] == r["o_len"]]
print("p==o count:", len(peq))
for r in sorted(peq, key=lambda r: (r["size"], r["input"]))[:15]:
    lv = lv_of[r["selector"]]; sel = int(r["selector"], 16)
    data = open(R + "vectors/%s-%s.bin" % (r["input"], lv), "rb").read()
    ost, ob = run(ORA, "enc", sel, data)
    pst, pb = run(PORT, "enc", sel, data)
    ot, pt = ob[:1].hex(), pb[:1].hex()
    fd = next((i for i, (a, b) in enumerate(zip(ob, pb)) if a != b), min(len(ob), len(pb)))
    print("  p==o %s %s n=%d o=%d[%s] p=%d[%s] firstdiff@%d" %
          (r["input"], lv, len(data), len(ob), ot, len(pb), pt, fd))

raw = [r for r in enc if r["p_len"] == r["size"] + 6]
print("RAW-shaped fails:", len(raw))
ptags = collections.Counter()
for r in raw[:40]:
    lv = lv_of[r["selector"]]; sel = int(r["selector"], 16)
    data = open(R + "vectors/%s-%s.bin" % (r["input"], lv), "rb").read()
    pst, pb = run(PORT, "enc", sel, data)
    ptags[(pst, pb[:1].hex() if pb else ".")] += 1
print("port tag on RAW-shape sample(40):", dict(ptags))
ok = 0
for r in raw[:40]:
    lv = lv_of[r["selector"]]; sel = int(r["selector"], 16)
    data = open(R + "vectors/%s-%s.bin" % (r["input"], lv), "rb").read()
    pst, pb = run(PORT, "enc", sel, data)
    if pb == b"\x00" + struct.pack("<I", len(data)) + data + b"\xff": ok += 1
print("port RAW-shape == stored-form bytes:", ok, "/40")
