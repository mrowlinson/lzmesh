#!/usr/bin/env python3
"""asmcensus.py — R24-memo Q2 bed: per-function codegen census from -S.
Usage: asmcensus.py <file.s> <prefix-match...>
Splits on '; -- Begin function NAME' .. '.cfi_endproc'. Counts lines,
loads (ld*), stores (st*), cond-branches (b.cond/cbz/cbnz/tbz/tbnz).
Cold parts: NAME contains '.cold' tallied separately per root.
"""
import re
import sys

path = sys.argv[1]
wants = sys.argv[2:]
text = open(path).read().split("\n")

BR = re.compile(r"^\s+(b\.(eq|ne|hi|hs|lo|ls|gt|ge|lt|le|mi|pl|vs|vc)|cbz|cbnz|tbz|tbnz)\b")
LD = re.compile(r"^\s+ld[a-z0-9]*\b")
ST = re.compile(r"^\s+st[a-z0-9]*\b")

cur = None
body = []
fns = {}


def flush():
    if cur is None:
        return
    ld = sum(1 for L in body if LD.match(L))
    st = sum(1 for L in body if ST.match(L))
    br = sum(1 for L in body if BR.match(L))
    fns.setdefault(cur, []).append((len(body), ld, st, br))


for L in text:
    m = re.search(r"; -- Begin function (\S+)", L)
    if m:
        flush()
        cur = m.group(1)
        body = []
        continue
    if ".cfi_endproc" in L:
        flush()
        cur = None
        body = []
        continue
    if cur is not None:
        body.append(L)
flush()

for w in wants:
    mains = [(n, v) for n, vs in fns.items()
             for v in vs if n == w or n == "_" + w]
    colds = [(n, v) for n, vs in fns.items()
             for v in vs if n.startswith(w + ".cold")
             or n.startswith("_" + w + ".cold")]
    for n, (ln, ld, st, br) in mains:
        print("%s main lines=%d ld=%d st=%d cbr=%d" % (n, ln, ld, st, br))
    if colds:
        ln = sum(v[0] for _, v in colds)
        ld = sum(v[1] for _, v in colds)
        st = sum(v[2] for _, v in colds)
        br = sum(v[3] for _, v in colds)
        print("%s cold x%d lines=%d ld=%d st=%d cbr=%d"
              % (w, len(colds), ln, ld, st, br))
    if not mains and not colds:
        print("%s MISSING" % w)
