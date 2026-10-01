#!/usr/bin/env python3
"""mshdisc: MSH-shape equivalence discriminators (oracle vs port bytes).

usage: mshdisc.py <workers>
cells: crafted 408 (run1/per x e09/e05) + stress 60 (deep-chain periodic
d1-8 x L4k-64k, rep-heavy, gap-shapes). arm: port_cli vs oracle_probe
bytes compare. out: mshdisc.tsv + by-shape rates.
"""
import concurrent.futures as cf
import os
import random
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
import runcells  # noqa: E402

CLI = os.path.join(WT, "port", "port_cli")
ORC = os.path.join(HERE, "..", "oracle_probe")


def stress():
    out = []
    g = random.Random(2900)
    for d in (1, 2, 3, 4, 5, 6, 7, 8):
        pat = bytes(g.randrange(256) for _ in range(d))
        for L in (4096, 16384, 65536):
            per = (pat * (L // d + 1))[:L]
            for sel in ("e09", "e05"):
                out.append(("chain-d%d-L%d-%s" % (d, L, sel), per, sel))
    # rep-heavy: 64B block repeated
    blk = bytes(g.randrange(256) for _ in range(64))
    for rep in (16, 256):
        for sel in ("e09", "e05"):
            out.append(("rep64x%d-%s" % (rep, sel), blk * rep, sel))
    # gap shapes: run - gap - run with varying gaps
    for gap in (1, 7, 65, 1000):
        d = bytes([0x41]) * 200 + bytes(g.randrange(256)
                                        for _ in range(gap)) + \
            bytes([0x41]) * 200
        for sel in ("e09", "e05"):
            out.append(("gap%d-%s" % (gap, sel), d, sel))
    return out


def run(path, args, data):
    p = subprocess.run([path] + args, input=data, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE)
    return p.returncode, p.stdout


def one(cell):
    tag, data, sel = cell
    prc, pout = run(CLI, ["enc", sel], data)
    orc, oout = run(ORC, ["enc", sel], data)
    if prc != 0 or orc != 0:
        return (tag, sel, len(data), "REF" if orc != 0 else "PFAIL")
    return (tag, sel, len(data), "I" if pout == oout else "D")


def main():
    workers = int(sys.argv[1])
    cells = list(runcells.cells()) + stress()
    print("cells=%d" % len(cells), flush=True)
    out = open(os.path.join(HERE, "mshdisc.tsv"), "w")
    out.write("tag\tsel\tn\tverdict\n")
    res = []
    with cf.ThreadPoolExecutor(max_workers=workers) as ex:
        for r in ex.map(one, cells):
            out.write("%s\t%s\t%d\t%s\n" % r)
            res.append(r)
    out.close()
    from collections import Counter
    c = Counter((r[0].split("-")[0], r[3]) for r in res)
    print("DONE n=%d" % len(res))
    fams = sorted(set(k[0] for k in c))
    for f in fams:
        print("  %-8s I=%d D=%d REF=%d" % (f, c[(f, "I")], c[(f, "D")],
                                          c[(f, "REF")]))
    print("--- DIV cells:")
    for r in sorted(res):
        if r[3] == "D":
            print("   %s %s n=%d" % (r[0], r[1], r[2]))


if __name__ == "__main__":
    main()
