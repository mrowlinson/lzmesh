#!/usr/bin/env python3
"""p28-lazy prize census: skipped/attempted LAZYPRE stores per cell.

Runs lz_cli once per roster cell with LZ+RECORD+COUNT (or a named
shape), parses stderr P28LZ line. Counts LOCAL.
Usage: countlz.py <roster> [workers] [out.tsv] [shape]
"""
import concurrent.futures as cf
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from sweeplz import cell_input, SHAPES  # noqa: E402

LZ = os.path.join(HERE, "lz_cli")
RX = re.compile(rb"P28LZ skipped=(\d+) attempted=(\d+) encodes=(\d+)")


def one(args):
    cell, shape = args
    data, sel = cell_input(cell)
    e = dict(os.environ)
    e.update(SHAPES[shape])
    e["LZMESH_P28Z_RECORD"] = "1"
    e["LZMESH_P28Z_COUNT"] = "1"
    try:
        p = subprocess.run([LZ, "enc", sel], input=data,
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                           timeout=180, env=e)
    except subprocess.TimeoutExpired:
        return (cell, "-", "-", "timeout", "-")
    if p.returncode != 0:
        return (cell, "-", "-", f"rc{p.returncode}", "-")
    m = RX.search(p.stderr)
    if not m:
        return (cell, "-", "-", "noprize", "-")
    return (cell, m.group(1).decode(), m.group(2).decode(), "ok",
            m.group(3).decode())


def main():
    cells = [ln.strip() for ln in open(sys.argv[1]) if ln.strip()]
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    out = os.path.join(HERE, sys.argv[3]) if len(sys.argv) > 3 else os.path.join(HERE, "prize.tsv")
    shape = sys.argv[4] if len(sys.argv) > 4 else "LZ"
    sk = at = 0
    bad = 0
    with open(out, "w") as fh:
        fh.write("cell\tskipped\tattempted\tstatus\tencodes\n")
        with cf.ThreadPoolExecutor(max_workers=workers) as ex:
            for row in ex.map(one, [(c, shape) for c in cells]):
                fh.write("\t".join(row) + "\n")
                if row[3] == "ok":
                    sk += int(row[1])
                    at += int(row[2])
                else:
                    bad += 1
    print(f"DONE cells={len(cells)} shape={shape} bad={bad} skipped={sk} attempted={at}",
          flush=True)


if __name__ == "__main__":
    main()
