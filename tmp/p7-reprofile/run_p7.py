#!/usr/bin/env python3
"""P7 reprofile driver: same 12-config matrix + method as tmp/p1-profile/run_profiles.py.

Differences vs P1: iters rescaled for post-P2..P6 throughput (see HOTSPOTS-P7.md
sec1), corpus/enc reused verbatim from ../p1-profile (pins verified identical),
binaries/samples live in tmp/p7-reprofile/ (binaries NOT committed).

Env: PROF_BIN (default tmp/p7-reprofile/prof_harness), SAMPLE_OUT (default
tmp/p7-reprofile/samples). Usage: python3 run_p7.py [tags...]
"""
import subprocess
import sys
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.join(HERE, "..", "p1-profile")
H = os.environ.get("PROF_BIN", os.path.join(HERE, "prof_harness"))
SAMP = os.environ.get("SAMPLE_OUT", os.path.join(HERE, "samples"))
os.makedirs(SAMP, exist_ok=True)

# (tag, argv, sample_seconds) — iters target ~25s/config (calibrated 2026-09-28)
MATRIX = [
    ("enc-e09-s21-alphabet", ["enc", "0xe09", "corpus/s21-n262144-alphabet-0xe09.bin", "750"], 14),
    ("enc-e09-g4-textlike", ["enc", "0xe09", "corpus/g4-textlike-1m.bin", "160"], 14),
    ("enc-e09-g1-sparse", ["enc", "0xe09", "corpus/g1-sparse-256k.bin", "1200"], 14),
    ("enc-e05-s21-alphabet", ["enc", "0xe05", "corpus/s21-n262144-alphabet-0xe05.bin", "2700"], 14),
    ("enc-e01-s22-alphabet", ["enc", "0xe01", "corpus/s22-n100000-alphabet-0xe01.bin", "2100"], 14),
    ("enc-e00-s24-alphabet", ["enc", "0xe00", "corpus/s24-n65536-alphabet-0xe09.bin", "19000"], 14),
    ("dec-e09-s21-alphabet", ["dec", "enc/s21-256k.e09", "40000"], 14),
    ("dec-e09-g4-textlike", ["dec", "enc/g4-1m.e09", "7000"], 14),
    ("dec-e09-g1-sparse", ["dec", "enc/g1-256k.e09", "120000"], 14),
    ("dec-e01-s22-alphabet", ["dec", "enc/s22-100k.e01", "100000"], 14),
    ("dec-e00-s24-alphabet", ["dec", "enc/s24-64k.e00", "160000"], 14),
    ("dec-e05-s21-alphabet", ["dec", "enc/s21-256k.e05", "43000"], 14),
]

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
        p.wait(timeout=600)
    print(open(log).read().strip(), flush=True)
print("ALL DONE")
