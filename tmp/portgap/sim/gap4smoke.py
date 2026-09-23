#!/usr/bin/env python3
# gap4smoke: sharded battery smoke vs a sim-oracle wrapper (unmodified battery.py).
# usage: gap4smoke.py <26|27|tvos> [selectors] [outdir]
# 8 shards x seeds; merges summary.json + findings.jsonl like one run.
import json, os, subprocess, sys, time
ROOT = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
BAT = f"{ROOT}/tmp/portrepo/tests/battery/battery.py"
PORT = f"{ROOT}/tmp/portrepo/port_cli"
WRAP = {"26": f"{ROOT}/tmp/portgap/sim/sim_oracle_26.sh",
        "27": f"{ROOT}/tmp/portgap/sim/sim_oracle_27.sh",
        "tvos": f"{ROOT}/tmp/portgap/sim/sim_oracle_tvos.sh"}
build = sys.argv[1]
sels = sys.argv[2] if len(sys.argv) > 2 else "e05"
out = sys.argv[3] if len(sys.argv) > 3 else f"{ROOT}/tmp/portgap/sim/smoke{build}"
shards = [(0, 10), (10, 10), (20, 10), (30, 10), (40, 10), (50, 10), (60, 10), (70, 7)]
t0 = time.time()
procs = []
for i, (off, n) in enumerate(shards):
    od = f"{out}/shard{i}"
    log = open(f"{out}-shard{i}.log", "w") if False else None
    cmd = ["python3", BAT, "--oracle", WRAP[build], "--port", PORT,
           "--out", od, "--tier", "smoke", "--selectors", sels,
           "--seeds", str(n), "--seed-offset", str(off)]
    os.makedirs(od, exist_ok=True)
    lf = open(f"{out}.shard{i}.log", "w")
    procs.append((i, od, subprocess.Popen(cmd, stdout=lf, stderr=subprocess.STDOUT)))
rcs = {}
for i, od, p in procs:
    rcs[i] = p.wait()
# merge
cells = fails = 0
buckets = {}
secs = 0.0
nfind = 0
with open(f"{out}-findings.jsonl", "w") as out_f:
    for i, od, _ in procs:
        s = json.load(open(f"{od}/summary.json"))
        cells += s["cells"]
        fails += s["fail_cells"]
        secs = max(secs, s["seconds"])
        for b, n in s["buckets"].items():
            buckets[b] = buckets.get(b, 0) + n
        with open(f"{od}/findings.jsonl") as fh:
            for line in fh:
                out_f.write(line)
                nfind += 1
merged = {"cells": cells, "fail_cells": fails, "buckets": buckets,
          "seconds_wall": round(time.time() - t0, 1),
          "seconds_maxshard": secs, "tier": "smoke",
          "seeds": [0, 76, 77], "selectors": sels.split(","),
          "oracle_build": build, "verdict": "PASS" if fails == 0 else "FAIL"}
json.dump(merged, open(f"{out}-summary.json", "w"), indent=2)
print(json.dumps(merged, indent=2))
