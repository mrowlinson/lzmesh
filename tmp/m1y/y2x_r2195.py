#!/usr/bin/env python3
"""m1y y2x_r2195: root3 @2195/2196 adjacent-duel triage (base input)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m1y_common import *

d = load_vec("s07-n4095-alphabet-0xe09.bin")
ot, _ = mb_takes(enc(OP, d)); bt, _ = mb_takes(enc(PB, d))
om = {t[0]: t for t in ot}; pm = {t[0]: t for t in bt}
for M in (2195, 2196, 2201):
    print(f"M={M} o={om[M][:4] if M in om else None} p={pm[M][:4] if M in pm else None}")
print("atlas2195:", atlas(d, 2195)[:4])
print("atlas2196:", atlas(d, 2196)[:4])

# KO causal: does each side's take die under KO@Q / KO@S?
tests = [("o@2196", OP, 2196, 2196-289, True), ("p@2195", PB, 2195, 2195-672, False)]
for tag, cli, Q, S, is_o in tests:
    base_t = has_take(ot if is_o else bt, Q)
    print(f"{tag} base={base_t[:4] if base_t else None} S={S}")
    for pos, nm in ((Q, "Q"), (S, "S")):
        kills = 0; tot = 0
        for v in ko_vals(d, pos)[:3]:
            dx = bytearray(d); dx[pos] = v
            tt, _ = mb_takes(enc(cli, bytes(dx)))
            tot += 1
            if not has_take(tt, Q, S=S):
                kills += 1
        print(f"  KO@{nm}{pos}: kill {kills}/{tot}")
# cross-visibility: does oracle take @2195 under KO@2196-rival? does port take @2196?
for v in ko_vals(d, 2196)[:2]:
    dx = bytearray(d); dx[2196] = v
    tt, _ = mb_takes(enc(OP, bytes(dx)))
    print(f"o KO@2196={v:#04x}: o@2195={has_take(tt,2195)} o@2196={has_take(tt,2196)}")
for v in ko_vals(d, 2195)[:2]:
    dx = bytearray(d); dx[2195] = v
    tt, _ = mb_takes(enc(PB, bytes(dx)))
    print(f"p KO@2195={v:#04x}: p@2195={has_take(tt,2195)} p@2196={has_take(tt,2196)}")
