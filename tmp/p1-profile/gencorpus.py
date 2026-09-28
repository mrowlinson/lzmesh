#!/usr/bin/env python3
"""Deterministic synthetic corpus for p1-profile (seed-pinned, no external deps).

Usage:
  python3 gencorpus.py [outdir]          # default: corpus/ next to this script
  python3 gencorpus.py --check [outdir]  # fail nonzero on any drift
"""
import hashlib
import os
import random
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))


def gen_all():
    """Returns [(name, bytes)]. Byte-stable: same seeds/order as filed run."""
    rows = []
    # G1: sparse 256KB — zeros + 1% random nonzero (seed 11)
    r = random.Random(11)
    n = 262144
    buf = bytearray(n)
    for i in range(n):
        if r.random() < 0.01:
            buf[i] = r.randrange(1, 256)
    rows.append(("g1-sparse-256k.bin", bytes(buf)))
    # G2: all zeros 256KB (degenerate match-rich floor)
    rows.append(("g2-zeros-256k.bin", bytes(n)))
    # G3: incompressible 256KB (seed 7)
    r = random.Random(7)
    rows.append(("g3-random-256k.bin",
                 bytes(r.randrange(256) for _ in range(n))))
    # G4: text-like 1MB — repeated word/line structure (match-rich)
    r = random.Random(3)
    words = ("the quick brown fox jumps over the lazy dog mesh lz77 huffman "
             "literal match offset length block header entropy coder state ").split()
    lines = []
    while sum(len(l) for l in lines) < 1048576:
        lines.append(" ".join(r.choice(words) for _ in range(r.randrange(6, 18))) + "\n")
    rows.append(("g4-textlike-1m.bin", ("".join(lines)).encode()[:1048576]))
    # G5: sparse 1MB — zeros + 0.5% random nonzero (seed 13)
    r = random.Random(13)
    n5 = 1048576
    buf = bytearray(n5)
    for i in range(n5):
        if r.random() < 0.005:
            buf[i] = r.randrange(1, 256)
    rows.append(("g5-sparse-1m.bin", bytes(buf)))
    return rows


def build(outdir):
    os.makedirs(outdir, exist_ok=True)
    rows = []
    for name, data in gen_all():
        with open(os.path.join(outdir, name), "wb") as f:
            f.write(data)
        digest = hashlib.sha256(data).hexdigest()
        rows.append((name, len(data), digest))
        print("%s %d %s" % (name, len(data), digest))
    return rows


def main(argv):
    args = [a for a in argv[1:] if a != "--check"]
    check = "--check" in argv
    outdir = args[0] if args else os.path.join(HERE, "corpus")
    if check:
        ok = True
        for name, data in gen_all():
            path = os.path.join(outdir, name)
            try:
                with open(path, "rb") as f:
                    actual = f.read()
            except OSError:
                actual = None
            match = actual == data
            ok = ok and match
            print("%s %s" % (name, "OK" if match else "MISMATCH"))
        sys.exit(0 if ok else 1)
    build(outdir)


if __name__ == "__main__":
    main(sys.argv)
