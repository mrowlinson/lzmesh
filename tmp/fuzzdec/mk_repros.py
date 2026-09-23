#!/usr/bin/env python3
"""Extract smallest repros per class into repros/ + live-verify each."""
import base64, json, os, shutil, subprocess, sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzharness")
from common import run_case

O = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec"
ORACLE = ["/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzharness/oracle_probe"]
PORT = [os.path.join(O, "bin/port_cli.frozen")]
R = os.path.join(O, "repros")
os.makedirs(R, exist_ok=True)

# pools for valid-stream extraction
pools = {}
for s in ["shard%02d" % i for i in range(8)]:
    for line in open(os.path.join(O, s + ".pool.jsonl")):
        pr = json.loads(line)
        pools[(s, pr["input"], pr["selector"])] = (
            base64.b64decode(pr["stream_b64"]), pr["raw_len"])

picks = []  # (key, finding-row+shard)
for s in ["shard%02d" % i for i in range(8)]:
    for line in open(os.path.join(O, s, "findings.jsonl")):
        r = json.loads(line)
        r["shard"] = s
        picks.append(r)

def smallest(pred):
    c = [r for r in picks if pred(r)]
    c.sort(key=lambda r: r.get("mut_len", r.get("stream_len", 9**9)))
    return c[0]

targets = {
    "R1-valid": smallest(lambda r: r.get("check") == "DEC_VALID"),
    "R2-mutant": smallest(lambda r: r.get("check") == "DEC_MUT"),
    "R3-splice_ins": smallest(lambda r: r.get("mut", "").startswith("splice_ins")),
}
mani = []
for name, r in targets.items():
    s, sel = r["shard"], r["selector"]
    if r.get("check") == "DEC_VALID":
        data, raw_len = pools[(s, r["input"], sel)]
        prov = "pool %s %s %s (oracle-enc of structured input; regen: seed=%s)" % (
            s, r["input"], sel, r["input"].split("-")[0])
    else:
        v = "%s-%s-m%d.bin" % (r["input"], sel, r["mut_idx"])
        data = open(os.path.join(O, s, "vectors", v), "rb").read()
        raw_len = r["raw_len"]
        prov = "mutant %s mut=%s idx=%d of pool %s %s %s" % (
            v, r["mut"], r["mut_idx"], s, r["input"], sel)
    fn = "%s-%s-%s-%s.bin" % (name, r["input"], sel, r["mut"])
    with open(os.path.join(R, fn), "wb") as f:
        f.write(data)
    meta = dict(r, file=fn, raw_len=raw_len, provenance=prov)
    json.dump(meta, open(os.path.join(R, fn + ".meta"), "w"), indent=2)
    # live verify vs frozen + oracle
    o = run_case(ORACLE, "dec", int(sel, 16), data, raw_len)
    p = run_case(PORT, "dec", int(sel, 16), data, raw_len)
    print("%s %s raw=%d len=%d oracle=%s(%dB) port=%s verify=%s" % (
        name, fn, raw_len, len(data), o["status"], len(o["out"]), p["status"],
        "OK" if (o["status"] == "ok" and p["status"] == "refused") else "MISMATCH"))
    print("   stream sha16:", __import__("hashlib").sha256(data).hexdigest()[:16],
          "head:", data[:24].hex())
    mani.append(meta)
json.dump(mani, open(os.path.join(R, "manifest.json"), "w"), indent=2)
print("repros in", R)
