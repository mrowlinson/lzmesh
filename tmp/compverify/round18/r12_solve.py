#!/usr/bin/env python3
"""R18: solve R12CD lane-golden inputs by (size,modes) pins.
Pins: A1 n33 27B m08 / B n35 30B m00 / C n36 31B m00 / LR n33 30B m40 /
E n315 34B m00 / VETO n31 30B (modes unpinned). Sweep interior (a,g,b)
+ lead (L,a,b) splits at e05."""
import sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from rig import enc, runs, parse_comp

X, Y, A, B = "X", "Y", "A", "B"
PINS = {"A1": (33, 27, 0x08), "B": (35, 30, 0x00), "C": (36, 31, 0x00),
        "LR": (33, 30, 0x40), "E": (315, 34, 0x00), "VETO": (31, 30, None)}

def trial(spec):
    data = runs(spec); n = len(data)
    rc, outb = enc(data, "e05")
    if outb[0:1] != b"\x01":
        return ("RAW", len(outb), None, None, None, None)
    p = parse_comp(outb, n)
    return ("COMP", len(outb), p.get("modes"), p.get("tokc"),
            p.get("litc"), p.get("lenc"))

for name, (n, size, modes) in PINS.items():
    hits, near = [], []
    # interior [A-a, X-g, B-b]
    for a in range(8, 23):
        for g in range(3, 15):
            b = n - a - g
            if b < 10 or b > 60:
                continue
            t = trial([(A,a),(X,g),(B,b)])
            if t[0] == "COMP" and t[1] == size and (modes is None or t[2] == modes):
                hits.append((f"int a{a}g{g}b{b}", t))
            elif t[0] == "COMP" and t[1] == size:
                near.append((f"int a{a}g{g}b{b}", t))
    # E: big-b variants
    if n > 100:
        for a in (10, 12, 14, 16, 20):
            for g in (3, 5, 8, 12):
                b = n - a - g
                t = trial([(A,a),(X,g),(B,b)])
                if t[0] == "COMP" and t[1] == size and (modes is None or t[2] == modes):
                    hits.append((f"int a{a}g{g}b{b}", t))
                elif t[0] == "COMP" and t[1] == size:
                    near.append((f"int a{a}g{g}b{b}", t))
    # lead [X-L, A-a, B-b]
    for L in range(3, 9):
        for a in (8, 10, 12, 14, 16, 18, 20):
            b = n - L - a
            if b < 10:
                continue
            t = trial([(X,L),(A,a),(B,b)])
            if t[0] == "COMP" and t[1] == size and (modes is None or t[2] == modes):
                hits.append((f"lead L{L}a{a}b{b}", t))
            elif t[0] == "COMP" and t[1] == size:
                near.append((f"lead L{L}a{a}b{b}", t))
    print(f"== {name} n{n}->{size}B m{modes}: HITS={len(hits)} NEAR={len(near)}")
    for h in hits[:12]:
        print("  HIT", h)
    for h in near[:6]:
        print("  near", h)
