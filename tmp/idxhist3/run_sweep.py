#!/usr/bin/env python3
"""run_sweep.py own — per-file hist over sweep manifest (proves period->index mapping)."""
import os, subprocess, sys
D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/idxhist3"
man = [l.strip() for l in open(os.path.join(D, "manifest_sweep.txt")) if l.strip()]
for f in man:
    base = os.path.basename(f)
    mf = os.path.join(D, f"sweep_one_{base}.man")
    open(mf, "w").write(f + "\n")
    out = os.path.join(D, f"hist_sweep_{base}.txt")
    runlog = os.path.join(D, f"hist_sweep_{base}_run.log")
    cmd = ["lldb", "-b", "-o", f"command script import {D}/hist_mod.py",
           "-o", f"script hist_mod.run('{mf}', 'E05', '{out}')", "-o", "quit"]
    env = dict(os.environ, TMPDIR=os.path.join(D, "tmp"))
    r = subprocess.run(cmd, capture_output=True, text=True, cwd=D, env=env, timeout=240)
    open(runlog, "w").write(r.stdout + "\n---STDERR---\n" + r.stderr)
    # extract totals line
    tot = [l for l in r.stdout.splitlines() if l.startswith("totals")]
    print(base, tot[0] if tot else "NO-TOTALS", flush=True)
print("done")
