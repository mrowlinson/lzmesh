#!/usr/bin/env python3
"""q2b: flood-guard census over all e09 (bytes-gated, counts-only).

Usage: python3 q2b.py <cellids.txt> <workers> ; writes q2b.tsv + summary.
"""
import concurrent.futures as cf
import os
import sys
import tempfile
import threading
import time

import sweep
import drill

HERE = os.path.dirname(os.path.abspath(__file__))
PROBE = os.path.join(HERE, "q2bprobe")
_tls = threading.local()


def wdir():
    d = getattr(_tls, "d", None)
    if d is None:
        d = tempfile.mkdtemp(prefix="q2b-")
        _tls.d = d
    return d


def parse_g(path):
    try:
        for ln in open(path):
            g = ln.split()
            if g and g[0] == "g":
                return tuple(int(x) for x in g[1:5])
    except OSError:
        pass
    return (0, 0, 0, 0)


def one(tag):
    data, sel = drill.cell_input(tag)
    d = wdir()
    cnt = os.path.join(d, "c.tsv")
    try:
        os.remove(cnt)
    except OSError:
        pass
    sa, oa = sweep.run([sweep.CLI, "enc", sel], data, timeout=300)
    sb, ob = sweep.run([PROBE, "enc", sel], data, timeout=300,
                       env={"LZMESH_COUNT": cnt})
    ident = "NA"
    if sa == "ok" and sb == "ok":
        ident = "IDENT" if oa == ob else "SPLIT"
    elif sa == sb:
        ident = "BOTH-" + sa.upper()
    else:
        ident = f"cli-{sa}/probe-{sb}"
    g = parse_g(cnt)
    return (tag, ident, str(len(data))) + tuple(str(x) for x in g)


def main():
    cells = [ln.strip() for ln in open(sys.argv[1]) if ln.strip()]
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    sweep.build_aux()
    t0 = time.time()
    done = 0
    with open(os.path.join(HERE, "q2b.tsv"), "w") as fh:
        fh.write("tag\tident\tn\tgtot\tgpin\tgpeek\tgpinpeek\n")
        with cf.ThreadPoolExecutor(max_workers=workers) as ex:
            for row in ex.map(one, cells):
                fh.write("\t".join(row) + "\n")
                done += 1
                if done % 2000 == 0:
                    print(f"{done}/{len(cells)} {time.time()-t0:.0f}s",
                          flush=True)
    print(f"DONE {done} {time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
