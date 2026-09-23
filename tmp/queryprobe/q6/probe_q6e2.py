#!/usr/bin/env python3
"""probe_q6e2.py — (e) floor checks (5 decodes).

F1: e09 verify of E2 winner (LCG-u8 seed7 n62) — expect 63B =e05.
F2: n41 skewed-u2 k1/k2 e00 — sub-43B floor test (uniform n41 RAW).
F3: u8-random n61 e01/e05 seed7 — onset step (60 RAW / 62 HUF).
"""
import sys
import o6
from o6 import shape1, huf_combo, rt
from probe_q6b import lcg
from probe_q6e import skew

jobs = [("F1", "e09", lcg(62, 8, 7)),
        ("F2", "e00", skew(41, 1, 2)),
        ("F2", "e00", skew(41, 2, 2)),
        ("F3", "e01", lcg(61, 8, 7)),
        ("F3", "e05", lcg(61, 8, 7))]

log = open("res_q6e2.txt", "w")
try:
    for tag, sel, src in jobs:
        blob, p, ok, note = rt(src, sel)
        assert ok, (tag, sel, note)
        b0 = p["blocks"][0]
        cls = "RAW" if b0["tag"] == 0 else ("HUF" if huf_combo(p) else "C")
        log.write("%s %s n=%d %s len=%d %s huf=%s %s\n" % (
            tag, sel, len(src), cls, len(blob), shape1(p), huf_combo(p),
            note))
        log.flush()
        print(log.name, tag, sel, cls, len(blob), shape1(p), flush=True)
finally:
    log.close()
print("FINAL", o6.stats())
