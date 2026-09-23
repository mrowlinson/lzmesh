#!/usr/bin/env python3
"""R17 discovery: PRE vs POST enc-only differential over trailing-short
families (e05). Prints FLIP lines for tag/len diffs. Fast, no legs."""
import os, subprocess

PRE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compverify/round14/bin-freeze/port_cli"
POST = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compverify/round17/bin-freeze/port_cli"
A, B, C, D, X = 0x41, 0x42, 0x43, 0x44, 0x58


def enc(cli, data):
    p = subprocess.run([cli, "enc", "e05"], input=data, capture_output=True, timeout=60)
    if p.returncode != 0:
        return (f"exit-{p.returncode}", -1)
    t = {0x00: "RAW", 0x01: "COMP", 0xFF: "END"}.get(p.stdout[0], "UNK")
    return (t, len(p.stdout))


def fam(cells):
    out = []
    for cid, data in cells:
        pt, pl = enc(PRE, data)
        qt, ql = enc(POST, data)
        if (pt, pl) != (qt, ql):
            out.append(f"FLIP {cid} n={len(data)} pre={pt}/{pl} post={qt}/{ql}")
    return out


cells = []
for r0 in (12, 20, 32):
    for r1 in (10, 12, 20):
        for R in range(1, 10):
            cells.append((f"2r-{r0}-{r1}-R{R}", bytes([A]) * r0 + bytes([B]) * r1 + bytes([C]) * R))
for r0 in (12, 20):
    for G in (1, 2):
        for r1 in (10, 12):
            for R in range(1, 10):
                cells.append((f"gap-{r0}-G{G}-{r1}-R{R}", bytes([A]) * r0 + bytes([X]) * G + bytes([B]) * r1 + bytes([C]) * R))
for L in (1, 2):
    for r0 in (12, 20):
        for r1 in (10, 12):
            for R in range(1, 10):
                cells.append((f"lead{L}-{r0}-{r1}-R{R}", bytes([X]) * L + bytes([A]) * r0 + bytes([B]) * r1 + bytes([C]) * R))
for r1 in (10, 12):
    for R in range(1, 10):
        cells.append((f"3r-{r1}-R{R}", bytes([A]) * 10 + bytes([C]) * 10 + bytes([B]) * r1 + bytes([D]) * R))
for r0 in (32, 40, 100):
    for R in range(1, 10):
        cells.append((f"run{r0}-R{R}", bytes([A]) * r0 + bytes([B]) * R))
for r0 in (20, 32):
    for R in range(1, 10):
        cells.append((f"xyz-{r0}-R{R}", bytes([A]) * r0 + bytes([X, 0x59, 0x5A]) + bytes([B]) * 12 + bytes([C]) * R))

flips = fam(cells)
print(f"cells={len(cells)} flips={len(flips)}")
for f in flips:
    print(f)
