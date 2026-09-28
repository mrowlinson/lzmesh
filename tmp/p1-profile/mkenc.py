#!/usr/bin/env python3
"""mkenc.py — build p1-profile .enc streams deterministically via port_cli.

Each stream: port_cli enc <level> over the corpus input, then roundtrip +
byte-identity verified (decode via port_cli, DECODE_SIZE=raw+1024).

Usage:
  python3 mkenc.py [encdir]          # default: enc/ next to this script
  python3 mkenc.py --check [encdir]  # fail nonzero on any drift
Needs ../../port/port_cli built (ship flags; see HOTSPOTS.md sec7).
"""
import hashlib
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PORT = os.path.abspath(os.path.join(HERE, "..", "..", "port"))
CLI = os.path.join(PORT, "port_cli")
CORPUS = os.path.join(HERE, "corpus")

# (enc-name, corpus-input, level-hex)
STREAMS = [
    ("s21-256k.e09", "s21-n262144-alphabet-0xe09.bin", "e09"),
    ("s21-256k.e05", "s21-n262144-alphabet-0xe05.bin", "e05"),
    ("s22-100k.e01", "s22-n100000-alphabet-0xe01.bin", "e01"),
    ("s24-64k.e00", "s24-n65536-alphabet-0xe09.bin", "e00"),
    ("g4-1m.e09", "g4-textlike-1m.bin", "e09"),
    ("g1-256k.e09", "g1-sparse-256k.bin", "e09"),
    ("g3-256k.e09", "g3-random-256k.bin", "e09"),
]


def run_cli(args, data, extra_env=None):
    env = dict(os.environ)
    if extra_env:
        env.update(extra_env)
    p = subprocess.run([CLI] + args, input=data,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)
    return p


def want_bytes():
    rows = []
    for name, src, level in STREAMS:
        with open(os.path.join(CORPUS, src), "rb") as f:
            raw = f.read()
        p = run_cli(["enc", level], raw)
        assert p.returncode == 0, (name, p.stderr[:200])
        enc = p.stdout
        assert len(enc) > 0, name
        # roundtrip: decode must return raw bytes exactly
        q = run_cli(["dec", level], enc,
                    {"DECODE_SIZE": str(len(raw) + 1024)})
        assert q.returncode == 0 and q.stdout == raw, (name, "roundtrip")
        # determinism: 2nd encode identical
        p2 = run_cli(["enc", level], raw)
        assert p2.stdout == enc, (name, "nondeterministic")
        rows.append((name, enc))
    return rows


def build(encdir):
    os.makedirs(encdir, exist_ok=True)
    rows = []
    for name, enc in want_bytes():
        with open(os.path.join(encdir, name), "wb") as f:
            f.write(enc)
        digest = hashlib.sha256(enc).hexdigest()
        rows.append((name, len(enc), digest))
        print("%s %d %s" % (name, len(enc), digest))
    return rows


def main(argv):
    args = [a for a in argv[1:] if a != "--check"]
    check = "--check" in argv
    encdir = args[0] if args else os.path.join(HERE, "enc")
    if not os.path.isfile(CLI):
        print("missing %s: build with `make -C %s port_cli`" % (CLI, PORT))
        sys.exit(2)
    if check:
        ok = True
        for name, enc in want_bytes():
            path = os.path.join(encdir, name)
            try:
                with open(path, "rb") as f:
                    actual = f.read()
            except OSError:
                actual = None
            match = actual == enc
            ok = ok and match
            print("%s %s" % (name, "OK" if match else "MISMATCH"))
        sys.exit(0 if ok else 1)
    build(encdir)


if __name__ == "__main__":
    main(sys.argv)
