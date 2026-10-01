#!/usr/bin/env python3
"""q1r0: r0-coincidence upper bound for served takes (takes-context join).

Candidate = prev take contiguous & same dist & extend(m,dist) >= take.
Usage: python3 q1r0.py <workers>."""
import concurrent.futures as cf
import csv
import os
import sys
import tempfile
import threading

import sweep
import drill

HERE = os.path.dirname(os.path.abspath(__file__))
_tls = threading.local()


def extlen(data, m, dist, cap):
    n = len(data)
    i = 0
    while i < cap and m + i < n and data[m + i] == data[m - dist + i]:
        i += 1
    return i


def one(tag_rows):
    tag, rows = tag_rows
    data, sel = drill.cell_input(tag)
    d = tempfile.mkdtemp(prefix="q1r0-")
    dmp = os.path.join(d, "d.tsv")
    sb, ob = sweep.run([sweep.PROBE, "enc", sel], data, timeout=300)
    assert sb == "ok", tag
    sd, od = sweep.run([sweep.PROBE, "dec", sel], ob,
                       env={"LZMESH_DUMP": dmp}, timeout=300)
    assert sd == "ok" and od == data, tag
    takes = sweep.parse_takes(dmp)
    idx = {m: i for i, (m, t, dd, s) in enumerate(takes)}
    out = []
    for r in rows:
        m = int(r["m"])
        take = int(r["take"])
        dist = int(r["dist"])
        i = idx.get(m)
        contig = samed = False
        if i is not None and i > 0:
            pm, pt, pd, _ = takes[i - 1]
            contig = (pm + pt == m)
            samed = (pd == dist)
        ext = extlen(data, m, dist, take) if m < len(data) else 0
        out.append((tag, m, take, dist, int(contig), int(samed), ext,
                    int(contig and samed and ext >= take)))
    return out


def main():
    workers = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    sweep.build_aux()
    by_tag = {}
    for r in csv.DictReader(open(f"{HERE}/q1served.tsv"), delimiter="\t"):
        by_tag.setdefault(r["tag"], []).append(r)
    print(f"cells={len(by_tag)} served="
          f"{sum(len(v) for v in by_tag.values())}", flush=True)
    with open(f"{HERE}/q1r0.tsv", "w") as fh:
        fh.write("tag\tm\ttake\tdist\tcontig\tsamedist\text_ge\tcand\n")
        with cf.ThreadPoolExecutor(max_workers=workers) as ex:
            for res in ex.map(one, sorted(by_tag.items())):
                for row in res:
                    fh.write("\t".join(str(x) for x in row) + "\n")
    print("WROTE q1r0.tsv", flush=True)


if __name__ == "__main__":
    main()
