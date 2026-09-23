#!/usr/bin/env python3
"""ENC-BATT-R2 triage: merge shards, per-seed/per-level table, ENC_DIFF byte-diff."""
import json, os, sys, subprocess, glob, hashlib

PR = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo"
sys.path.insert(0, os.path.join(PR, "tests/battery"))
from battery import corpus_for_seed  # noqa: E402

R2 = os.path.join(PR, "results/encbatt-r2")

def run_cli(cli, op, sel, data, dec_size=None):
    env = None
    if op == "dec":
        env = dict(os.environ, DECODE_SIZE=str((dec_size or 0) + 1024))
    p = subprocess.run([os.path.join(PR, cli), op, format(sel, "x")],
                       input=data, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE, timeout=120, env=env)
    return p.returncode, p.stdout, p.stderr[:200]

def merge():
    total_cells, total_fail, buckets = 0, 0, {}
    findings = []
    for sj in sorted(glob.glob(os.path.join(R2, "shard*", "summary.json"))):
        s = json.load(open(sj))
        total_cells += s["cells"]
        total_fail += s["fail_cells"]
        for b, n in s["buckets"].items():
            buckets[b] = buckets.get(b, 0) + n
    for fj in sorted(glob.glob(os.path.join(R2, "shard*", "findings.jsonl"))):
        for line in open(fj):
            line = line.strip()
            if line:
                findings.append(json.loads(line))
    return total_cells, total_fail, buckets, findings

def first_diff(a, b):
    n = min(len(a), len(b))
    for i in range(n):
        if a[i] != b[i]:
            return i
    return n if len(a) != len(b) else -1

def main():
    cells, fails, buckets, findings = merge()
    print(f"CELLS={cells} FAIL_FINDINGS={fails} BUCKETS={json.dumps(buckets)}")
    # per-seed/per-selector fail matrix (ENC check only + all)
    enc = [f for f in findings if f.get("check") == "ENC"]
    print(f"ENC_FINDINGS={len(enc)}")
    by_sel = {}
    for f in enc:
        by_sel.setdefault(f["selector"], {}).setdefault(f["bucket"], 0)
        by_sel[f["selector"]][f["bucket"]] += 1
    for sel in sorted(by_sel):
        print(f"  sel={sel} {by_sel[sel]}")
    # per-seed counts
    by_seed = {}
    for f in enc:
        seed = f["input"].split("-")[0]
        by_seed.setdefault(seed, 0)
        by_seed[seed] += 1
    seeds_hit = sorted(by_seed)
    print(f"SEEDS_WITH_ENC_FAIL={len(seeds_hit)}: "
          + ",".join(seeds_hit[:40]) + ("..." if len(seeds_hit) > 40 else ""))
    # non-ENC findings
    other = {}
    for f in findings:
        if f.get("check") != "ENC":
            other[f.get("bucket")] = other.get(f.get("bucket"), 0) + 1
    print(f"NON_ENC={json.dumps(other)}")

if __name__ == "__main__":
    main()
