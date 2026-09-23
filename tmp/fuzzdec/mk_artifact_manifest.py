#!/usr/bin/env python3
"""Repro the 62 shard00.mixed CRASH(spawn-fail) rows vs frozen DUT.
Builds crash_harness manifest from saved vectors + pool stream."""
import base64, json, os

O = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec"
MIX = os.path.join(O, "shard00.mixed")
R = os.path.join(O, "repro_artifact")
os.makedirs(os.path.join(R, "inputs"), exist_ok=True)

rows = [json.loads(l) for l in open(os.path.join(MIX, "findings.jsonl"))]
cr = [r for r in rows if r["bucket"] == "CRASH"]
print("crash rows:", len(cr))

# pool lookup for DEC_VALID row (no vector saved)
pool = {}
for line in open(os.path.join(O, "shard00.mixed.pool.jsonl")):
    pr = json.loads(line)
    pool[(pr["input"], pr["selector"])] = base64.b64decode(pr["stream_b64"])

man = open(os.path.join(R, "manifest.jsonl"), "w")
n = 0
for r in cr:
    sel = r["selector"]
    if r.get("check") == "DEC_VALID":
        data = pool[(r["input"], sel)]
        name = "%s-%s-valid.bin" % (r["input"], sel)
        with open(os.path.join(R, "inputs", name), "wb") as f:
            f.write(data)
    else:
        vname = "%s-%s-m%d.bin" % (r["input"], sel, r["mut_idx"])
        src = os.path.join(MIX, "vectors", vname)
        data = open(src, "rb").read()
        assert len(data) == r["mut_len"], (vname, len(data), r["mut_len"])
        name = vname
        with open(os.path.join(R, "inputs", name), "wb") as f:
            f.write(data)
    man.write(json.dumps({"op": "dec", "selector": sel,
                          "input": os.path.join(R, "inputs", name),
                          "decode_size": r["raw_len"], "name": name}) + "\n")
    n += 1
man.close()
print("manifest rows:", n)
