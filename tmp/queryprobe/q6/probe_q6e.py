#!/usr/bin/env python3
"""probe_q6e.py — (e) smallest byte-size ACCEPTED Huffman emission.

E1: e00 skewed-u2/u3 (majority A + k spread minority bytes),
    n=20..50 step 2, k=1..4 (u2) / k=2..4 (u3).
E2: e01/e05 low-u random (LCG mod 8/12, seeds 7/99), n=44..80 step 2.
Resumable via res_q6e.txt. Every emission RT-verified.
"""
import sys
import o6
from o6 import shape1, huf_combo, rt
from probe_q6b import lcg

RES = "res_q6e.txt"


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


def skew(n, k, ku):
    """A-majority + k minority bytes spread evenly; ku=2 (B) or 3 (B/C)."""
    b = bytearray(b"A" * n)
    step = n / k
    for j in range(k):
        pos = int((j + 0.5) * step)
        b[pos] = 0x42 + (j % (ku - 1)) if ku > 2 else 0x42
    return bytes(b)


def main():
    done = done_keys()
    log = open(RES, "a")
    try:
        for ku in (2, 3):
            for n in range(20, 51, 2):
                for k in (range(1, 5) if ku == 2 else range(2, 5)):
                    key = "u%dn%dk%d" % (ku, n, k)
                    if ("E1", key) in done:
                        continue
                    src = skew(n, k, ku)
                    blob, p, ok, note = rt(src, "e00")
                    assert ok, (key, note)
                    b0 = p["blocks"][0]
                    cls = ("RAW" if b0["tag"] == 0 else
                           ("HUF" if huf_combo(p) else "COMP"))
                    log.write("ROW E1 %s n=%d %s len=%d %s huf=%s\n" % (
                        key, n, cls, len(blob), shape1(p), huf_combo(p)))
            log.flush()
            print("E1 ku=%d done" % ku, o6.stats(), flush=True)
        for sel in ("e01", "e05"):
            for u in (8, 12):
                for seed in (7, 99):
                    for n in range(44, 81, 2):
                        key = "%su%ds%dn%d" % (sel, u, seed, n)
                        if ("E2", key) in done:
                            continue
                        src = lcg(n, u, seed)
                        blob, p, ok, note = rt(src, sel)
                        assert ok, (key, note)
                        b0 = p["blocks"][0]
                        cls = ("RAW" if b0["tag"] == 0 else
                               ("HUF" if huf_combo(p) else "COMP"))
                        log.write("ROW E2 %s n=%d %s len=%d %s huf=%s\n" % (
                            key, n, cls, len(blob), shape1(p), huf_combo(p)))
            log.flush()
            print("E2", sel, "done", o6.stats(), flush=True)
    finally:
        log.close()
    print("FINAL", o6.stats())


if __name__ == "__main__":
    sys.exit(main())
