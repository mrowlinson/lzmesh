#!/usr/bin/env python3
"""y6: behavior-only fix arms — KO-lift@563 + TR-L5: do tail divs collapse?"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from y_common import *

d = load_vec("s07-n4095-alphabet-0xe09.bin")
Q, S = 1263, 1193

def report(tag, dx):
    oo, pp, nn = enc(OP, dx), enc(PB, dx), enc(TC2, dx)
    ott, _ = mb_takes(oo); btt, _ = mb_takes(pp); ntt, _ = mb_takes(nn)
    for nm, t in (("o", ott), ("b", btt), ("n", ntt)):
        print(f"{tag} {nm}: len={[len(oo),len(pp),len(nn)][('o','b','n').index(nm)]} "
              f"ntakes={len(t)} take@1263={has_take(t,Q)}")
    print(f"{tag} o-vs-b: ndiv={ndivs(ott,btt)} fd={firstdivs(ott,btt,10)}")
    print(f"{tag} o-vs-n: ndiv={ndivs(ott,ntt)} fd={firstdivs(ott,ntt,10)}")

report("BASE", d)
dd = bytearray(d); dd[563] = 0x00
report("KO563", bytes(dd))
dd = bytearray(d)
for k in range(3, 5):
    dd[S+k] = dd[Q+k]
report("TRL5", bytes(dd))
