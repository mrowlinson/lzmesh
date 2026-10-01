#!/usr/bin/env python3
"""takebig: big-tier interior-read census for QUESTION-p30chain-1.

usage: takebig.py <workers>
corpus: roster1475 x {e09,e05} + runcells crafted 408 + boundmat 252.
arms (stock cli): port vs oracle bytes; port T4TAKE+T4PEEK traces.
(a) hash-NEW (isn=1) takes with src in dist-1 run interior, by len
    band (len>=5 = big-tier-plausible: 5B/7B hash must match).
(b) T4PEEK duel legs (cur/r0/h) with interior src + len>=5 on
    boundary-duel cells (boundmat DIVs + all emb cells).
out: takebig.tsv (per-take/leg hits) + summary.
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


def interiors(data):
    """set of dist-1 run interior positions (src[i]==src[i-1])."""
    out = set()
    for i in range(1, len(data)):
        if data[i] == data[i - 1]:
            out.add(i)
    return out


def load():
    CORPUS = os.path.join(WT, "port", "bench", "corpus")
    cells = []
    corp = {}
    for ln in open(os.path.join(HERE, "..", "p28memo", "lzroster1475.txt")):
        tag = ln.strip()
        if not tag:
            continue
        if tag == "text256k-e09":
            d = open(os.path.join(CORPUS, "text-256k.bin"), "rb").read()
            cells.append(("text256k-e09", d, "e09"))
            cells.append(("text256k-e05", d, "e05"))
        elif tag == "mixed128k-e09":
            d = open(os.path.join(CORPUS, "mixed-128k.bin"), "rb").read()
            cells.append(("mixed128k-e09", d, "e09"))
            cells.append(("mixed128k-e05", d, "e05"))
        else:
            iid, _ = tag.rsplit("-", 1)
            seed = int(iid.split("-")[0][1:])
            if seed not in corp:
                corp[seed] = dict((i2, d) for i2, d in
                                  battery.corpus_for_seed(seed, "full"))
            d = corp[seed][iid]
            base = iid
            cells.append((base + "-e09", d, "e09"))
            cells.append((base + "-e05", d, "e05"))
    for tag, d, sel in runcells.cells():
        cells.append(("rc-" + tag, d, sel))
    for tag, d, sel, P, dd, L in boundmat.cells():
        cells.append(("bm-" + tag, d, sel))
    return cells


def one(cell):
    tag, data, sel = cell
    prc, pout = run(CLI, ["enc", sel], data)[:2]
    orc, oout = run(ORC, ["enc", sel], data)[:2]
    ident = (prc == 0 and orc == 0 and pout == oout)
    _, _, err = run(CLI, ["enc", sel], data, {"LZMESH_T4_TRACE": "1"})
    intr = interiors(data)
    takes = [tuple(int(x) for x in m.groups())
             for m in TAKE.finditer(err.decode())]
    peeks = [tuple(int(x) for x in m.groups())
             for m in PEEK.finditer(err.decode())]
    # (a) hash-NEW interior-sourced takes by len band
    ahits = []
    for i, (m, run_, ln, dist, isn) in enumerate(takes):
        src = m - dist
        if src in intr and isn == 1:
            band = "2-4" if ln < 5 else ("5-6" if ln < 7 else "7+")
            ahits.append((tag, sel, "IDENT" if ident else "DIV", i, m,
                          ln, dist, src, band))
    # (b) peek legs with interior src + len>=5
    bhits = []
    for (pos, cl, cd, r0h, r0l, r0d, hh, hl, hd) in peeks:
        for leg, have, ln, dist, base in (("cur", 1, cl, cd, pos),
                                          ("r0", r0h, r0l, r0d, pos),
                                          ("h", hh, hl, hd, pos + 1)):
            if have and ln >= 5 and (base - dist) in intr:
                bhits.append((tag, sel, "IDENT" if ident else "DIV",
                              pos, leg, ln, dist, base - dist))
    return (tag, sel, ident, len(takes), len(peeks), ahits, bhits)


def main():
    workers = int(sys.argv[1])
    cells = load()
    print("cells=%d" % len(cells), flush=True)
    out = open(os.path.join(HERE, "takebig.tsv"), "w")
    out.write("tag\tsel\tident\tntake\tnpeek\n")
    ah = open(os.path.join(HERE, "takebig-a.tsv"), "w")
    ah.write("tag\tsel\tident\ttake_i\tm\tlen\tdist\tsrc\tband\n")
    bh = open(os.path.join(HERE, "takebig-b.tsv"), "w")
    bh.write("tag\tsel\tident\tpos\tleg\tlen\tdist\tsrc\n")
    na = nb = ni = 0
    with cf.ThreadPoolExecutor(max_workers=workers) as ex:
        for (tag, sel, ident, nt, np_, a, b) in ex.map(one, cells):
            out.write("%s\t%s\t%s\t%d\t%d\n"
                      % (tag, sel, "I" if ident else "D", nt, np_))
            ni += ident
            for r in a:
                ah.write("%s\t%s\t%s\t%d\t%d\t%d\t%d\t%d\t%s\n" % r)
                na += 1
            for r in b:
                bh.write("%s\t%s\t%s\t%d\t%s\t%d\t%d\t%d\n" % r)
                nb += 1
    out.close()
    ah.close()
    bh.close()
    print("DONE n=%d ident=%d ahits=%d bhits=%d"
          % (len(cells), ni, na, nb))


if __name__ == "__main__":
    main()