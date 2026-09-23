#!/usr/bin/env python3
"""Vendor-scout pin dump: single-CLI deterministic cell record.

Same cell set as tmp/twobuild/pin.py (P1/P2 + P3 smoke matrix). Each
output line is one cell; diff two dumps (canon vs trial) for the
byte-equality verdict. No verdict logic here -- record only.

Usage: dump_pins.py <cli> <battery_dir>
"""
import hashlib
import os
import subprocess
import sys

sys.path.insert(0, sys.argv[2])
import battery  # noqa: E402

CLI = sys.argv[1]
SELECTORS = (0xE05, 0xE09, 0xE00, 0xE01)
SEEDS = (0, 1, 2)
TIMEOUT = 30


def sha(b):
    return hashlib.sha256(b).hexdigest()[:16]


def run(op, selector, data, dec_size=None):
    cmd = [CLI, op, format(selector, "x")]
    env = None
    if op == "dec":
        env = dict(os.environ, DECODE_SIZE=str((dec_size or 0) + 1024))
    try:
        p = subprocess.run(cmd, input=data, stdout=subprocess.PIPE,
                           stderr=subprocess.PIPE, timeout=TIMEOUT, env=env)
    except subprocess.TimeoutExpired:
        return ("timeout", b"")
    if p.returncode == 0:
        return ("ok", p.stdout)
    if p.returncode == battery.EXIT_REFUSED:
        return ("refused", b"")
    return ("crash", p.stderr[:64])


def main():
    import random
    cells = [("pin-e05-10B", 0xE05, bytes(range(10))),
             ("pin-e05-run22", 0xE05,
              battery.gen_input(random.Random(0), 22, "run"))]
    for seed in SEEDS:
        for input_id, data in battery.corpus_for_seed(seed, "smoke"):
            for sel in SELECTORS:
                cells.append((f"s{seed:02d}-{input_id}-sel{sel:x}", sel, data))
    print(f"# cells={len(cells)} cli={CLI}")
    for cid, sel, data in cells:
        es, eb = run("enc", sel, data)
        if es != "ok":
            print(f"{cid} sel={sel:x} in={len(data)}/{sha(data)} "
                  f"enc={es}/{len(eb)} dec=-/- self=-")
            continue
        ds, db = run("dec", sel, eb, dec_size=len(data))
        ifa = "self_ok" if (ds == "ok" and db == data) else (
            "self_skip" if ds != "ok" else "SELF_FAIL")
        print(f"{cid} sel={sel:x} in={len(data)}/{sha(data)} "
              f"enc={es}/{len(eb)}/{sha(eb)} "
              f"dec={ds}/{len(db)}/{sha(db) if ds == 'ok' else '-'} "
              f"{ifa}")


if __name__ == "__main__":
    main()
