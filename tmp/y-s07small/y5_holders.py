#!/usr/bin/env python3
"""y5: lift value-indep + cluster edges + holder lcp/role + narrow-arm check."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from y_common import *

d = load_vec("s07-n4095-alphabet-0xe09.bin")
Q, S = 1263, 1193
ob, bb, nb = enc(OP, d), enc(PB, d), enc(TC2, d)
ot, _ = mb_takes(ob); bt, _ = mb_takes(bb); nt, _ = mb_takes(nb)

def role_at(takes, pos):
    for (M, run, ml, dd, isn, slot, blk) in takes:
        if M - run <= pos < M:
            return f"lit-off{pos-(M-run)}/run{run}@takeM{M}"
        if M <= pos < M + ml:
            return f"match-off{pos-M}/len{ml}@takeM{M}d{dd}"
    return "tail-lit"

print("holder lcp(Q1263) + roles (o/b/n takes):")
for pos in (562, 563, 564, 565, 566, 809, 810, 811, 812, 813, 853, 854, 855,
            1187, 1188, 1189, 1190, 1191, 1193):
    print(f"  pos{pos}: lcp={lcp_at(d,pos,Q)} o[{role_at(ot,pos)}] b[{role_at(bt,pos)}]")

print("value-indep (base arm): pos -> {val: take@1263}:")
for pos in (563, 564, 565, 810, 811, 812, 854, 1188, 1189, 1190):
    row = []
    for v in ko_vals(d, pos, 3):
        dd = bytearray(d); dd[pos] = v
        pp = enc(PB, bytes(dd))
        btt, _ = mb_takes(pp)
        t = has_take(btt, Q)
        row.append(f"{v:#x}:{(t[0],t[1],t[2],t[3]) if t else None}")
    print(f"  KO@{pos}: " + " ".join(row))

print("narrow-arm lift check (same 10 + edges):")
for pos in (563, 564, 565, 810, 811, 812, 854, 1188, 1189, 1190):
    v = ko_vals(d, pos, 1)[0]
    dd = bytearray(d); dd[pos] = v
    nn = enc(TC2, bytes(dd))
    ntt, _ = mb_takes(nn)
    t = has_take(ntt, Q)
    print(f"  KO@{pos}: n-take@1263={(t[0],t[1],t[2],t[3]) if t else None}")

print("edge re-probe base arm (562/566/809/813/853/855/1187/1191), 2 vals:")
for pos in (562, 566, 809, 813, 853, 855, 1187, 1191):
    row = []
    for v in ko_vals(d, pos, 2):
        dd = bytearray(d); dd[pos] = v
        pp = enc(PB, bytes(dd))
        btt, _ = mb_takes(pp)
        t = has_take(btt, Q)
        row.append(f"{v:#x}:{(t[0],t[1],t[2],t[3]) if t else None}")
    print(f"  KO@{pos}: " + " ".join(row))
