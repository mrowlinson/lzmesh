#!/usr/bin/env python3
"""R14-FULL sweep: re-emit staged vec-r14/*.{in,gold} vs pack9-state enc.
Reads staged bytes ONLY (no Q15 contact here; GOLDEN-7 verifies staging)."""
import subprocess, sys, hashlib, re, os

ROOT = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
V = f"{ROOT}/tmp/testlane/vec-r14"
O = f"{ROOT}/tmp/testlane/out-r14"
ONE = f"{O}/run_r14b_one"
VECS = ["d06", "f1", "f2", "f3", "f4", "e5", "h1", "r43",
        "d8", "d9", "t5a", "t5b", "h6"]

log = open(f"{O}/sweep9.log", "w")
man = open(f"{V}/MANIFEST-R14.txt", "w")
rc_all = 0
for name in VECS:
    ib = open(f"{V}/{name}.in", "rb").read()
    gb = open(f"{V}/{name}.gold", "rb").read()
    r = subprocess.run([ONE, name, ib.hex(), gb.hex()],
                       capture_output=True, text=True)
    log.write(r.stdout)
    log.write(r.stderr)
    if r.returncode != 0:
        rc_all = r.returncode
    m = re.search(r"emit_full\[(\d+)\]: ([0-9a-f]+)", r.stdout)
    if m:
        open(f"{V}/{name}.emit", "wb").write(bytes.fromhex(m.group(2)))
    for ext, b in (("in", ib), ("gold", gb)):
        man.write(f"{hashlib.sha256(b).hexdigest()}  {name}.{ext}\n")
    try:
        eb = open(f"{V}/{name}.emit", "rb").read()
        man.write(f"{hashlib.sha256(eb).hexdigest()}  {name}.emit\n")
    except FileNotFoundError:
        man.write(f"MISSING  {name}.emit\n")
log.close()
man.close()
print(f"sweep done rc={rc_all} vecs={len(VECS)}")
sys.exit(rc_all)
