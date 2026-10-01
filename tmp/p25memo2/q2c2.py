#!/usr/bin/env python3
"""q2c2: offset-flat (1x/slot) kill count over SPAN readers + text.

Per cell: distinct slots, live-first (live AND first-to-slot), live-nonfirst
(killed under 1x/slot). Usage: python3 q2c2.py <cellids.txt> <workers>.
"""
import concurrent.futures as cf
import os
import sys
import tempfile
import threading
import time

import sweep
import drill
import q2c

HERE = os.path.dirname(os.path.abspath(__file__))
_tls = threading.local()


def parse_flat(path):
    pend = {}
    seen = set()
    slots = set()
    lf = ln = 0

    def settle(key, rec):
        nonlocal lf, ln
        ins, nrd, fw = rec
        if nrd:
            if fw:
                lf += 1
            else:
                ln += 1

    with open(path) as f:
        for ln_ in f:
            c = ln_[0]
            if c == "S":
                _, t, s, cls, ins = ln_.split()
                key = (t, s)
                cls, ins = int(cls), int(ins)
                if key in pend:
                    settle(key, pend.pop(key))
                fw = key not in seen
                seen.add(key)
                slots.add(key)
                if cls == 8:
                    pend[key] = (ins, 0, fw)
            elif c == "R":
                _, t, s = ln_.split()
                key = (t, s)
                if key in pend:
                    ins, nrd, fw = pend[key]
                    pend[key] = (ins, nrd + 1, fw)
            elif c == "C":
                for key, rec in pend.items():
                    settle(key, rec)
                pend = {}
                seen = set()
    for key, rec in pend.items():
        settle(key, rec)
    return lf, ln, len(slots)


def one(tag):
    data, sel = q2c.cell_input(tag)
    d = tempfile.mkdtemp(prefix="q2c2-")
    prv = os.path.join(d, "p.tsv")
    sb, ob = sweep.run([sweep.PROBE, "enc", sel], data, timeout=300,
                       env={"LZMESH_PROV": prv})
    if sb != "ok":
        return (tag, "REFUSED", "-1", "-1", "-1")
    lf, ln, ns = parse_flat(prv)
    return (tag, "ok", str(lf), str(ln), str(ns))


def main():
    cells = [ln.strip() for ln in open(sys.argv[1]) if ln.strip()]
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    sweep.build_aux()
    t0 = time.time()
    done = 0
    with open(os.path.join(HERE, "q2c2.tsv"), "w") as fh:
        fh.write("tag\tst\tlivefirst\tlivenonfirst\tdistinctslots\n")
        with cf.ThreadPoolExecutor(max_workers=workers) as ex:
            for row in ex.map(one, cells):
                fh.write("\t".join(row) + "\n")
                done += 1
                if done % 200 == 0 or done == len(cells):
                    print(f"{done}/{len(cells)} {time.time()-t0:.0f}s",
                          flush=True)
    print(f"DONE {done} {time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
