#!/usr/bin/env python3
"""Local base-vs-new differential over alphabet/sparse battery inputs.
Pre-gate only (Air FULL/new is authoritative). Usage: diff-sweep.py <jobs>.
"""
import subprocess
import sys
from multiprocessing import Pool

sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/wt-p15-pack/port/tests/battery")
import battery  # noqa: E402

BASE = "/tmp/p15bis/cli-base"
NEW = "/tmp/p15bis/cli-new"
SELS = ("e00", "e01", "e05", "e09")


def one(args):
    seed, tier, iid, data, sel = args
    try:
        b = subprocess.run([BASE, "enc", sel], input=data, capture_output=True, timeout=120)
        n = subprocess.run([NEW, "enc", sel], input=data, capture_output=True, timeout=120)
    except subprocess.TimeoutExpired:
        return f"TIMEOUT {iid} {sel}"
    if b.returncode != n.returncode or b.stdout != n.stdout:
        return f"DIFF {iid} {sel} rc={b.returncode}/{n.returncode} len={len(b.stdout)}/{len(n.stdout)}"
    return None


def main():
    jobs = []
    for seed in list(range(0, 77)) + [1000, 2000]:
        tier = "full"
        for iid, data in battery.corpus_for_seed(seed, tier):
            if "-alphabet" in iid or "-sparse" in iid or "sparsepos" in iid or "singlepox" in iid:
                for sel in SELS:
                    jobs.append((seed, tier, iid, data, sel))
    print(f"cells={len(jobs)}", flush=True)
    P = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    bad = 0
    with Pool(P) as pool:
        for i, r in enumerate(pool.imap_unordered(one, jobs, chunksize=8)):
            if r:
                print(r, flush=True)
                bad += 1
            if (i + 1) % 4000 == 0:
                print(f"...{i + 1}/{len(jobs)} bad={bad}", flush=True)
    print(f"SWEEP-DONE bad={bad} cells={len(jobs)}")


if __name__ == "__main__":
    main()
