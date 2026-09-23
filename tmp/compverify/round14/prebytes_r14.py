#!/usr/bin/env python3
"""R14: byte-verify PRE==POST on all 1172 sweep non-flips (frozen bytes proof).
Rebuilds sweep corpus identically to r12cd_r14.py, loads flips from jsonl,
compares PRE vs POST bytes on every non-flip. Appends PREBYTES line."""
import json, os, subprocess

PRE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compverify/round13/bin-freeze/port_cli"
POST = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compverify/round14/bin-freeze/port_cli"
OUT = os.path.dirname(os.path.abspath(__file__))
X, Y, A, B, C = 0x58, 0x59, 0x41, 0x42, 0x43

def run_cli(cli, op, sel, data, timeout=60):
    p = subprocess.run([cli, op, sel], input=data, capture_output=True, timeout=timeout)
    return p.returncode, p.stdout

def gap(k, start=X):
    return bytes([start if i % 2 == 0 else (Y if start == X else X) for i in range(k)])

rows = [json.loads(l) for l in open(os.path.join(OUT, "r12cd_r14.jsonl")) if '"sweep"' in l]
flip_ids = {r["id"] for r in rows if r["flip"]}
assert len(rows) == 1172 and len(flip_ids) == 185, (len(rows), len(flip_ids))

cells = []
for L in range(0, 7):
    for G in range(0, 6):
        for r0 in (3, 10, 12, 20):
            for rlast in (8, 9, 10, 12):
                cells.append((f"2L-L{L}-G{G}-r{r0}-l{rlast}",
                              gap(L) + bytes([A]) * r0 + gap(G) + bytes([B]) * rlast))
for L in range(0, 5):
    for G1 in range(0, 5):
        for G2 in range(0, 5):
            for rlast in (8, 9, 10, 12):
                cells.append((f"3L-L{L}-G{G1}-G{G2}-l{rlast}",
                              gap(L) + bytes([A]) * 10 + gap(G1) + bytes([C]) * 10
                              + gap(G2) + bytes([B]) * rlast))
assert len(cells) == 1172
nonflip = [(i, d) for i, d in cells if i not in flip_ids]
assert len(nonflip) == 987

eq = 0
bad = []
for cid, data in nonflip:
    prc, pre = run_cli(PRE, "enc", "e05", data)
    qrc, post = run_cli(POST, "enc", "e05", data)
    if prc == 0 and qrc == 0 and pre == post:
        eq += 1
    else:
        bad.append(cid)
line = f"PREBYTES nonflip_bytes_eq={eq}/{len(nonflip)}"
print(line)
if bad:
    print("BAD:" + ",".join(bad[:20]))
with open(os.path.join(OUT, "R12CD-R14.txt"), "a") as f:
    f.write(line + "\n")
    for cid in bad[:20]:
        f.write(f"PREBYTES-BAD {cid}\n")
