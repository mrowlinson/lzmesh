#!/usr/bin/env python3
"""sample_kill.py — bounded sample(1) capture: start harness, sample 14s,
kill harness, keep .sample. Used when box load makes full-iter waits
unbounded. .sample is final after sample(1) exits; .log timing omitted
by design (load-robust % needs no absolute timing).
Usage: PROF_BIN=<abs harness> SAMPLE_OUT=<dir> python3 sample_kill.py <tag>...
Tags/matrix identical to run_p8.py.
"""
import subprocess
import sys
import os
import signal
import time

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.join(HERE, "..", "p1-profile")
H = os.environ["PROF_BIN"]
SAMP = os.environ["SAMPLE_OUT"]
os.makedirs(SAMP, exist_ok=True)

MATRIX = {
    "dec-e09-s21-alphabet": (["dec", "enc/s21-256k.e09", "40000"], 14),
    "dec-e05-s21-alphabet": (["dec", "enc/s21-256k.e05", "43000"], 14),
    "dec-e01-s22-alphabet": (["dec", "enc/s22-100k.e01", "100000"], 14),
    "dec-e09-g4-textlike": (["dec", "enc/g4-1m.e09", "7000"], 14),
}

for tag in sys.argv[1:]:
    argv, dur = MATRIX[tag]
    sfile = os.path.join(SAMP, tag + ".sample")
    print(f"=== {tag} ===", flush=True)
    p = subprocess.Popen([H] + argv, cwd=P1, stdout=subprocess.DEVNULL,
                         stderr=subprocess.STDOUT)
    try:
        r = subprocess.run(["sample", str(p.pid), str(dur), "-file", sfile],
                           capture_output=True, text=True, timeout=dur + 60)
        print(f"sample rc={r.returncode}", flush=True)
    finally:
        p.send_signal(signal.SIGKILL)
        try:
            p.wait(timeout=30)
        except subprocess.TimeoutExpired:
            print("WARN: harness survived SIGKILL", flush=True)
    # prove the .sample is final: trailer present
    tail = open(sfile, "rb").read()[-200:]
    print(f"trailer_ok={b'dylib' in tail} size={os.path.getsize(sfile)}",
          flush=True)
print("ALL DONE")
