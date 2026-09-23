#!/usr/bin/env python3
"""probe_q6a.py — (a) per-u RAW/COMP/HUF onset at e01/e05/e09.

Texture: ucycle(u,n,base=0) — byte-identical to Q4a at e00 (o6 smoke).
Per (sel,u): coarse n-sweep 8..608 step 20, bisect RAW->COMP edge and
first-HUF edge, extend to 4000 if no HUF in range. Every emission RT-verified.
Resumable: res_q6a.txt appended per cell; skips done cells on re-run.
"""
import sys
import o6
from o6 import enc, parse, huf_combo, shape1, rt, ucycle

RES = "res_q6a.txt"
USELS = ["e01", "e05", "e09"]
US = [1, 2, 4, 6, 8, 11, 14, 26]


def done_cells():
    done = set()
    try:
        with open(RES) as f:
            for line in f:
                if line.startswith("CELL"):
                    p = line.split()
                    done.add((p[1], int(p[2])))
    except FileNotFoundError:
        pass
    return done


def emit(sel, u, n):
    src = ucycle(u, n)
    blob, p, ok, note = rt(src, sel)
    return src, blob, p, ok, note


def cls_of(p):
    if p is None or p["walk_err"]:
        return "ERR"
    b = p["blocks"][0]
    if b["tag"] == 0x00:
        return "RAW"
    h = huf_combo(p)
    return "HUF" if h else "COMP"


def bisect(sel, u, lo, hi, pred):
    """pred(n) False at lo, True at hi; return first True n. ~5 probes."""
    while hi - lo > 1:
        mid = (lo + hi) // 2
        _, _, p, ok, _ = emit(sel, u, mid)
        assert ok, (sel, u, mid)
        if pred(p):
            hi = mid
        else:
            lo = mid
    return hi


def run_cell(sel, u, log):
    coarse = list(range(8, 609, 20))
    rec = {}
    for n in coarse:
        _, blob, p, ok, note = emit(sel, u, n)
        assert ok, (sel, u, n, note)
        rec[n] = (cls_of(p), len(blob), shape1(p), huf_combo(p))
    # RAW->COMP edge
    last_raw, first_comp = None, None
    for n in coarse:
        if rec[n][0] == "RAW":
            last_raw = n
        elif first_comp is None and last_raw is not None:
            first_comp = n
            break
    if last_raw is not None and first_comp is not None and first_comp - last_raw > 1:
        e = bisect(sel, u, last_raw, first_comp,
                   lambda p: cls_of(p) != "RAW")
        _, blob, p, ok, _ = emit(sel, u, e - 1)
        assert ok
        _, blob2, p2, ok2, _ = emit(sel, u, e)
        assert ok2
        last_raw, first_comp = e - 1, e
        rec[e - 1] = (cls_of(p), len(blob), shape1(p), huf_combo(p))
        rec[e] = (cls_of(p2), len(blob2), shape1(p2), huf_combo(p2))
    # first-HUF edge
    hufs = [n for n in coarse if rec[n][0] == "HUF"]
    first_huf = None
    if hufs:
        first_huf = hufs[0]
        # bisect vs previous coarse point if gap
        idx = coarse.index(first_huf)
        if idx > 0:
            prev = coarse[idx - 1]
            if rec[prev][0] != "HUF" and first_huf - prev > 1:
                e = bisect(sel, u, prev, first_huf,
                           lambda p: cls_of(p) == "HUF")
                first_huf = e
                _, blob, p, ok, _ = emit(sel, u, e)
                assert ok
                rec[e] = ("HUF", len(blob), shape1(p), huf_combo(p))
    else:
        # extend: 800,1200,2000,4000
        for n in (800, 1200, 2000, 4000):
            _, blob, p, ok, _ = emit(sel, u, n)
            assert ok
            rec[n] = (cls_of(p), len(blob), shape1(p), huf_combo(p))
            if rec[n][0] == "HUF":
                first_huf = -n  # seen only in extension (unbisected)
                break
    # litc at first-HUF (re-derive from stored shape parse)
    line = ["CELL %s %d" % (sel, u)]
    line.append("lastRAW=%s" % (("%d/%dB" % (last_raw, rec[last_raw][1])
                                 if last_raw is not None else "none")))
    if first_comp is not None:
        line.append("firstCOMP=%d/%dB[%s]" % (first_comp, rec[first_comp][1],
                                             rec[first_comp][2]))
    else:
        line.append("firstCOMP=none<=608")
    if first_huf is not None and first_huf > 0:
        line.append("firstHUF=%d/%dB[%s|huf=%s]" % (
            first_huf, rec[first_huf][1], rec[first_huf][2],
            rec[first_huf][3]))
    elif first_huf is not None:
        line.append("firstHUF=EXT%d(unbisected)[%s|huf=%s]" % (
            -first_huf, rec[-first_huf][2], rec[-first_huf][3]))
    else:
        line.append("firstHUF=none<=4000")
    # coarse trail (n:cls/litc-hint) compact
    trail = " ".join("%d:%s" % (n, rec[n][0][0]) for n in coarse)
    line.append("trail=" + trail)
    log.write(" ".join(line) + "\n")
    log.flush()
    # detail lines for edge cells
    for n in (last_raw, first_comp, first_huf if first_huf and first_huf > 0 else None):
        if n is not None and n in rec:
            _, blob, p, ok, _ = emit(sel, u, n)
            log.write("  EDGE %s %d n=%d %s huf=%s ok=%s\n" % (
                sel, u, n, shape1(p), huf_combo(p), ok))
    log.flush()
    return first_huf


def main():
    done = done_cells()
    log = open(RES, "a")
    try:
        # e00 parity pins (Q4a u8: RAW65 / HUF66)
        for n in (65, 66):
            _, blob, p, ok, note = emit("e00", 8, n)
            log.write("PARITY e00 u8 n=%d len=%d %s huf=%s %s\n" % (
                n, len(blob), shape1(p), huf_combo(p), note))
        log.flush()
        for sel in USELS:
            for u in US:
                if (sel, u) in done:
                    print("skip", sel, u, flush=True)
                    continue
                print("cell", sel, u, o6.stats(), flush=True)
                run_cell(sel, u, log)
                print("done", sel, u, o6.stats(), flush=True)
    finally:
        log.close()
    print("FINAL", o6.stats())


if __name__ == "__main__":
    sys.exit(main())
