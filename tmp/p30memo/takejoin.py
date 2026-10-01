#!/usr/bin/env python3
"""takejoin: strict big-tier interior proofs for QUESTION-p30chain-1.

usage: takejoin.py <workers>
1. H-WIN join: e05 T4PEEK h-leg (7B-tier, big) with interior src +
   len>=7, joined to a take m==pos+1 dist==hdist => the take CONSUMED
   a big-tier interior resident (strict; IDENT cells transfer).
2. Boundary take census: takes with interior src len>=5 within 16 of
   the random->periodic boundary on bm-/rc-emb cells.
"""
import concurrent.futures as cf
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "..", "p29memo"))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(WT, "port", "tests", "battery"))
import battery  # noqa: E402
import boundmat  # noqa: E402
import runcells  # noqa: E402
from takebig import interiors, load  # noqa: E402

CLI = os.path.join(WT, "port", "port_cli")
ORC = os.path.join(HERE, "..", "oracle_probe-p30")
TAKE = re.compile(r"T4TAKE m=(\d+) run=(\d+) len=(\d+) dist=(\d+) isn=(\d+)")
PEEK = re.compile(r"T4PEEK pos=(\d+) cur=(\d+)@(\d+) r0=(\d+):(\d+)@(\d+) "
                  r"h=(\d+):(\d+)@(\d+)")


def run(path, args, data, env=None):
    e = dict(os.environ)
    if env:
        e.update(env)
    p = subprocess.run([path] + args, input=data, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE, env=e)
    return p.returncode, p.stdout, p.stderr


def boundary_of(tag):
    if tag.startswith("bm-emb-P"):
        return int(tag.split("-")[2][1:])
    if "-emb-" in tag:
        return 512
    return None


def one(cell):
    tag, data, sel = cell
    prc, pout = run(CLI, ["enc", sel], data)[:2]
    orc, oout = run(ORC, ["enc", sel], data)[:2]
    ident = (prc == 0 and orc == 0 and pout == oout)
    _, _, err = run(CLI, ["enc", sel], data, {"LZMESH_T4_TRACE": "1"})
    t = err.decode()
    takes = [tuple(int(x) for x in m.groups()) for m in TAKE.finditer(t)]
    peeks = [tuple(int(x) for x in m.groups()) for m in PEEK.finditer(t)]
    intr = interiors(data)
    bym = {}
    for i, tk in enumerate(takes):
        bym.setdefault(tk[0], []).append((i,) + tk)
    wins = []
    if sel == "e05":
        for (pos, cl, cd, r0h, r0l, r0d, hh, hl, hd) in peeks:
            if hh and hl >= 7 and (pos + 1 - hd) in intr:
                for (i, m, run_, ln, dist, isn) in bym.get(pos + 1, []):
                    if dist == hd:
                        wins.append((tag, "IDENT" if ident else "DIV",
                                     pos, i, m, ln, dist, pos + 1 - hd))
    bnd = []
    B = boundary_of(tag)
    if B is not None:
        for i, (m, run_, ln, dist, isn) in enumerate(takes):
            if isn == 1 and ln >= 5 and (m - dist) in intr \
                    and abs(m - B) <= 16:
                bnd.append((tag, sel, "IDENT" if ident else "DIV", i, m,
                            ln, dist, m - dist, B))
    return wins, bnd


def main():
    workers = int(sys.argv[1])
    cells = load()
    print("cells=%d" % len(cells), flush=True)
    w = open(os.path.join(HERE, "takejoin-w.tsv"), "w")
    w.write("tag\tident\tpos\ttake_i\tm\tlen\tdist\tsrc\n")
    b = open(os.path.join(HERE, "takejoin-b.tsv"), "w")
    b.write("tag\tsel\tident\ttake_i\tm\tlen\tdist\tsrc\tB\n")
    nw = nb = 0
    wcells = set()
    with cf.ThreadPoolExecutor(max_workers=workers) as ex:
        for wins, bnds in ex.map(one, cells):
            for r in wins:
                w.write("%s\t%s\t%d\t%d\t%d\t%d\t%d\t%d\n" % r)
                nw += 1
                wcells.add(r[0])
            for r in bnds:
                b.write("%s\t%s\t%s\t%d\t%d\t%d\t%d\t%d\t%d\n" % r)
                nb += 1
    w.close()
    b.close()
    print("DONE hwins=%d hwin-cells=%d boundary=%d" % (nw, len(wcells), nb))


if __name__ == "__main__":
    main()
