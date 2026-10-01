#!/usr/bin/env python3
"""cmp_full: FULL-set byte-compare of two port_cli binaries (P30 local pre-gate).

usage: python3 cmp_full.py <cliA> <cliB> <workers> ; PASS = 0 DIV / 12784.
"""
import concurrent.futures as cf
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(WT, "port", "tests", "battery"))
import battery  # noqa: E402

SELS = [0xE00, 0xE01, 0xE05, 0xE09]


def run(cli, sel, data):
    p = subprocess.run([cli, "enc", hex(sel)], input=data,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return p.returncode, p.stdout


def one(cell):
    iid, data, sel, clia, clib = cell
    ra, ba = run(clia, sel, data)
    rb, bb = run(clib, sel, data)
    v = "I" if (ra == 0 and rb == 0 and ba == bb) else "D"
    return (iid, hex(sel), v)


def main():
    clia, clib, workers = sys.argv[1], sys.argv[2], int(sys.argv[3])
    cells = []
    for seed in range(17):
        for iid, data in battery.corpus_for_seed(seed, "full"):
            for sel in SELS:
                cells.append((iid, data, sel, clia, clib))
    print("cells=%d" % len(cells), flush=True)
    nd = 0
    divs = []
    with cf.ThreadPoolExecutor(max_workers=workers) as ex:
        for r in ex.map(one, cells):
            if r[2] == "D":
                nd += 1
                divs.append(r)
    print("DONE n=%d DIV=%d" % (len(cells), nd))
    for r in divs[:20]:
        print("DIV", r)


if __name__ == "__main__":
    main()
