#!/usr/bin/env python3
"""R18: grid fire-matrix (prefix x R @e05) + PINSEL audit + e01 freeze."""
import sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from rig import enc, dec, runs, parse_comp

SELS = ["e01", "e05", "e09"]
X, Y, Z, W, V, A, B = "X", "Y", "Z", "W", "V", "A", "B"
PFX = {"RUN22": [(A,22)], "N24": [(A,12),(B,12)], "A30": [(A,30)],
       "B35RUN": [(B,35)]}
def trailR(R):
    out, left, i = [], R, 0
    cyc = [Y, Z, W, V, X]
    while left > 0:
        r = 1 if R <= 9 else (2 if left >= 2 else 1)
        out.append((cyc[i % 5], r)); left -= r; i += 1
    return out

print("fire-matrix @e05 (C=size/R=RAW):")
print("R:      " + " ".join(f"{R:>6}" for R in range(1, 13)))
pinsel_ok = pinsel_n = 0
for pname, pspec in PFX.items():
    row = []
    for R in range(1, 13):
        data = runs(pspec + trailR(R)); n = len(data)
        rc, o = enc(data, "e05")
        row.append(f"{len(o):>5}C" if o[0:1] == b"\x01" else "     R")
    print(f"{pname:7} " + " ".join(row))
    # PINSEL per (prefix,R)
    for R in range(1, 13):
        data = runs(pspec + trailR(R))
        outs = [enc(data, s)[1] for s in SELS]
        tags = [b[0:1] for b in outs]
        if all(t == b"\x01" for t in tags):
            pinsel_n += 1
            if outs[0] == outs[1] == outs[2]:
                pinsel_ok += 1
            else:
                print(f"  PINSEL-SPLIT {pname}/R{R}: {[len(b) for b in outs]}")
        elif any(t == b"\x01" for t in tags):
            print(f"  MIXED-TAG {pname}/R{R}: {[b[0] for b in outs]}")
print(f"grid PINSEL: {pinsel_ok}/{pinsel_n} unanimous-COMP cells byte-identical")
# e01 freeze on rep-chain pins
for name, spec, size in (("run22", [(A,22)], 23),
                         ("u19n24", [(A,12),(B,12)], 25),
                         ("u28n39", None, 32)):
    data = runs(spec) if spec else (bytes([0x23])*32 + bytes([0xAA])*3 + bytes([0xBB])*4)
    rc, o = enc(data, "e01")
    p = parse_comp(o, len(data)) if o[0:1] == b"\x01" else {"ok": False}
    rcd, back = dec(o)
    print(f"e01-freeze {name}: size={len(o)} pin={size} "
          f"framing={p.get('ok')} self={rcd == 0 and back == data}")
