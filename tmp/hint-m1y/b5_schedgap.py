#!/usr/bin/env python3
"""M1Y b5: schedule-gap class signature - interior-take positions 0-TC-skip vs TC2 class."""
import sys
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/wt-m2tail-wavex/tmp/m2tail-x")
from mt import enc, mb_takes, split, firstdivs
OP = R + "/tmp/portrepo/oracle_probe"
TB = R + "/tmp/wt-y-divexp/port/port_cli"
FDIR = R + "/tmp/verify-x/m8-full/vectors/"
STOCK = {"LZMESH_WC_TC2N": "0"}

def blklims(b):
    lims = []; base = 0
    for row in split(b):
        if row[0] == "COMP":
            lims.append((base, base + row[3])); base += row[3]
        elif row[0] == "END": break
    return lims
def blkof(lims, M):
    for i, (a, z) in enumerate(lims):
        if a < M <= z or (i == 0 and M <= z): return i, M - a, z - a
    return -1, -1, -1

gap_cells = ["s05-n65537-alphabet", "s09-n262144-alphabet", "s14-n32768-alphabet", "s15-n262144-alphabet"]
tc2_cells = ["s03-n16384-alphabet", "s09-n16384-alphabet", "s11-n4097-alphabet", "s12-n65536-alphabet",
             "s13-n65535-alphabet", "s07-n65535-alphabet", "s04-n100000-alphabet", "s07-n4095-alphabet"]
print("== 0-TC-skip class: oracle interior takes (blk>=1, non-term) ==")
for inp in gap_cells:
    d = open(f"{FDIR}{inp}-0xe09.bin", "rb").read()
    ob = enc(OP, d, "e09"); ot, _ = mb_takes(ob)
    lims = blklims(ob)
    n = len(d)
    inter = [(M, run, ml, dd, blk) for (M, run, ml, dd, isn, slot, blk) in ot if blk >= 1 and M < n]
    print(f"{inp[:12]} n={n} blks={[(a,z) for a,z in lims]}")
    for (M, run, ml, dd, blk) in inter[:8]:
        i, rel, ds = blkof(lims, M)
        print(f"  take M={M} blk{i} rel={rel}/{ds} run={run} len={ml} d={dd} S={M-dd}")
print("== TC2 class: stock firstdiv Ms (block-relative) ==")
for inp in tc2_cells:
    d = open(f"{FDIR}{inp}-0xe09.bin", "rb").read()
    ob = enc(OP, d, "e09"); sb = enc(TB, d, "e09", STOCK)
    ot, _ = mb_takes(ob); st, _ = mb_takes(sb)
    lims = blklims(ob)
    fds = firstdivs(ot, st, n=3)
    row = []
    for i in fds:
        M = ot[i][0]
        bi, rel, ds = blkof(lims, M)
        row.append(f"#{i}:M={M}(blk{bi} rel={rel}/{ds},run={ot[i][1]},len={ot[i][2]},d={ot[i][3]})")
    print(f"{inp[:12]} " + " ".join(row))
print("done")
