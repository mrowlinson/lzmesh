#!/usr/bin/env python3
"""R18: R12CD solve round 2 — 2-run lead [X-L,A-a], 4-run interior,
big-gap E. Match (n,size,modes) pins."""
import sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from rig import enc, runs, parse_comp

X, A, B, C, Y = "X", "A", "B", "C", "Y"
PINS = {"A1": (33, 27, 0x08), "B": (35, 30, 0x00), "C": (36, 31, 0x00),
        "LR": (33, 30, 0x40), "E": (315, 34, 0x00), "VETO": (31, 30, None)}
BYNSIZE = {}
for k, (n, s, m) in PINS.items():
    BYNSIZE.setdefault((n, s), []).append((k, m))

def trial(spec):
    data = runs(spec); n = len(data)
    rc, outb = enc(data, "e05")
    if outb[0:1] != b"\x01":
        return None
    p = parse_comp(outb, n)
    return (len(outb), p.get("modes"), p.get("tokc"), p.get("litc"),
            p.get("lenc"))

hits = []
def consider(label, spec):
    data = runs(spec); n = len(data)
    t = trial(spec)
    if t is None:
        return
    for (pn, ps), ks in BYNSIZE.items():
        if pn == n and ps == t[0]:
            for (k, m) in ks:
                if m is None or m == t[1]:
                    hits.append((k, label, t))
                    print(f"HIT {k} {label} size={t[0]} m={t[1]:#x} "
                          f"tok={t[2]} lit={t[3]} len={t[4]}", flush=True)

# 1. 2-run lead [X-L, A-a]
for n in (31, 33, 35, 36):
    for L in range(3, 13):
        consider(f"2lead L{L}a{n-L}", [(X,L),(A,n-L)])
# 2. 4-run [A-a,X-g,B-b,Y-h,C-c]
for a in (8, 10, 12):
    for g in (3, 4, 5):
        for b in (8, 10, 12):
            for h in (3, 4, 5):
                for c in (8, 10, 12):
                    n = a+g+b+h+c
                    if n in (31, 33, 35, 36):
                        consider(f"4run a{a}g{g}b{b}h{h}c{c}",
                                 [(A,a),(X,g),(B,b),(Y,h),(C,c)])
# 3. E: big-gap 3-run + 2-run lead + 4-run variants
for a in (8, 12, 16, 20):
    for g in (3, 5, 8, 12, 20, 40, 100, 200, 250, 260, 280):
        b = 315 - a - g
        if b >= 10:
            consider(f"E3 a{a}g{g}b{b}", [(A,a),(X,g),(B,b)])
for L in (3, 4, 5, 8, 12):
    consider(f"E2lead L{L}a{315-L}", [(X,L),(A,315-L)])
for c in (10, 12, 16, 20):
    for g in (3, 5):
        for b in (200, 250):
            a = 315 - b - g - c - 3
            if a >= 8:
                consider(f"E4 a{a}g{g}b{b}h3c{c}",
                         [(A,a),(X,g),(B,b),(Y,3),(C,c)])
print(f"TOTAL HITS: {len(hits)}")
