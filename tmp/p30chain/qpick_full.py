#!/usr/bin/env python3
"""qpick_full: FULL-scale W9 chain-walk dead verify (P30 step 1 gate-0).

cells: FULL battery set (seeds 0..16 x e00,e01,e05,e09 = 12784).
arms (base port_cli): QPICK=1 bytes vs base bytes; W9TAKE count with
QPICK=1 + TAKETRACE. PASS = 0 DIV + 0 takes.
usage: python3 qpick_full.py <workers> ; out: qpick_full.tsv + summary.
"""
import concurrent.futures as cf
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(WT, "port", "tests", "battery"))
import battery  # noqa: E402

CLI = os.path.join(WT, "port", "port_cli")
SELS = [0xE00, 0xE01, 0xE05, 0xE09]


def run(sel, data, env):
    e = dict(os.environ)
    e.update(env)
    p = subprocess.run([CLI, "enc", hex(sel)], input=data,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return p.returncode, p.stdout, p.stderr


def one(cell):
    iid, data, sel = cell
    rc0, base, _ = run(sel, data, {})
    rc1, q1, _ = run(sel, data, {"LZMESH_W9_QPICK": "1"})
    _, _, err = run(sel, data, {"LZMESH_W9_QPICK": "1",
                                "LZMESH_W9_TAKETRACE": "1"})
    w9 = sum(1 for ln in err.decode().splitlines()
             if ln.startswith("W9TAKE"))
    v = "I" if (rc0 == 0 and rc1 == 0 and base == q1) else "D"
    return (iid, hex(sel), v, w9)


def main():
    workers = int(sys.argv[1])
    cells = []
    for seed in range(17):
        for iid, data in battery.corpus_for_seed(seed, "full"):
            for sel in SELS:
                cells.append((iid, data, sel))
    print("cells=%d" % len(cells), flush=True)
    out = open(os.path.join(HERE, "qpick_full.tsv"), "w")
    out.write("input\tsel\tqpick1\tw9takes\n")
    nd = nw = 0
    divs = []
    with cf.ThreadPoolExecutor(max_workers=workers) as ex:
        for r in ex.map(one, cells):
            out.write("%s\t%s\t%s\t%d\n" % r)
            if r[2] == "D":
                nd += 1
                divs.append(r)
            nw += r[3]
    out.close()
    print("DONE n=%d qpick1-DIV=%d total-W9TAKE=%d" % (len(cells), nd, nw))
    for r in divs[:20]:
        print("DIV", r)


if __name__ == "__main__":
    main()
