#!/usr/bin/env python3
"""Single-config sample run (P7 method, one cell)."""
import subprocess, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
P1 = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/wt-p8-t2/tmp/p1-profile"
H = sys.argv[1]
tag, dur = sys.argv[2], int(sys.argv[3])
argv = sys.argv[4:]
SAMP = os.path.join(HERE, tag + ".sample")
log = os.path.join(HERE, tag + ".log")
print(f"=== {tag} ===", flush=True)
with open(log, "w") as lf:
    p = subprocess.Popen([H] + argv, cwd=P1, stdout=lf, stderr=subprocess.STDOUT)
try:
    r = subprocess.run(["sample", str(p.pid), str(dur), "-file", SAMP],
                       capture_output=True, text=True, timeout=dur + 120)
    if r.returncode != 0:
        print(f"sample rc={r.returncode}: {r.stderr[-500:]}")
finally:
    p.wait(timeout=900)
print(open(log).read().strip(), flush=True)
print("DONE", flush=True)
