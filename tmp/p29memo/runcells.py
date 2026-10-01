#!/usr/bin/env python3
"""runcells: deterministic run/periodic crafted corpus for P29 (no deps)."""
import random

RUN_L = (4, 8, 12, 16, 24, 32, 48, 64, 96, 128, 192, 256, 384, 512,
         768, 1024, 1536, 2048, 4096)
RUN_B = (0x41, 0x00)
PER_D = (2, 3, 4, 5, 8, 16, 32, 64, 257)
PER_L = (32, 128, 512, 2048, 8192)
SELS = ("e09", "e05")


def rnd(n, seed):
    g = random.Random(seed)
    return bytes(g.randrange(256) for _ in range(n))


def cells():
    out = []
    # dist-1 runs x byte x ctx x sel
    for L in RUN_L:
        for b in RUN_B:
            run = bytes([b]) * L
            ctxs = [("pure", run + rnd(64, 1000 + L)),
                    ("emb", rnd(512, 2000 + L) + run + rnd(512, 3000 + L)),
                    ("pair", run + rnd(64, 4000 + L) + run + rnd(128, 5000 + L))]
            for ctx, data in ctxs:
                for sel in SELS:
                    out.append(("run1-L%d-b%02x-%s-%s" % (L, b, ctx, sel),
                                data, sel))
    # periodic dist>1 x ctx x sel
    for d in PER_D:
        pat = rnd(d, 7000 + d)
        for L in PER_L:
            per = (pat * (L // d + 1))[:L]
            ctxs = [("tail", per + rnd(256, 8000 + d * 31 + L)),
                    ("emb", rnd(512, 9000 + d * 31 + L) + per +
                     rnd(512, 9500 + d * 31 + L))]
            for ctx, data in ctxs:
                for sel in SELS:
                    out.append(("per-d%d-L%d-%s-%s" % (d, L, ctx, sel),
                                data, sel))
    return out


def run_interior_counts(data, thresholds):
    """{T: #positions i with src[i]==src[i-1] and runlen(i)>=T}."""
    n = len(data)
    if n == 0:
        return {t: 0 for t in thresholds}
    # run lengths via fwd scan
    counts = {t: 0 for t in thresholds}
    i = 1
    while i < n:
        if data[i] == data[i - 1]:
            lo = i - 1
            while i < n and data[i] == data[lo]:
                i += 1
            L = i - lo
            for t in thresholds:
                if L >= t:
                    counts[t] += L - 1  # strict interiors
        else:
            i += 1
    return counts


if __name__ == "__main__":
    cs = cells()
    print(len(cs), "cells")
