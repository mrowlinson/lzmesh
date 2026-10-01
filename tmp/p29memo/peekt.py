#!/usr/bin/env python3
"""peekt: L9 n1-peek tier-mask sweep. usage: peekt.py <workers> [craftonly]

cells: roster-1475 (e09) + crafted e09 run1/per. arms (p29cprobe):
k1 (7-only), k3 (7+5), k5 (7+3), k8 (hash-off). base = stock cli.
out: peekt.tsv + summary. LOCAL bytes only.
"""
import concurrent.futures as cf
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(WT, "port", "tests", "battery"))
import battery  # noqa: E402
import runcells  # noqa: E402

CLI = os.path.join(WT, "port", "port_cli")
PROBE = os.path.join(HERE, "p29cprobe")
ARMS = [("k1", {"LZMESH_P29_PEEKT": "1"}),
        ("k3", {"LZMESH_P29_PEEKT": "3"}),
        ("k5", {"LZMESH_P29_PEEKT": "5"}),
        ("k8", {"LZMESH_P29_PEEKT": "8"})]


def enc(path, sel, data, env):
    e = dict(os.environ)
    e.update(env)
    p = subprocess.run([path, "enc", sel], input=data,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=e)
    return None if p.returncode != 0 else p.stdout


def load():
    CORPUS = os.path.join(WT, "port", "bench", "corpus")
    craftonly = len(sys.argv) > 2 and sys.argv[2] == "craftonly"
    cells = [(t, d, s) for t, d, s in runcells.cells() if s == "e09"]
    if not craftonly:
        corp = {}
        for ln in open(os.path.join(HERE, "..", "p28memo",
                                    "lzroster1475.txt")):
            tag = ln.strip()
            if not tag:
                continue
            if tag == "text256k-e09":
                cells.append((tag, open(os.path.join(CORPUS,
                                                     "text-256k.bin"),
                                        "rb").read(), "e09"))
            elif tag == "mixed128k-e09":
                cells.append((tag, open(os.path.join(CORPUS,
                                                     "mixed-128k.bin"),
                                        "rb").read(), "e09"))
            else:
                iid, sel = tag.rsplit("-", 1)
                seed = int(iid.split("-")[0][1:])
                if seed not in corp:
                    corp[seed] = dict((i2, d) for i2, d in
                                      battery.corpus_for_seed(seed, "full"))
                cells.append((tag, corp[seed][iid], sel))
    return cells


def one(cell):
    tag, data, sel = cell
    base = enc(CLI, sel, data, {})
    if base is None:
        return (tag, "BASEFAIL") + ("?",) * len(ARMS)
    off = enc(PROBE, sel, data, {})
    gate = "G" if off == base else "GFAIL"
    row = []
    for _, env in ARMS:
        o = enc(PROBE, sel, data, env)
        row.append("I" if o == base else ("F" if o is None else "D"))
    return (tag, gate) + tuple(row)


def main():
    workers = int(sys.argv[1])
    cells = load()
    print("cells=%d" % len(cells), flush=True)
    out = open(os.path.join(HERE, "peekt.tsv"), "w")
    out.write("tag\tgate\t" + "\t".join(a[0] for a in ARMS) + "\n")
    div = {a[0]: 0 for a in ARMS}
    gf = 0
    n = 0
    with cf.ThreadPoolExecutor(max_workers=workers) as ex:
        for r in ex.map(one, cells):
            out.write("\t".join(r) + "\n")
            n += 1
            if r[1] != "G":
                gf += 1
            for i, a in enumerate(ARMS):
                if r[2 + i] == "D":
                    div[a[0]] += 1
    out.close()
    print("DONE n=%d gfails=%d" % (n, gf))
    for a in ARMS:
        print("  DIV %-3s %d" % (a[0], div[a[0]]))


if __name__ == "__main__":
    main()
