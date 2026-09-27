#!/usr/bin/env python3
"""m1y y3x_duel: e09finder-1 no-cover pair KO arms + takes traces (s07small + s13)."""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m1y_common import *

def bed(cell, oQ, od, pQ, pd):
    t0 = time.time()
    d = load_vec(cell)
    So, Sp = oQ - od, pQ - pd
    ot, _ = mb_takes(enc(OP, d)); bt, _ = mb_takes(enc(PB, d))
    print(f"== {cell} oQ={oQ} d={od} S={So} | pQ={pQ} d={pd} S={Sp} ({time.time()-t0:.1f}s load+enc)")
    print(f"o@oQ={has_take(ot,oQ)} o@pQ={has_take(ot,pQ)} b@oQ={has_take(bt,oQ)} b@pQ={has_take(bt,pQ)}")
    print(f"atlas-oQ={atlas(d,oQ)[:3]} atlas-pQ={atlas(d,pQ)[:3]}")
    print("o-trace:"); show(ot, oQ-30, pQ+10)
    print("p-trace:"); show(bt, oQ-30, pQ+10)
    for tag, cli, tt, Q, S in (("o", OP, ot, oQ, So), ("o@prival", OP, ot, pQ, Sp),
                               ("p", PB, bt, pQ, Sp), ("p@orival", PB, bt, oQ, So)):
        pass
    # KO@S_o: kill o-take? reveal p-take in oracle? | KO@S_p: kill p-take? reveal o-shape in port?
    for v in ko_vals(d, So)[:2]:
        dx = bytearray(d); dx[So] = v; ddx = bytes(dx)
        oo = enc(OP, ddx); pp = enc(PB, ddx)
        ott, _ = mb_takes(oo); btt, _ = mb_takes(pp)
        print(f"KO@So{So}={v:#04x}: o@oQ={has_take(ott,oQ)} o@pQ={has_take(ott,pQ)} "
              f"b@oQ={has_take(btt,oQ)} b@pQ={has_take(btt,pQ)}")
    for v in ko_vals(d, Sp)[:2]:
        dx = bytearray(d); dx[Sp] = v; ddx = bytes(dx)
        oo = enc(OP, ddx); pp = enc(PB, ddx)
        ott, _ = mb_takes(oo); btt, _ = mb_takes(pp)
        print(f"KO@Sp{Sp}={v:#04x}: o@oQ={has_take(ott,oQ)} o@pQ={has_take(ott,pQ)} "
              f"b@oQ={has_take(btt,oQ)} b@pQ={has_take(btt,pQ)}")

bed("s07-n4095-alphabet-0xe09.bin", 346, 77, 347, 109)
bed("s13-n65535-alphabet-0xe09.bin", 1881, 226, 1884, 1058)
