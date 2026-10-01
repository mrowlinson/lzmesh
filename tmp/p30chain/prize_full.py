#!/usr/bin/env python3
"""prize_full: aggregate P30PRIZE counters over FULL e05+e09 set.

usage: python3 prize_full.py <workers> ; out: prize_full.tsv + summary.
"""
import concurrent.futures as cf
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(WT, "port", "tests", "battery"))
import battery  # noqa: E402

PROBE = os.path.join(HERE, "p30prize")
SELS = [0xE05, 0xE09]


def one(cell):
    iid, data, sel = cell
    p = subprocess.run([PROBE, "enc", hex(sel)], input=data,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    g = gi = b = bi = s = si = -1
    for ln in p.stderr.decode().splitlines():
        if ln.startswith("P30PRIZE"):
            _, a1, a2, a3, a4, a5, a6 = ln.split()
            g = int(a1.split("=")[1])
            gi = int(a2.split("=")[1])
            b = int(a3.split("=")[1])
            bi = int(a4.split("=")[1])
            s = int(a5.split("=")[1])
            si = int(a6.split("=")[1])
    return (iid, hex(sel), p.returncode, g, gi, b, bi, s, si)


def main():
    workers = int(sys.argv[1])
    cells = []
    for seed in range(17):
        for iid, data in battery.corpus_for_seed(seed, "full"):
            for sel in SELS:
                cells.append((iid, data, sel))
    print("cells=%d" % len(cells), flush=True)
    out = open(os.path.join(HERE, "prize_full.tsv"), "w")
    out.write("input\tsel\trc\tg6\tg6int\tbig\tbigint\tsb\tsbint\n")
    tg = tgi = tb = tbi = ts = tsi = 0
    maxbi = ("", "", -1)
    maxsi = ("", "", -1)
    with cf.ThreadPoolExecutor(max_workers=workers) as ex:
        for r in ex.map(one, cells):
            out.write("%s\t%s\t%d\t%d\t%d\t%d\t%d\t%d\t%d\n" % r)
            tg += r[3]
            tgi += r[4]
            tb += r[5]
            tbi += r[6]
            ts += r[7]
            tsi += r[8]
            if r[6] > maxbi[2]:
                maxbi = (r[0], r[1], r[6])
            if r[8] > maxsi[2]:
                maxsi = (r[0], r[1], r[8])
    out.close()
    print("DONE n=%d g6=%d g6int=%d big=%d bigint=%d sb=%d sbint=%d"
          % (len(cells), tg, tgi, tb, tbi, ts, tsi))
    print("max-bigint-cell %s %s %d" % maxbi)
    print("max-sbint-cell %s %s %d" % maxsi)


if __name__ == "__main__":
    main()
