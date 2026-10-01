#!/usr/bin/env python3
"""q2c: SPAN prize sizing (coverage vs offset-flat) over SPAN readers + text.

Per cell (PROV S/R parse, cls 8): live8/dead8 (current read-liveness),
cov-distinct (coverage-rule live), cov-dup (prize), flatdup (same-slot
same-value rewrites). Usage: python3 q2c.py <cellids.txt> <workers>.
`text256k-e09` tag = bench corpus anchor.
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
_tls = threading.local()


def wdir():
    d = getattr(_tls, "d", None)
    if d is None:
        d = tempfile.mkdtemp(prefix="q2c-")
        _tls.d = d
    return d


def cell_input(tag):
    if tag == "text256k-e09":
        return open(os.path.join(CORPUS, "text-256k.bin"), "rb").read(), "e09"
    return drill.cell_input(tag)


def parse_span(path):
    """cls-8: live/dead join + coverage distinct + flatdup + totals."""
    pend = {}
    live = dead = 0
    cov = set()
    tot = 0
    cur = {}
    flat = 0

    def settle(rec):
        nonlocal live, dead
        if rec[1]:
            live += 1
        else:
            dead += 1

    with open(path) as f:
        for ln in f:
            c = ln[0]
            if c == "S":
                _, t, s, cls, ins = ln.split()
                key = (t, s)
                cls, ins = int(cls), int(ins)
                if key in pend:
                    settle(pend.pop(key))
                if cls == 8:
                    pend[key] = (ins, 0)
                    tot += 1
                    cov.add(ins)
                    if cur.get(key) == ins:
                        flat += 1
                cur[key] = ins
            elif c == "R":
                _, t, s = ln.split()
                key = (t, s)
                if key in pend:
                    ins, nrd = pend[key]
                    pend[key] = (ins, nrd + 1)
            elif c == "C":
                for rec in pend.values():
                    settle(rec)
                pend = {}
                cur = {}
    for rec in pend.values():
        settle(rec)
    return live, dead, tot, len(cov), flat


def one(tag):
    data, sel = cell_input(tag)
    d = wdir()
    prv = os.path.join(d, "p.tsv")
    try:
        os.remove(prv)
    except OSError:
        pass
    sa, oa = sweep.run([sweep.CLI, "enc", sel], data, timeout=300)
    sb, ob = sweep.run([sweep.PROBE, "enc", sel], data, timeout=300,
                       env={"LZMESH_PROV": prv})
    ident = (sa == "ok" and sb == "ok" and oa == ob)
    if not (sa == "ok" and sb == "ok"):
        return (tag, f"{sa}/{sb}", "-1", "-1", "-1", "-1", "-1")
    live, dead, tot, distinct, flat = parse_span(prv)
    return (tag, "IDENT" if ident else "SPLIT", str(live), str(dead),
            str(tot), str(distinct), str(flat))


def main():
    cells = [ln.strip() for ln in open(sys.argv[1]) if ln.strip()]
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    sweep.build_aux()
    t0 = time.time()
    done = 0
    with open(os.path.join(HERE, "q2c.tsv"), "w") as fh:
        fh.write("tag\tident\tlive8\tdead8\ttot8\tcovlive\tflatdup\n")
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
