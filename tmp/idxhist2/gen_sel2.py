#!/usr/bin/env python3
"""gen_sel2.py — own compressible 1M per-sel plants (second plant style).
Mix: periodic base + alpha patches + planted matches. Deterministic.
Out: sel1M_C/ sel1M_D/ (C=FamA-style, D=FamB-style second family)."""
import os, random
OUT = os.path.dirname(os.path.abspath(__file__))
for d in ("sel1M_C", "sel1M_D"):
    os.makedirs(os.path.join(OUT, d), exist_ok=True)

def mk(seed, period, alpha_sz):
    r = random.Random(seed)
    n = 1048576
    pat = bytes(r.randrange(256) for _ in range(period))
    b = bytearray((pat * ((n // period) + 1))[:n])
    # alpha patches: overwrite 8 regions with small-alphabet random
    vals = random.Random(seed + 1).sample(range(256), alpha_sz)
    for k in range(8):
        off = 50000 + k * 110000
        for i in range(20000):
            b[off + i] = r.choice(vals)
    # planted matches (in-bounds only)
    for p, D, L in ((8000, 12000, 3000), (300000, 90000, 5000), (500000, 300000, 8000)):
        assert p + D + L < n, (p, D, L, n)
        b[p+D:p+D+L] = b[p:p+L]
    assert len(b) == n
    return bytes(b)

for sel in (0xE00, 0xE01, 0xE05, 0xE09):
    open(os.path.join(OUT, "sel1M_C", f"sel_{sel:X}.bin"), "wb").write(mk(sel, 64, 16))
    open(os.path.join(OUT, "sel1M_D", f"sel_{sel:X}.bin"), "wb").write(mk(sel + 9000, 32, 4))
print("selC/D done")
