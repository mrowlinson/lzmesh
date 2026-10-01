#!/usr/bin/env python3
"""maskskip: per-path attribution on T2-DIV cells + T2048/T4096 bound.

usage: maskskip.py <workers>
cells: all T2-DIV tags from runskip.tsv + 200 IDENT controls.
arms (p29bprobe): T2 x mask{1,2,4,8,16,32,63} + T{2048,4096} x mask63.
out: maskskip.tsv + summary.
"""
import concurrent.futures as cf
import csv
import os
import random
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(WT, "port", "tests", "battery"))
import battery  # noqa: E402
import runcells  # noqa: E402

CLI = os.path.join(WT, "port", "port_cli")
PROBE = os.path.join(HERE, "p29bprobe")
MASKS = (1, 2, 4, 8, 16, 32, 63)
ARMS = [("m%d" % m, {"LZMESH_P29_RUNSKIP": "2", "LZMESH_P29_MASK": str(m)})
        for m in MASKS] + \
       [("T2048", {"LZMESH_P29_RUNSKIP": "2048", "LZMESH_P29_MASK": "63"}),
        ("T4096", {"LZMESH_P29_RUNSKIP": "4096", "LZMESH_P29_MASK": "63"})]
PNAME = {1: "direct", 2: "span", 4: "flood", 8: "skipback", 16: "g6",
         32: "g6big", 63: "all"}


def enc(path, sel, data, env):
    e = dict(os.environ)
    e.update(env)
    p = subprocess.run([path, "enc", sel], input=data,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=e)
    return None if p.returncode != 0 else p.stdout


def load_cells():
    rows = list(csv.DictReader(open(os.path.join(HERE, "runskip.tsv")),
                               delimiter="\t"))
    div = [r["tag"] for r in rows if r["T2"] == "D"]
    ident = [r["tag"] for r in rows if r["T2"] == "I"]
    random.Random(29).shuffle(ident)
    tags = div + ident[:200]
    craft = dict((t, (d, s)) for t, d, s in runcells.cells())
    CORPUS = os.path.join(WT, "port", "bench", "corpus")
    corp = {}
    out = []
    for tag in tags:
        if tag in craft:
            d, s = craft[tag]
            out.append((tag, d, s))
        elif tag == "text256k-e09":
            out.append((tag, open(os.path.join(CORPUS, "text-256k.bin"),
                                 "rb").read(), "e09"))
        elif tag == "mixed128k-e09":
            out.append((tag, open(os.path.join(CORPUS, "mixed-128k.bin"),
                                 "rb").read(), "e09"))
        else:
            iid, sel = tag.rsplit("-", 1)
            seed = int(iid.split("-")[0][1:])
            if seed not in corp:
                corp[seed] = dict((i2, d) for i2, d in
                                  battery.corpus_for_seed(seed, "full"))
            out.append((tag, corp[seed][iid], sel))
    return out, set(div)


def one(cell):
    tag, data, sel = cell
    base = enc(CLI, sel, data, {})
    row = []
    for _, env in ARMS:
        o = enc(PROBE, sel, data, env)
        row.append("I" if o == base else ("F" if o is None else "D"))
    return (tag,) + tuple(row)


def main():
    workers = int(sys.argv[1])
    cells, divset = load_cells()
    print("cells=%d (div %d) arms=%d" % (len(cells), len(divset), len(ARMS)),
          flush=True)
    out = open(os.path.join(HERE, "maskskip.tsv"), "w")
    out.write("tag\t" + "\t".join(a[0] for a in ARMS) + "\n")
    res = {}
    with cf.ThreadPoolExecutor(max_workers=workers) as ex:
        for r in ex.map(one, cells):
            out.write("\t".join(r) + "\n")
            res[r[0]] = r[1:]
    out.close()
    hdr = [a[0] for a in ARMS]
    print("DIV on div-subset / control:")
    for i, a in enumerate(hdr):
        d = sum(1 for t in divset if res[t][i] == "D")
        c = sum(1 for t in res if t not in divset and res[t][i] == "D")
        print("  %-5s div-sub %d control %d" % (a, d, c))
    # m63 repro check
    bad = sum(1 for t in divset if res[t][hdr.index("m63")] != "D")
    print("m63 non-repro on div-subset:", bad)
    for a in ("T2048", "T4096"):
        i = hdr.index(a)
        print("--- %s DIV:" % a)
        for t in sorted(divset):
            if res[t][i] == "D":
                print("   ", t)


if __name__ == "__main__":
    main()
