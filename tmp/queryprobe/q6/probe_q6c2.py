#!/usr/bin/env python3
"""probe_q6c2.py — (c) follow-ups + (b) gap-fill.

D1: u14 n=70..90 re-run (determinism of 75..78 HUF island + 79..81 hole).
D2: edge-zone fine sweeps for Q4a u in {3,4,6,7,10,11,26} (+/-12).
D3 (C2b): core ucycle(8,60) + trail cycling CORE values (i%8), R=0..16,
    e05 — k-mechanism test for the Q4b-D2 R6/litc14 flip.
D4: T3 (u256 random) HUF-onset hunt: n in 400/600/800/1200, 3 sels.
D5: (b) gap-fill RAW->HUF windows (T1 105..113 x3; T2 73..74 x3;
    T4e01 73..83; T4e05/e09 105..109).
Resumable via res_q6c2.txt ROW lines.
"""
import sys
import o6
from o6 import shape1, huf_combo, rt, ucycle
from probe_q6b import gen

RES = "res_q6c2.txt"
Q4A_EDGE = {3: 50, 4: 50, 6: 58, 7: 59, 10: 73, 11: 74, 26: 107}


def done_keys():
    done = set()
    try:
        with open(RES) as f:
            for line in f:
                if line.startswith("ROW"):
                    p = line.split()
                    done.add((p[1], p[2], p[3]))
    except FileNotFoundError:
        pass
    return done


def row(log, tag, key, sel, src):
    blob, p, ok, note = rt(src, sel)
    assert ok, (tag, key, note)
    b0 = p["blocks"][0]
    cls = "RAW" if b0["tag"] == 0 else ("HUF" if huf_combo(p) else "COMP")
    log.write("ROW %s %s %s n=%d %s len=%d %s huf=%s\n" % (
        tag, key, sel, len(src), cls, len(blob), shape1(p), huf_combo(p)))
    log.flush()


def main():
    done = done_keys()
    log = open(RES, "a")
    try:
        for n in range(70, 91):
            k = ("D1", "u14n%d" % n, "e00")
            if k not in done:
                row(log, *k[:2], "e00", ucycle(14, n))
        print("D1 done", o6.stats(), flush=True)
        for u, e in Q4A_EDGE.items():
            for n in range(e - 12, e + 13):
                k = ("D2", "u%dn%d" % (u, n), "e00")
                if k not in done:
                    row(log, *k[:2], "e00", ucycle(u, n))
            print("D2 u=%d done" % u, o6.stats(), flush=True)
        for R in range(0, 17):
            k = ("D3", "R%d" % R, "e05")
            if k not in done:
                src = ucycle(8, 60) + bytes(i % 8 for i in range(R))
                row(log, *k[:2], "e05", src)
        print("D3 done", o6.stats(), flush=True)
        for sel in ("e01", "e05", "e09"):
            for n in (400, 600, 800, 1200):
                for tex in ("T3s7",):
                    k = ("D4", "%sn%d" % (tex, n), sel)
                    if k not in done:
                        row(log, *k[:2], sel, gen(tex, n))
        print("D4 done", o6.stats(), flush=True)
        jobs = []
        for sel in ("e01", "e05", "e09"):
            for n in range(105, 114):
                jobs.append(("D5", "T1s7n%d" % n, sel, "T1s7", n))
            for n in (73, 74):
                jobs.append(("D5", "T2n%d" % n, sel, "T2", n))
        for n in range(73, 84):
            jobs.append(("D5", "T4n%d" % n, "e01", "T4", n))
        for sel in ("e05", "e09"):
            for n in range(105, 110):
                jobs.append(("D5", "T4n%d" % n, sel, "T4", n))
        for tag, key, sel, tex, n in jobs:
            if (tag, key, sel) not in done:
                row(log, tag, key, sel, gen(tex, n))
        print("D5 done", o6.stats(), flush=True)
    finally:
        log.close()
    print("FINAL", o6.stats())


if __name__ == "__main__":
    sys.exit(main())
