#!/usr/bin/env python3
"""boundmat: MSH boundary-duel matrix (oracle vs port bytes, stock cli).

usage: boundmat.py <workers>
cells: prefix P x period-L x d x sel. prefix = P random bytes (seeded),
then period-d pattern x L, then 512B random tail. Pins the HINT-P29
sec3 edges: L 32/128 DIV onset + d257 L<d IDENT edge, and whether the
edge moves with prefix length (boundary-duel vs steady-state).
"""
import concurrent.futures as cf
import os
import random
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
CLI = os.path.join(WT, "port", "port_cli")
ORC = os.path.join(HERE, "..", "oracle_probe-p30")

PS = (0, 64, 256, 512, 2048, 8192)
LS = (32, 64, 96, 128, 192, 256, 512)
DS = (4, 32, 257)
SELS = ("e09", "e05")


def rnd(n, seed):
    g = random.Random(seed)
    return bytes(g.randrange(256) for _ in range(n))


def cells():
    out = []
    for P in PS:
        for d in DS:
            pat = rnd(d, 31000 + d)
            for L in LS:
                per = (pat * (L // d + 1))[:L]
                data = rnd(P, 32000 + P) + per + rnd(512, 33000 + P + L)
                for sel in SELS:
                    out.append(("emb-P%d-d%d-L%d-%s" % (P, d, L, sel),
                                data, sel, P, d, L))
    return out


def run(path, args, data):
    p = subprocess.run([path] + args, input=data, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE)
    return p.returncode, p.stdout


def one(cell):
    tag, data, sel, P, d, L = cell
    prc, pout = run(CLI, ["enc", sel], data)
    orc, oout = run(ORC, ["enc", sel], data)
    if prc != 0 or orc != 0:
        return (tag, sel, P, d, L, "REF" if orc != 0 else "PFAIL")
    return (tag, sel, P, d, L, "I" if pout == oout else "D")


def main():
    workers = int(sys.argv[1])
    cs = cells()
    print("cells=%d" % len(cs), flush=True)
    out = open(os.path.join(HERE, "boundmat.tsv"), "w")
    out.write("tag\tsel\tP\td\tL\tverdict\n")
    res = []
    with cf.ThreadPoolExecutor(max_workers=workers) as ex:
        for r in ex.map(one, cs):
            out.write("%s\t%s\t%d\t%d\t%d\t%s\n" % r)
            res.append(r)
    out.close()
    # matrix: rows (d,sel), cols P, values = min-DIV-L / onset
    print("DONE n=%d" % len(res))
    for d in DS:
        for sel in SELS:
            row = []
            for P in PS:
                divs = sorted(L for (t, s, p, dd, L, v) in res
                              if s == sel and p == P and dd == d and v == "D")
                row.append("P%d:%s" % (P, min(divs) if divs else "-"))
            print("  d=%-3d %s %s" % (d, sel, " ".join(row)))
    nd = sum(1 for r in res if r[5] == "D")
    print("DIV total=%d/%d" % (nd, len(res)))


if __name__ == "__main__":
    main()
