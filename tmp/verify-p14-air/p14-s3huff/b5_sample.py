#!/usr/bin/env python3
"""B5 fallback census sample: battery inputs (seeds LO-HI, full tier)
through the P14 census bed cli, all 4 selectors. Aggregates P14
counters + rc histogram. Bed side only (ship-off neutrality already
proven 10/10 IDENT on bench cells).

Usage: python3 b5_sample.py <bed_port_cli> <battery.py dir> <lo> <hi>
"""
import os
import subprocess
import sys

CLI, BATTDIR, LO, HI = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
sys.path.insert(0, BATTDIR)
from battery import corpus_for_seed

SELS = ("e00", "e01", "e05", "e09")
acc = {"calls": 0, "ok": 0, "fguard": 0, "fdegen": 0, "fcap": 0, "fovf": 0,
       "fdepth": 0, "n2": 0, "nsum": 0, "maxn1": 0, "cmp": 0, "sh": 0,
       "ties": 0, "mrg": 0, "walk": 0, "maxnnode": 0, "tryq": 0, "g1": 0,
       "s3fail1": 0, "s3fail2": 0, "qq1": 0, "qq2": 0, "rank": 0, "rankn": 0}
site = [0] * 7
nh = [0] * 9
rch = {}
runs = 0


def parse(err):
    d = {}
    for ln in err.decode().splitlines():
        p = ln.split()
        if not p or p[0] != "P14":
            continue
        tag = p[1]
        if tag.startswith("s3site:"):
            for i in range(7):
                site[i] += int(p[2 + i])
        elif tag.startswith("nhist:"):
            for i in range(9):
                nh[i] += int(p[2 + i])
        elif tag.startswith("s3ok:"):
            pass
        else:
            for kv in p[1:]:
                if "=" in kv:
                    k, v = kv.split("=", 1)
                    d[k] = int(v)
    return d


env = dict(os.environ, LZMESH_CENSUS="1")
for seed in range(LO, HI + 1):
    n = 0
    for iid, data in corpus_for_seed(seed, "full"):
        for sel in SELS:
            pr = subprocess.run([CLI, "enc", sel], input=data,
                                capture_output=True, env=env)
            rch[pr.returncode] = rch.get(pr.returncode, 0) + 1
            runs += 1
            n += 1
            for k, v in parse(pr.stderr).items():
                if k in ("maxn1", "maxnnode"):
                    acc[k] = max(acc[k], v)
                elif k in acc:
                    acc[k] += v
    print(f"seed {seed}: {n} runs", flush=True)
print(f"runs={runs} rc={rch}")
print("agg=" + " ".join(f"{k}={acc[k]}" for k in
      ("calls", "ok", "fguard", "fdegen", "fcap", "fovf", "fdepth")))
print("site=" + " ".join(map(str, site)))
print("nhist=" + " ".join(map(str, nh)))
print("agg2=" + " ".join(f"{k}={acc[k]}" for k in
      ("n2", "nsum", "maxn1", "cmp", "sh", "ties", "mrg", "walk", "maxnnode")))
print("agg3=" + " ".join(f"{k}={acc[k]}" for k in
      ("tryq", "g1", "s3fail1", "s3fail2", "qq1", "qq2", "rank", "rankn")))
