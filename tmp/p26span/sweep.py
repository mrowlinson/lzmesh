#!/usr/bin/env python3
"""p26-span pin sweep: byte DIV per SPAN-coverage shape over SPAN readers.

Own probe (span_cli), own byte compares. Memo live-span.tsv consumed as
cell NAMES only; every verdict re-derived here. Counts LOCAL, load-robust.
Shapes: NOSPAN, NOH3, NOH2, NOH1, H3ONLY, H2ONLY, H1ONLY, FLOODNOGUARD,
plus knob-off neutrality (IDENT expected all cells).
"""
import concurrent.futures as cf
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(WT, "port", "tests", "battery"))
import battery  # noqa: E402

BASE = os.path.join(HERE, "span_base_cli")
SPAN = os.path.join(HERE, "span_cli")
CORPUS = os.path.join(WT, "port", "bench", "corpus")

SHAPES = {
    "OFF": {},
    "NOSPAN": {"LZMESH_P26S_NOSPAN": "1"},
    "NOH3": {"LZMESH_P26S_NOH3": "1"},
    "NOH2": {"LZMESH_P26S_NOH2": "1"},
    "NOH1": {"LZMESH_P26S_NOH1": "1"},
    "H3ONLY": {"LZMESH_P26S_NOH2": "1", "LZMESH_P26S_NOH1": "1"},
    "H2ONLY": {"LZMESH_P26S_NOH3": "1", "LZMESH_P26S_NOH1": "1"},
    "H1ONLY": {"LZMESH_P26S_NOH3": "1", "LZMESH_P26S_NOH2": "1"},
    "FLOODNOGUARD": {"LZMESH_P26S_FLOODNOGUARD": "1"},
    "NOFLOOD": {"LZMESH_P26S_NOFLOOD": "1"},
    "NOFH3": {"LZMESH_P26S_NOFH3": "1"},
    "NOFH2": {"LZMESH_P26S_NOFH2": "1"},
    "NOFH1": {"LZMESH_P26S_NOFH1": "1"},
}


def run(cmd, data, env=None, timeout=120):
    e = dict(os.environ)
    if env:
        e.update(env)
    try:
        p = subprocess.run(cmd, input=data, stdout=subprocess.PIPE,
                           stderr=subprocess.PIPE, timeout=timeout, env=e)
    except subprocess.TimeoutExpired:
        return ("timeout", b"")
    if p.returncode == 0:
        return ("ok", p.stdout)
    if p.returncode == 10:
        return ("refused", b"")
    return ("crash", p.stderr[:200])


def cell_input(cell):
    if cell == "text256k-e09":
        return open(os.path.join(CORPUS, "text-256k.bin"), "rb").read(), "e09"
    if cell == "mixed128k-e09":
        return open(os.path.join(CORPUS, "mixed-128k.bin"), "rb").read(), "e09"
    iid, sel = cell.rsplit("-", 1)
    seed = int(iid.split("-")[0][1:])
    for i2, data in battery.corpus_for_seed(seed, "full"):
        if i2 == iid:
            return data, sel
    raise KeyError(cell)


def one(args):
    cell, shape = args
    data, sel = cell_input(cell)
    sa, oa = run([BASE, "enc", sel], data)
    sb, ob = run([SPAN, "enc", sel], data, env=SHAPES[shape])
    if sa != "ok" or sb != "ok":
        return (cell, shape, f"{sa}/{sb}")
    return (cell, shape, "IDENT" if oa == ob else "DIV")


def main():
    cells = [ln.strip() for ln in open(sys.argv[1]) if ln.strip()]
    shapes = sys.argv[2].split(",") if len(sys.argv) > 2 else list(SHAPES)
    workers = int(sys.argv[3]) if len(sys.argv) > 3 else 8
    jobs = [(c, s) for c in cells for s in shapes]
    out = os.path.join(HERE, sys.argv[4]) if len(sys.argv) > 4 else os.path.join(HERE, "sweep.tsv")
    div = {s: 0 for s in shapes}
    tot = {s: 0 for s in shapes}
    with open(out, "w") as fh:
        fh.write("cell\tshape\tverdict\n")
        with cf.ThreadPoolExecutor(max_workers=workers) as ex:
            for i, row in enumerate(ex.map(one, jobs)):
                fh.write("\t".join(row) + "\n")
                tot[row[1]] += 1
                if row[2] == "DIV":
                    div[row[1]] += 1
                if (i + 1) % 1000 == 0:
                    print(f"{i+1}/{len(jobs)}", flush=True)
    print(f"DONE cells={len(cells)} shapes={len(shapes)}", flush=True)
    for s in shapes:
        print(f"{s}: DIV={div[s]}/{tot[s]}", flush=True)


if __name__ == "__main__":
    main()
