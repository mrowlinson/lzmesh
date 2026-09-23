#!/usr/bin/env python3
"""R7 DEC triage: live redrive of all DEC_ZERO_ASYM rows (own data only)."""
import json, os, subprocess, zipfile, hashlib, sys, collections
FB = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fullbattery/"
R = FB + "round7/run/"
ORA = FB + "oracle_probe"
PORT = FB + "round7/bin-port-r7-1308-109720"
CACHE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/oraclecache/"
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/batterycorpus")
sys.path.insert(0, CACHE)
import corpus_adapter as ca
import gen_corpus as gc

man = ca.load_manifest("/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/batterycorpus/manifest.json")
recs = {r["id"]: r for r in man["inputs"]}
zips = {lv: zipfile.ZipFile(CACHE + lv + ".zip") for lv in ["e00", "e01", "e05", "e09"]}

def run(cli, op, sel, data, dec_size=0):
    env = dict(os.environ, DECODE_SIZE=str(dec_size + 1024)) if op == "dec" else None
    p = subprocess.run([cli, op, sel], input=data, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE, timeout=120, env=env)
    st = "ok" if p.returncode == 0 else ("refused" if p.returncode == 10 else "crash%d" % p.returncode)
    return st, p.stdout

rows = [json.loads(l) for l in open(R + "findings.jsonl") if json.loads(l)["bucket"] == "DEC_ZERO_ASYM"]
print("DEC rows:", len(rows))
print("per-sel:", collections.Counter(r["selector"] for r in rows))
print("checks:", collections.Counter(r["check"] for r in rows))
print("sizes: min", min(r["size"] for r in rows), "max", max(r["size"] for r in rows))
print("size hist:", sorted(collections.Counter(r["size"] for r in rows).items()))
print("kind hist:", sorted(collections.Counter(r["input"].split("-")[2] for r in rows).items()))

confirm = 0
for r in rows:
    iid, sel, n = r["input"], r["selector"], r["size"]
    lv = sel[2:] + "" if False else {"0xe00": "e00", "0xe01": "e01", "0xe05": "e05", "0xe09": "e09"}[sel]
    raw = ca.regen(recs[iid])
    assert len(raw) == n and hashlib.sha256(raw).hexdigest() == recs[iid]["sha256"], iid
    oblob = zips[lv].read(f"{iid}.{lv}.bin")
    ost, ob = run(ORA, "dec", sel, oblob, n)
    pst, pb = run(PORT, "dec", sel, oblob, n)
    ok = (ost == "ok" and ob == raw and pst == "refused" and len(pb) == 0)
    confirm += ok
    print(f"{iid} {sel} n={n} olen={len(oblob)} tag={oblob[:1].hex()} oracle={ost}:{len(ob)}"
          f"{' EXACT' if ob == raw else ' ***'} port={pst}:{len(pb)} {'CONFIRM' if ok else '***DIFF***'}")
print(f"redrive: {confirm}/{len(rows)} oracle-ok-exact + port-refused-empty")
