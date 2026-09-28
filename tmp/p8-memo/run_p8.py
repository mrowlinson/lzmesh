#!/usr/bin/env python3
"""P8-memo T1 re-profile driver: decode-only, T1 sym-loop focused.

Reuses tmp/p1-profile/prof_harness.c + corpus/enc pins (verified 7/7 green at
26339400) and the tmp/p7-reprofile/run_p7.py sample(1) method verbatim.

Matrix = 4 decode configs: 3 alphabet (T1 86-95%) + 1 match-rich contrast
(T1 11-14%). Load-robust claim = T1 self% stable across runs at different
loads while MB/s swings; each run logs uptime+loadavg into the sample dir.

Env: PROF_BIN (default tmp/p8-memo/bin/prof_harness_g), SAMPLE_OUT (default
tmp/p8-memo/samples/<run>). Usage: python3 run_p8.py [tags...]
"""
import subprocess
import sys
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.join(HERE, "..", "p1-profile")
H = os.environ.get("PROF_BIN", os.path.join(HERE, "bin", "prof_harness_g"))
SAMP = os.environ.get("SAMPLE_OUT", os.path.join(HERE, "samples", "run1"))
os.makedirs(SAMP, exist_ok=True)

# (tag, argv, sample_seconds) — P7 iters verbatim (target ~25s quiet; loaded
# boxes run longer, percentages unaffected per P7 sec1 + this memo sec1)
MATRIX = [
    ("dec-e09-s21-alphabet", ["dec", "enc/s21-256k.e09", "40000"], 14),
    ("dec-e05-s21-alphabet", ["dec", "enc/s21-256k.e05", "43000"], 14),
    ("dec-e01-s22-alphabet", ["dec", "enc/s22-100k.e01", "100000"], 14),
    ("dec-e09-g4-textlike", ["dec", "enc/g4-1m.e09", "7000"], 14),
]

with open(os.path.join(SAMP, "loadavg.txt"), "w") as f:
    f.write(subprocess.run(["uptime"], capture_output=True, text=True).stdout)

only = set(sys.argv[1:])
for tag, argv, dur in MATRIX:
    if only and tag not in only:
        continue
    log = os.path.join(SAMP, tag + ".log")
    sfile = os.path.join(SAMP, tag + ".sample")
    print(f"=== {tag} ===", flush=True)
    with open(log, "w") as lf:
        p = subprocess.Popen([H] + argv, cwd=P1, stdout=lf, stderr=subprocess.STDOUT)
    try:
        r = subprocess.run(["sample", str(p.pid), str(dur), "-file", sfile],
                           capture_output=True, text=True, timeout=dur + 60)
        if r.returncode != 0:
            print(f"sample rc={r.returncode}: {r.stderr[-500:]}")
    finally:
        p.wait(timeout=1200)
    print(open(log).read().strip(), flush=True)
    with open(os.path.join(SAMP, "loadavg.txt"), "a") as f:
        f.write(tag + ": " + subprocess.run(
            ["uptime"], capture_output=True, text=True).stdout)
print("ALL DONE")
