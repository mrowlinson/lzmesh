#!/usr/bin/env python3
"""probe_q6c.py — (c) litc-threshold sweep at fixed u.

C1: e00 fine n-sweep (=litc, L0) u in {2,5,8,14}, n=8..100 step 1.
    Exact onset curve + sharpness/monotonicity check.
C2: e05 D2-family repro+extend: core ucycle(8,60) + R distinct trail
    bytes, R=0..16. Q4b pin: R5/litc13 RAW -> R6/litc14 HUF.
Resumable via res_q6c.txt.
"""
import sys
import o6
from o6 import shape1, huf_combo, rt, ucycle

RES = "res_q6c.txt"


def done_keys():
    done = set()
    try:
        with open(RES) as f:
            for line in f:
                if line.startswith("ROW"):
                    p = line.split()
                    done.add((p[1], p[2]))
    except FileNotFoundError:
        pass
    return done


def main():
    done = done_keys()
    log = open(RES, "a")
    try:
        for u in (2, 5, 8, 14):
            for n in range(8, 101):
                if ("C1u%d" % u, str(n)) in done:
                    continue
                src = ucycle(u, n)
                blob, p, ok, note = rt(src, "e00")
                assert ok, (u, n, note)
                b0 = p["blocks"][0]
                cls = "RAW" if b0["tag"] == 0 else (
                    "HUF" if huf_combo(p) else "COMP")
                log.write("ROW C1u%d %d %s len=%d %s huf=%s\n" % (
                    u, n, cls, len(blob), shape1(p), huf_combo(p)))
            log.flush()
            print("done C1 u=%d" % u, o6.stats(), flush=True)
        for R in range(0, 17):
            if ("C2", str(R)) in done:
                continue
            core = ucycle(8, 60)
            trail = bytes(8 + i for i in range(R))
            src = core + trail
            blob, p, ok, note = rt(src, "e05")
            assert ok, (R, note)
            b0 = p["blocks"][0]
            cls = "RAW" if b0["tag"] == 0 else (
                "HUF" if huf_combo(p) else "COMP")
            log.write("ROW C2 %d n=%d %s len=%d %s huf=%s %s\n" % (
                R, len(src), cls, len(blob), shape1(p), huf_combo(p), note))
            log.flush()
        print("done C2", o6.stats(), flush=True)
    finally:
        log.close()
    print("FINAL", o6.stats())


if __name__ == "__main__":
    sys.exit(main())
