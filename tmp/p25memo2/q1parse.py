#!/usr/bin/env python3
"""q1parse: parse-level takes (T4TAKE trace) for all 624 + pass-agreement."""
import concurrent.futures as cf
import csv
import os
import subprocess
import sys
import tempfile

import sweep
import drill

HERE = os.path.dirname(os.path.abspath(__file__))


def one(tag):
    data, sel = drill.cell_input(tag)
    d = tempfile.mkdtemp(prefix="q1parse-")
    inp = os.path.join(d, "in.bin")
    open(inp, "wb").write(data)
    env = dict(os.environ)
    env["LZMESH_T4_TRACE"] = "1"
    p = subprocess.run([sweep.PROBE, "enc", sel], stdin=open(inp, "rb"),
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                       env=env, timeout=300)
    assert p.returncode == 0, tag
    tl = [ln for ln in p.stderr.decode().splitlines()
          if ln.startswith("T4TAKE")]
    ms = [int(x.split()[1].split("=")[1]) for x in
          [ln for ln in tl]]
    if len(ms) == 0:
        agree, pm = "Y0", []
    elif len(ms) % 2 == 0 and ms[:len(ms) // 2] == ms[len(ms) // 2:]:
        agree, pm = "Y2", ms[:len(ms) // 2]
    else:
        agree, pm = "S1", ms
    return (tag, len(p.stdout), len(pm), agree,
            ",".join(str(x) for x in pm))


def main():
    cells = [ln.strip() for ln in open(sys.argv[1]) if ln.strip()]
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    sweep.build_aux()
    with open(f"{HERE}/q1parse.tsv", "w") as fh:
        fh.write("tag\tout\tptakes\tagree\tpm\n")
        with cf.ThreadPoolExecutor(max_workers=workers) as ex:
            for r in ex.map(one, cells):
                fh.write("\t".join(str(x) for x in r) + "\n")
    print("WROTE q1parse.tsv", flush=True)


if __name__ == "__main__":
    main()
