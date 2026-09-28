#!/usr/bin/env python3
"""Run profile matrix: launch harness via subprocess, sample(1) it, wait. Foreground-only."""
import subprocess
import sys
import os

HERE = os.path.dirname(os.path.abspath(__file__))
H = os.environ.get("PROF_BIN", os.path.join(HERE, "prof_harness"))
SAMP = os.environ.get("SAMPLE_OUT", os.path.join(HERE, "samples"))
os.makedirs(SAMP, exist_ok=True)

# (tag, argv, sample_seconds)
MATRIX = [
    ("enc-e09-s21-alphabet", ["enc", "0xe09", "corpus/s21-n262144-alphabet-0xe09.bin", "40"], 14),
    ("enc-e09-g4-textlike", ["enc", "0xe09", "corpus/g4-textlike-1m.bin", "7"], 14),
    ("enc-e09-g1-sparse", ["enc", "0xe09", "corpus/g1-sparse-256k.bin", "60"], 14),
    ("enc-e05-s21-alphabet", ["enc", "0xe05", "corpus/s21-n262144-alphabet-0xe05.bin", "950"], 14),
    ("enc-e01-s22-alphabet", ["enc", "0xe01", "corpus/s22-n100000-alphabet-0xe01.bin", "230"], 14),
    ("enc-e00-s24-alphabet", ["enc", "0xe00", "corpus/s24-n65536-alphabet-0xe09.bin", "5000"], 14),
    ("dec-e09-s21-alphabet", ["dec", "enc/s21-256k.e09", "6500"], 14),
    ("dec-e09-g4-textlike", ["dec", "enc/g4-1m.e09", "3200"], 14),
    ("dec-e09-g1-sparse", ["dec", "enc/g1-256k.e09", "60000"], 14),
    ("dec-e01-s22-alphabet", ["dec", "enc/s22-100k.e01", "17000"], 14),
    ("dec-e00-s24-alphabet", ["dec", "enc/s24-64k.e00", "26000"], 14),
    ("dec-e05-s21-alphabet", ["dec", "enc/s21-256k.e05", "6500"], 14),
]
if os.environ.get("PROF_EXTRA") == "1":
    # reconciliation only (not part of the 12-config matrix): bench-corpus
    # text-256k at e01, same harness — isolates the corpus effect.
    MATRIX.append(
        ("xrecon-enc-e01-text256k",
         ["enc", "0xe01", "../../port/bench/corpus/text-256k.bin", "250"], 14),
    )

only = set(sys.argv[1:])
for tag, argv, dur in MATRIX:
    if only and tag not in only:
        continue
    log = os.path.join(SAMP, tag + ".log")
    sfile = os.path.join(SAMP, tag + ".sample")
    print(f"=== {tag} ===", flush=True)
    with open(log, "w") as lf:
        p = subprocess.Popen([H] + argv, cwd=HERE, stdout=lf, stderr=subprocess.STDOUT)
    try:
        r = subprocess.run(["sample", str(p.pid), str(dur), "-file", sfile],
                           capture_output=True, text=True, timeout=dur + 60)
        if r.returncode != 0:
            print(f"sample rc={r.returncode}: {r.stderr[-500:]}")
    finally:
        p.wait(timeout=300)
    print(open(log).read().strip(), flush=True)
print("ALL DONE")
