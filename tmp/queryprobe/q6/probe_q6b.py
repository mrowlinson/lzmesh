#!/usr/bin/env python3
"""probe_q6b.py — (b) minimal text-bearing ACCEPTED HUF shapes.

Minted in-q6 textures (deterministic, no corpus):
  T1 letters: LCG-random over [a-z ] (seed 7)
  T3 bytes:   LCG-random over 0..255 (seeds 7, 99)
  T2 words:   word-cycle sentence repeated (deterministic)
  T4 lorem:   lorem-ipsum paragraph repeated (deterministic)
Per (sel,tex): coarse n 8..264 step 16, bisect first-HUF, record bytes.
Resumable via res_q6b.txt CELL lines.
"""
import sys
import o6
from o6 import shape1, huf_combo, rt

RES = "res_q6b.txt"
SELS = ["e01", "e05", "e09"]


def lcg(n, mod, seed):
    x = seed & 0xFFFFFFFF
    out = bytearray()
    for _ in range(n):
        x = (1103515245 * x + 12345) & 0xFFFFFFFF
        out.append((x >> 16) % mod)
    return bytes(out)


LETTERS = b"abcdefghijklmnopqrstuvwxyz "
T2SENT = b"the quick brown fox jumps over the lazy dog. "
T4LOREM = (b"lorem ipsum dolor sit amet consectetur adipiscing elit sed do "
           b"eiusmod tempor incididunt ut labore et dolore magna aliqua. ")


def gen(tex, n):
    if tex == "T1s7":
        r = lcg(n, 27, 7)
        return bytes(LETTERS[b] for b in r)
    if tex == "T3s7":
        return lcg(n, 256, 7)
    if tex == "T3s99":
        return lcg(n, 256, 99)
    if tex == "T2":
        return (T2SENT * ((n // len(T2SENT)) + 1))[:n]
    if tex == "T4":
        return (T4LOREM * ((n // len(T4LOREM)) + 1))[:n]
    raise ValueError(tex)


TEXS = ["T1s7", "T3s7", "T3s99", "T2", "T4"]


def done_cells():
    done = set()
    try:
        with open(RES) as f:
            for line in f:
                if line.startswith("CELL"):
                    p = line.split()
                    done.add((p[1], p[2]))
    except FileNotFoundError:
        pass
    return done


def is_huf(sel, tex, n):
    src = gen(tex, n)
    blob, p, ok, note = rt(src, sel)
    assert ok, (sel, tex, n, note)
    return p, blob


def run_cell(sel, tex, log):
    coarse = list(range(8, 265, 16))
    rec = {}
    for n in coarse:
        p, blob = is_huf(sel, tex, n)
        b0 = p["blocks"][0]
        cls = "RAW" if b0["tag"] == 0 else ("HUF" if huf_combo(p) else "C")
        rec[n] = (cls, len(blob), shape1(p), huf_combo(p))
    hufs = [n for n in coarse if rec[n][0] == "HUF"]
    first = None
    if hufs:
        first = hufs[0]
        idx = coarse.index(first)
        if idx > 0 and rec[coarse[idx - 1]][0] != "HUF":
            lo, hi = coarse[idx - 1], first
            while hi - lo > 1:
                mid = (lo + hi) // 2
                p, blob = is_huf(sel, tex, mid)
                b0 = p["blocks"][0]
                isH = b0["tag"] == 1 and huf_combo(p) != ""
                if isH:
                    hi = mid
                else:
                    lo = mid
            first = hi
            p, blob = is_huf(sel, tex, first)
            rec[first] = ("HUF", len(blob), shape1(p), huf_combo(p))
    # last RAW + first COMP too
    raws = [n for n in coarse if rec[n][0] == "RAW"]
    comps = [n for n in coarse if rec[n][0] in ("C", "HUF")]
    out = ["CELL %s %s" % (sel, tex)]
    out.append("lastRAW=%s" % (max(raws) if raws else "none"))
    out.append("firstCOMP=%s" % (min(comps) if comps else "none"))
    if first is not None:
        out.append("firstHUF=%d/%dB[%s|huf=%s]" % (
            first, rec[first][1], rec[first][2], rec[first][3]))
    else:
        out.append("firstHUF=none<=264")
    out.append("trail=" + " ".join("%d:%s" % (n, rec[n][0]) for n in coarse))
    log.write(" ".join(out) + "\n")
    log.flush()
    print("done", sel, tex, "firstHUF=", first, o6.stats(), flush=True)


def main():
    done = done_cells()
    log = open(RES, "a")
    try:
        for sel in SELS:
            for tex in TEXS:
                if (sel, tex) in done:
                    print("skip", sel, tex, flush=True)
                    continue
                print("cell", sel, tex, o6.stats(), flush=True)
                run_cell(sel, tex, log)
    finally:
        log.close()
    print("FINAL", o6.stats())


if __name__ == "__main__":
    sys.exit(main())
