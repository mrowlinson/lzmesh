#!/usr/bin/env python3
"""mkvectors.py — extract p1-profile battery vectors from the seeded battery corpus.

Source of truth: port/tests/battery/battery.py corpus_for_seed (full tier).
Filenames keep the base-fresh `-0x<selector>` suffix = the level each vector
was filed under (provenance, not input bytes: the s21 pair is byte-identical).

Usage:
  python3 mkvectors.py [outdir]          # default: corpus/ next to this script
  python3 mkvectors.py --check [outdir]  # fail nonzero on any drift
"""
import hashlib
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(REPO, "port", "tests", "battery"))
import battery  # noqa: E402

# (seed, size, pattern, filename)
VECTORS = [
    (21, 262144, "alphabet", "s21-n262144-alphabet-0xe05.bin"),
    (21, 262144, "alphabet", "s21-n262144-alphabet-0xe09.bin"),
    (22, 100000, "alphabet", "s22-n100000-alphabet-0xe01.bin"),
    (22, 255, "alphabet", "s22-n255-alphabet-0xe01.bin"),
    (23, 4097, "alphabet", "s23-n4097-alphabet-0xe01.bin"),
    (24, 49, "alphabet", "s24-n49-alphabet-0xe09.bin"),
    (24, 65536, "alphabet", "s24-n65536-alphabet-0xe09.bin"),
]


def want_bytes():
    cells = {}
    for seed in sorted({v[0] for v in VECTORS}):
        for iid, data in battery.corpus_for_seed(seed, "full"):
            cells[(seed, iid)] = data
    rows = []
    for seed, size, pat, fname in VECTORS:
        iid = f"s{seed:02d}-n{size}-{pat}"
        data = cells.get((seed, iid))
        assert data is not None and len(data) == size, iid
        rows.append((fname, data))
    return rows


def build(outdir):
    os.makedirs(outdir, exist_ok=True)
    rows = []
    for fname, data in want_bytes():
        with open(os.path.join(outdir, fname), "wb") as f:
            f.write(data)
        digest = hashlib.sha256(data).hexdigest()
        rows.append((fname, len(data), digest))
        print("%s %d %s" % (fname, len(data), digest))
    return rows


def main(argv):
    args = [a for a in argv[1:] if a != "--check"]
    check = "--check" in argv
    outdir = args[0] if args else os.path.join(HERE, "corpus")
    if check:
        ok = True
        for fname, data in want_bytes():
            path = os.path.join(outdir, fname)
            try:
                with open(path, "rb") as f:
                    actual = f.read()
            except OSError:
                actual = None
            match = actual == data
            ok = ok and match
            print("%s %s" % (fname, "OK" if match else "MISMATCH"))
        sys.exit(0 if ok else 1)
    build(outdir)


if __name__ == "__main__":
    main(sys.argv)
