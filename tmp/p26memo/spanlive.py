#!/usr/bin/env python3
"""spanlive: per-table/leg SPAN liveness over 1070 readers + text anchor.

Per cell (PROV S/R/W parse, cls 8): live8 stores by table (small/big),
W-win cls8 by leg (1=h1big 2=h2big 3=h3small). Gates probe==cli IDENT.
Usage: python3 spanlive.py <cellids.txt> <workers>; `text256k-e09` = anchor.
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
WT = sweep.WT
CORPUS = os.path.join(WT, "port", "bench", "corpus")
PROBE = os.path.join(HERE, "p26probe")
_tls = threading.local()


def wdir():
    d = getattr(_tls, "d", None)
    if d is None:
        d = tempfile.mkdtemp(prefix="spanlive-")
        _tls.d = d
    return d


def cell_input(tag):
    if tag == "text256k-e09":
        return open(os.path.join(CORPUS, "text-256k.bin"), "rb").read(), "e09"
    return drill.cell_input(tag)


def parse(path):
    pend = {}
    liveS = liveB = 0
    wleg = [0, 0, 0, 0]
    w8 = 0
    tot8 = 0

    def settle(key, rec):
        nonlocal liveS, liveB
        cls, ins, nrd = rec
        if cls == 8 and nrd:
            if key[0] == "0":
                liveS += 1
            else:
                liveB += 1

    with open(path) as f:
        for ln in f:
            c = ln[0]
            if c == "S":
                _, t, s, cls, ins = ln.split()
                key = (t, s)
                if key in pend:
                    settle(key, pend.pop(key))
                cls = int(cls)
                if cls == 8:
                    pend[key] = (cls, int(ins), 0)
                    tot8 += 1
                else:
                    # non-8 store still displaces pending 8 value
                    pend[key] = (cls, int(ins), 0)
            elif c == "R":
                _, t, s = ln.split()
                key = (t, s)
                if key in pend:
                    cls, ins, nrd = pend[key]
                    pend[key] = (cls, ins, nrd + 1)
            elif c == "W":
                g = ln.split()
                leg, cls = int(g[2]), int(g[3])
                if cls == 8 and leg < 4:
                    wleg[leg] += 1
                    w8 += 1
            elif c == "C":
                for key, rec in pend.items():
                    settle(key, rec)
                pend = {}
    for key, rec in pend.items():
        settle(key, rec)
    return liveS, liveB, tot8, w8, wleg[1], wleg[2], wleg[3]


def one(tag):
    data, sel = cell_input(tag)
    d = wdir()
    prv = os.path.join(d, "p.tsv")
    try:
        os.remove(prv)
    except OSError:
        pass
    sa, oa = sweep.run([sweep.CLI, "enc", sel], data, timeout=300)
    sb, ob = sweep.run([PROBE, "enc", sel], data, timeout=300,
                       env={"LZMESH_PROV": prv})
    if not (sa == "ok" and sb == "ok"):
        return (tag, f"{sa}/{sb}", "-1", "-1", "-1", "-1", "-1", "-1", "-1")
    ident = "IDENT" if oa == ob else "SPLIT"
    liveS, liveB, tot8, w8, w1, w2, w3 = parse(prv)
    return (tag, ident, str(liveS), str(liveB), str(tot8), str(w8),
            str(w1), str(w2), str(w3))


def main():
    cells = [ln.strip() for ln in open(sys.argv[1]) if ln.strip()]
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    sweep.build_aux()
    t0 = time.time()
    done = 0
    with open(os.path.join(HERE, "spanlive.tsv"), "w") as fh:
        fh.write("tag\tident\tlive8small\tlive8big\ttot8\t"
                 "w8\tw8leg1\tw8leg2\tw8leg3\n")
        with cf.ThreadPoolExecutor(max_workers=workers) as ex:
            for row in ex.map(one, cells):
                fh.write("\t".join(row) + "\n")
                done += 1
                if done % 100 == 0 or done == len(cells):
                    print(f"{done}/{len(cells)} {time.time()-t0:.0f}s",
                          flush=True)
    print(f"DONE {done} {time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
