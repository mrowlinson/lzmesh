#!/usr/bin/env python3
"""p27-slot prize census: skipped/attempted SPAN stores per cell under SLOT1X.

Runs slot1x_cli once per roster cell with SLOT1X+COUNT, parses stderr
P27SLOT line. Counts LOCAL. Usage: count1x.py <roster> [workers] [out.tsv]
"""
import concurrent.futures as cf
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from sweep1x import cell_input, SHAPES  # noqa: E402

SLOT = os.path.join(HERE, "slot1x_cli")
RX = re.compile(rb"P27SLOT skipped=(\d+) attempted=(\d+) encodes=(\d+)")


def one(cell):
    data, sel = cell_input(cell)
    e = dict(os.environ)
    e.update(SHAPES["SLOT1X"])
    e["LZMESH_P27X_RECORD"] = "1"
    e["LZMESH_P27X_COUNT"] = "1"
    try:
        p = subprocess.run([SLOT, "enc", sel], input=data,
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
    sk = at = 0
    bad = 0
    with open(out, "w") as fh:
        fh.write("cell\tskipped\tattempted\tstatus\tencodes\n")
        with cf.ThreadPoolExecutor(max_workers=workers) as ex:
            for row in ex.map(one, cells):
                fh.write("\t".join(row) + "\n")
                if row[3] == "ok":
                    sk += int(row[1])
                    at += int(row[2])
                else:
                    bad += 1
    print(f"DONE cells={len(cells)} bad={bad} skipped={sk} attempted={at}",
          flush=True)


if __name__ == "__main__":
    main()
