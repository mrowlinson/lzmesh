#!/usr/bin/env python3
"""P15-parse F1 census: run bed port_cli over battery corpus, log P15BED rows.

Usage: census.py <bed_port_cli> <battery.py> <out.tsv> <seed0> <seedcount> [-j N]
No oracle. One row per (seed,input,selector). Parses P15BED stderr lines.
"""
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

BED, BATTERY, OUT, S0, CNT = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
JOBS = int(sys.argv[7]) if len(sys.argv) > 7 and sys.argv[6] == "-j" else 8
sys.path.insert(0, os.path.dirname(os.path.abspath(BATTERY)))
import battery as B

SELS = [0xE01, 0xE05, 0xE09]
FIELDS = ("parse pos best lazy j4try j4hit cutit takes slot h1t h1w h2t h2w h3t h3w ext "
          "w9t w9w w9win s2 links s2ext d3 k2dr k2en k2pm k2span k2wok k2win k2win2 k2g6 "
          "catch catchl1 cspan cwin cwin2 h1 h1span h1win h1g6 h1s2 split est "
          "f1h3n1 f1rep predf predn predok predviol prednc takeid cutnz strict").split()
ALIASES = {"s2ext": "ext", "d3": "d3"}  # parsed per-line below instead


def run_one(args):
    seed, iid, data, sel = args
    env = dict(os.environ, LZMESH_P15BED="1")
    try:
        p = subprocess.run([BED, "enc", format(sel, "x")], input=data,
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                           timeout=120, env=env)
    except subprocess.TimeoutExpired:
        return (seed, iid, sel, "timeout", 0, {})
    vals = {}
    for line in p.stderr.decode("latin1").splitlines():
        if not line.startswith("P15BED "):
            continue
        for tok in line.split()[1:]:
            if "=" in tok:
                k, v = tok.split("=", 1)
                # s2 line reuses ext/d3 keys; slot line comes first so keep first ext
                if k == "ext" and "ext" in vals:
                    vals["s2ext"] = v
                elif k == "d3":
                    vals["d3"] = v
                else:
                    vals[k] = v
    return (seed, iid, sel, p.returncode, len(p.stdout), vals)


jobs = []
for seed in range(S0, S0 + CNT):
    for iid, data in B.corpus_for_seed(seed, "full"):
        for sel in SELS:
            jobs.append((seed, iid, data, sel))

with open(OUT, "w") as f:
    f.write("seed\tinput\tsel\trc\toutlen\t" + "\t".join(FIELDS) + "\n")
    with ThreadPoolExecutor(max_workers=JOBS) as ex:
        for i, (seed, iid, sel, rc, ln, vals) in enumerate(ex.map(run_one, jobs)):
            row = [str(seed), iid, format(sel, "x"), str(rc), str(ln)]
            row += [vals.get(k, "") for k in FIELDS]
            f.write("\t".join(row) + "\n")
            if (i + 1) % 2000 == 0:
                print(f"census: {i + 1}/{len(jobs)}", flush=True)
print(f"CENSUS-DONE rows={len(jobs)} out={OUT}")
