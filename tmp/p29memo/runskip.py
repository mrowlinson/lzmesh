#!/usr/bin/env python3
"""runskip: RUNSKIP T-ladder + I5_RUN arms byte-compare sweep.

usage: runskip.py <roster|none> <workers> [craftonly]
  base = stock port_cli; probe knobs-off gate IDENT required every cell.
  arms: i5run1 (LZMESH_I5_RUN=1, stock cli), i5run3 (=3), T in ladder
        (LZMESH_P29_RUNSKIP=T, p29probe). out: runskip.tsv + summary.
LOCAL counts/bytes only, no timing.
"""
import concurrent.futures as cf
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "p26memo"))
sys.path.insert(0, os.path.join(WT, "port", "tests", "battery"))
import battery  # noqa: E402
import runcells  # noqa: E402

CLI = os.path.join(WT, "port", "port_cli")
PROBE = os.path.join(HERE, "p29probe")
LADDER = (2, 4, 8, 16, 32, 64, 128, 256, 1024)
ARMS = [("i5run1", CLI, {"LZMESH_I5_RUN": "1"}),
        ("i5run3", CLI, {"LZMESH_I5_RUN": "3"})] + \
       [("T%d" % t, PROBE, {"LZMESH_P29_RUNSKIP": str(t)}) for t in LADDER]


def enc(path, sel, data, env):
    e = dict(os.environ)
    e.update(env)
    p = subprocess.run([path, "enc", sel], input=data,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=e)
    if p.returncode != 0:
        return None
    return p.stdout


def roster_cells(path):
    out = []
    corp = {}
    CORPUS = os.path.join(WT, "port", "bench", "corpus")
    for ln in open(path):
        tag = ln.strip()
        if not tag:
            continue
        if tag == "text256k-e09":
            out.append((tag, open(os.path.join(CORPUS, "text-256k.bin"),
                                 "rb").read(), "e09"))
            continue
        if tag == "mixed128k-e09":
            out.append((tag, open(os.path.join(CORPUS, "mixed-128k.bin"),
                                 "rb").read(), "e09"))
            continue
        iid, sel = tag.rsplit("-", 1)
        seed = int(iid.split("-")[0][1:])
        if seed not in corp:
            corp[seed] = dict((i2, d) for i2, d in
                              battery.corpus_for_seed(seed, "full"))
        out.append((tag, corp[seed][iid], sel))
    return out


def one(cell):
    tag, data, sel = cell
    base = enc(CLI, sel, data, {})
    if base is None:
        return (tag, sel, len(data), "BASEFAIL") + ("?",) * len(ARMS)
    off = enc(PROBE, sel, data, {})
    gate = "G" if off == base else "GFAIL"
    row = []
    for _, path, env in ARMS:
        o = enc(path, sel, data, env)
        row.append("I" if o == base else ("F" if o is None else "D"))
    ic = runcells.run_interior_counts(data, LADDER)
    prize = ",".join(str(ic[t]) for t in LADDER)
    return (tag, sel, len(data), gate) + tuple(row) + (prize,)


def main():
    roster, workers = sys.argv[1], int(sys.argv[2])
    craftonly = len(sys.argv) > 3 and sys.argv[3] == "craftonly"
    cells = []
    if not craftonly:
        cells += roster_cells(os.path.join(HERE, "..", "p28memo",
                                           "lzroster1475.txt"))
    cells += runcells.cells()
    print("cells=%d arms=%d workers=%d" % (len(cells), len(ARMS), workers),
          flush=True)
    hdr = ["tag", "sel", "n", "gate"] + [a[0] for a in ARMS] + ["prize"]
    out = open(os.path.join(HERE, "runskip.tsv"), "w")
    out.write("\t".join(hdr) + "\n")
    div = {a[0]: 0 for a in ARMS}
    gfails = 0
    n = 0
    with cf.ThreadPoolExecutor(max_workers=workers) as ex:
        for r in ex.map(one, cells):
            out.write("\t".join(str(x) for x in r) + "\n")
            n += 1
            if r[3] != "G":
                gfails += 1
            for i, a in enumerate(ARMS):
                if r[4 + i] == "D":
                    div[a[0]] += 1
            if n % 200 == 0:
                print("  %d/%d" % (n, len(cells)), flush=True)
    out.close()
    print("DONE n=%d gfails=%d" % (n, gfails))
    for a in ARMS:
        print("  DIV %-6s %d" % (a[0], div[a[0]]))


if __name__ == "__main__":
    main()
