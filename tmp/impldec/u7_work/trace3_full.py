#!/usr/bin/env python3
"""u7 Task2 TRACE step3: dump full lane bytes + T for R7R1-29, REV-8, acc-sig, R10-51B.
Find discriminant splitting R7R1-29 (accept) from REV8-sig3 (refuse)."""
import os, sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/impldec/u7_work")
from trace_r7r1 import walk_blocks, lane_parse, rd16  # noqa

CR = "/Users/mrowlinson/Projects/LZMESH-cleanroom/"
W = CR + "tmp/impldec/u7_work/"

def full(blob):
    w = walk_blocks(blob)
    blocks, end = w
    comp = [b for b in blocks if b[0] == "COMP"][0]
    _, pos, ds, bo, fo = comp
    blk = blob[pos:pos+fo+10]
    modes = rd16(blk, fo)
    cnt = [rd16(blk, fo+2+2*i) for i in range(4)]
    bs = blk[bo:fo]
    lanes, ib = lane_parse(bs)
    P = [bytes(bs[st:st+ln]) for st, ln in lanes]
    tags = [(p[0] & 3) if len(p) > 0 else None for p in P[1:]]
    nact = sum(1 for t in tags if t in (1, 2))
    tflag = 0
    for k in range(1, 8):
        if tags[k-1] != 0: continue
        if (P[k][0] & 4) != 0:
            tflag = 1
            break
    b = P[0]
    sig = (b[4] != 0 and b[4] % 2 == 0) and b[5] == 0 and b[6] != 0 and (b[6] & (b[6]-1)) == 0
    inkey = (b[0] == 0x09 and b[4] == 0x02 and b[6] == 0x00 and b[8] == 0x02
             and b[5] in (0x00, 0x04, 0x08))
    return {"ds": ds, "modes": modes, "cnt": cnt, "L0": b.hex(),
            "b8": b[8], "b9": b[9] if len(b) > 9 else None, "N": nact,
            "tags": tags, "T": tflag, "sig": sig, "inkey": inkey,
            "L1": P[1].hex(), "L2": P[2].hex(), "L3": P[3].hex(),
            "L4": P[4].hex(), "L5": P[5].hex(), "L6": P[6].hex(),
            "L7": P[7].hex()}

def show(name, blob):
    d = full(blob)
    print(f"{name} ds={d['ds']} N={d['N']} T={d['T']} sig={d['sig']} key={d['inkey']} "
          f"L0={d['L0']} tags={d['tags']}")
    print(f"    L1={d['L1']} L2={d['L2']} L3={d['L3']} L4={d['L4']} "
          f"L5={d['L5']} L6={d['L6']} L7={d['L7']}")

rows = []
for ln in open(CR + "tmp/fullbattery/round7/dec_triage.log"):
    p = ln.split()
    if len(p) >= 7 and p[1] == "0xe00" and p[2].startswith("n="):
        rows.append(p[0])

print("### R7R1-29")
for iid in rows:
    show(iid, open(W + f"r7r1/{iid}.bin", "rb").read())
print("### REV-8 51B (6)")
for fn in ["s01-n100-sparse-0xe00-m13.bin", "s02-n65-sparse-0xe00-m31.bin",
           "s04-n63-sparse-0xe00-m31.bin", "s07-n100-sparse-0xe00-m39.bin",
           "s09-n64-sparse-0xe00-m31.bin", "s15-n64-sparse-0xe00-m38.bin"]:
    show("REV8-" + fn, open(CR + "tmp/impldec/u6y_work/vec-rev8/" + fn, "rb").read())
