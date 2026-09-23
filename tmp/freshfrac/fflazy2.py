#!/usr/bin/env python3
"""fflazy2.py — replacement cells: R1 disjoint (5,12,20,50); R2 rep2 vs long.
Local only."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from fflazy import analyze_cell, build_lazy

# R1: disjoint check: s1=p-20, s2=p+1-50; p=K+1+50+5=456; s1=436 s2=407;
# s2+12=419 <= s1=436 disjoint. Ls-1=4 accidental at s1+1=437 d=30 len4 taken (note).
for sel in ("0xE05", "0xE09"):
    o = analyze_cell(sel, 5, 12, 20, 50)
    print(f"R1 sel={sel} best_p={o['best_p']} best_q={o['best_q']} "
          f"verdict={o['verdict']} {o['detail']} enc={o['enc']}")
    if o.get("rows"):
        for r in o["rows"]:
            print(f"    tok{r['i']}={r['tok']:02x} new={r['new']} "
                  f"lr={r['lit_run']} ml={r['match_len']} "
                  f"lit@{r['lit_start']} mat@{r['match_start']}")

# R2: rep-2 (d1=1,Ls=2) vs fresh long (Ll=12,d2=50). Special build.
import subprocess
import ffparse as P
K = 400
FFENC = os.path.join(HERE, "ffenc")


def build_rep2(Ll=12, d2=50):
    p = K + 1 + d2 + 5
    s2 = p + 1 - d2
    n = p + 1 + Ll + 1 + 10
    a = bytearray(n)
    for i in range(K):
        a[i] = 0x41
    a[K] = 0x00
    for i in range(K + 1, p - 1):
        a[i] = 0x80 + ((i - (K + 1)) % 96)
    S2 = bytes(0x10 + i for i in range(Ll))
    for i in range(Ll):
        a[s2 + i] = S2[i]
        a[p + 1 + i] = S2[i]
    # run of 3 S2[0] ending at p+1 -> rep2 at p (d1=1)
    a[p - 1] = S2[0]
    a[p] = S2[0]
    # a[p+1] already S2[0]; a[p+2]=S2[1]!=S2[0] caps rep at 2
    a[p + 1 + Ll] = 0x01
    for i in range(10):
        a[p + 2 + Ll + i] = 0x42
    data = bytes(a)

    def lm(at, dd):
        L = 0
        while at + L < len(data) and data[at + L] == data[at - dd + L]:
            L += 1
        return L
    assert data[p + 2] != data[p + 1], "rep cap"
    assert data[p + 1 + Ll] != data[s2 + Ll], "long cap"
    bp = max((lm(p, dd), dd) for dd in range(1, min(p, 300) + 1))
    bq = max((lm(p + 1, dd), dd) for dd in range(1, min(p + 1, 300) + 1))
    return data, p, bp, bq


for sel in ("0xE05", "0xE09"):
    data, p, bp, bq = build_rep2()
    inp = os.path.join(HERE, "_r2.bin")
    lz = os.path.join(HERE, "_r2.lz")
    dec = os.path.join(HERE, "_r2.dec")
    open(inp, "wb").write(data)
    subprocess.run([FFENC, "auto", "enc", sel, inp, lz],
                   capture_output=True)
    enc = open(lz, "rb").read()
    subprocess.run([FFENC, "auto", "dec", sel, lz, dec, str(len(data))],
                   capture_output=True)
    rt = open(dec, "rb").read() == data
    blocks, epos, err = P.walk(enc)
    pb = P.parse_comp(enc, blocks[0])
    rows, info = P.replay_tokens(pb, 0)
    hit_p = [r for r in rows if r["match_start"] == p]
    hit_q = [r for r in rows if r["match_start"] == p + 1]
    lit_p = [r for r in rows if r["lit_start"] <= p <
             r["lit_start"] + r["lit_run"]]
    if hit_p and hit_p[0]["match_len"] == 2:
        v = f"TAKEN-rep2 tok{hit_p[0]['i']}={hit_p[0]['tok']:02x}"
    elif lit_p and hit_q:
        v = (f"DEFERRED-long tok{hit_q[0]['i']}={hit_q[0]['tok']:02x} "
             f"ml={hit_q[0]['match_len']}")
    else:
        v = f"OTHER hit_p={hit_p} hit_q={hit_q}"
    print(f"R2 sel={sel} p={p} best_p={bp} best_q={bq} enc={len(enc)} "
          f"rt={int(rt)} {v} toks={pb['streams']['tok'].hex(' ')}")
    for r in rows:
        print(f"    tok{r['i']}={r['tok']:02x} new={r['new']} rep={r['rep']} "
              f"lr={r['lit_run']} ml={r['match_len']} lit@{r['lit_start']} "
              f"mat@{r['match_start']}")
