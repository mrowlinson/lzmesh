#!/usr/bin/env python3
"""chaindead: W9 chain-walk dead-code verify + single-slot LWW completeness.

usage: chaindead.py <workers>
cells: roster-1475 (e09) + crafted 408. arms (stock cli):
  qpick1 (LZMESH_W9_QPICK=1) bytes vs base; w9take = count W9TAKE lines
  with QPICK=1 + TAKETRACE (walk-fired takes; expect 0 = single-slot
  serves everything). out: chaindead30.tsv + summary.
"""
import concurrent.futures as cf
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "..", "p29memo"))
sys.path.insert(0, os.path.join(WT, "port", "tests", "battery"))
import battery  # noqa: E402
import runcells  # noqa: E402

CLI = os.path.join(WT, "port", "port_cli")


def run(sel, data, env):
    e = dict(os.environ)
    e.update(env)
    p = subprocess.run([CLI, "enc", sel], input=data, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE, env=e)
    return p.returncode, p.stdout, p.stderr


def load():
    CORPUS = os.path.join(WT, "port", "bench", "corpus")
    cells = list(runcells.cells())
    corp = {}
    for ln in open(os.path.join(HERE, "..", "p28memo", "lzroster1475.txt")):
        tag = ln.strip()
        if not tag:
            continue
        if tag == "text256k-e09":
            cells.append((tag, open(os.path.join(CORPUS, "text-256k.bin"),
                                    "rb").read(), "e09"))
        elif tag == "mixed128k-e09":
            cells.append((tag, open(os.path.join(CORPUS, "mixed-128k.bin"),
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
    rc0, base, _ = run(sel, data, {})
    rc1, q1, _ = run(sel, data, {"LZMESH_W9_QPICK": "1"})
    _, _, err = run(sel, data, {"LZMESH_W9_QPICK": "1",
                                "LZMESH_W9_TAKETRACE": "1"})
    w9 = sum(1 for ln in err.decode().splitlines()
             if ln.startswith("W9TAKE"))
    v = "I" if (rc0 == 0 and rc1 == 0 and base == q1) else "D"
    return (tag, sel, v, w9)


def main():
    workers = int(sys.argv[1])
    cells = load()
    print("cells=%d" % len(cells), flush=True)
    out = open(os.path.join(HERE, "chaindead30.tsv"), "w")
    out.write("tag\tsel\tqpick1\tw9takes\n")
    nd = nw = 0
    with cf.ThreadPoolExecutor(max_workers=workers) as ex:
        for r in ex.map(one, cells):
            out.write("%s\t%s\t%s\t%d\n" % r)
            nd += (r[2] == "D")
            nw += r[3]
    out.close()
    print("DONE n=%d qpick1-DIV=%d total-W9TAKE=%d" % (len(cells), nd, nw))


if __name__ == "__main__":
    main()
