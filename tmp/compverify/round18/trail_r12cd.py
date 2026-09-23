#!/usr/bin/env python3
"""R18 task 3: TRAIL R1/R2 + R12CD durability on M34 (0-flip anti-refutation).
T/R12CD golden INPUTS reconstructed per in-wall structural spec; M32/M30
sizes are the pins. Any COMP failing SELF/framing = REFUTE + name."""
import sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from rig import enc, dec, runs, alt, parse_comp, is_raw_n6

SELS = ["e01", "e05", "e09"]
X, Y, Z, W, V, A, B, C = "X", "Y", "Z", "W", "V", "A", "B", "C"
DIST = [Y, Z, W, V]

def trail(R, pat="distinct"):
    if pat == "distinct":
        seq, i = [], 0
        while len(seq) < R:
            seq.append(DIST[i % 4]); i += 1
        return [(L, 1) for L in seq]
    return [(X if i % 2 == 0 else Y, 1) for i in range(R)]

log, refutes, pinmiss = [], [], []
def check(c, m):
    log.append(("PASS " if c else "FAIL ") + m)
    return c

# ---- T goldens (M32-T5 sizes) ----
T = {
    "T1": ([(A,30)] + trail(1), 31, 25, 1),
    "T2": ([(A,20),(B,20)] + trail(2), 42, 28, 2),
    "T3": ([(A,30)] + trail(3), 33, 28, 3),
    "T4": ([(A,20),(B,20)] + trail(1), 41, 27, 1),
    "T5": ([(A,300)] + trail(1), 301, 29, 1),
    "T0": ([(A,9),(B,9),(C,9)] + trail(1), 28, 28, 1),
    "T9": ([(A,30)] + trail(9), 39, 34, 9),
}
for name, (spec, n, size, R) in T.items():
    data = runs(spec)
    assert len(data) == n, (name, len(data))
    by = {}
    for sel in SELS:
        tag = f"{name}/{sel}"
        rc, comp = enc(data, sel)
        if not check(rc == 0 and len(comp) == size,
                     f"{tag} size {len(comp)}=={size}"):
            pinmiss.append(f"{tag} size{len(comp)}"); continue
        p = parse_comp(comp, n)
        if not check(p.get("ok"), f"{tag} framing {p.get('err','ok')}"):
            refutes.append(f"{tag} framing-{p.get('err')}"); continue
        if not check(p["distc"] == 0 and p["bo"] == p["fo"],
                     f"{tag} dc0+bo==fo"):
            pinmiss.append(tag); continue
        by[sel] = comp
        rc2, back = dec(comp)
        if not check(rc2 == 0 and back == data, f"{tag} SELF"):
            refutes.append(f"{tag} SELF-FAIL"); continue
        rc3, c2 = enc(data, sel)
        check(rc3 == 0 and c2 == comp, f"{tag} determ")
    if len(by) == 3:
        b = list(by.values())
        check(b[0] == b[1] == b[2], f"{name} PINSEL")
    rc0, r0 = enc(data, "e00")
    check(rc0 == 0 and is_raw_n6(r0, n), f"{name}/e00 RAW")
    rcd, bd = dec(r0)
    check(rcd == 0 and bd == data, f"{name}/e00 SELF")

# ---- 192-grid: 4 prefixes x R1..12 x 3 sels + e00 ----
PFX = {"RUN22": [(A,22)], "N24": [(A,12),(B,12)], "A30": [(A,30)],
       "B35RUN": [(B,35)]}
def trailR(R):
    # maximal shorts totaling R (r<=2 runs)
    out, left, i = [], R, 0
    cyc = [Y, Z, W, V, X]
    while left > 0:
        r = 2 if left >= 2 else 1
        # keep single-run for R<=9 shape parity with lane (all-singleton)
        if R <= 9:
            r = 1
        out.append((cyc[i % 5], r))
        left -= r; i += 1
    return out

grid = {"comp": 0, "raw": 0, "r12_comp": 0}
for pname, pspec in PFX.items():
    for R in range(1, 13):
        for sel in SELS:
            spec = pspec + trailR(R)
            data = runs(spec); n = len(data)
            tag = f"GRID/{pname}/R{R}/{sel}"
            rc, outb = enc(data, sel)
            if rc != 0:
                log.append(f"FAIL {tag} enc-rc{rc}"); refutes.append(tag); continue
            if outb[0:1] == b"\x01":
                grid["comp"] += 1
                if R >= 10:
                    grid["r12_comp"] += 1
                p = parse_comp(outb, n)
                if not p.get("ok"):
                    log.append(f"FAIL {tag} framing-{p.get('err')}")
                    refutes.append(f"{tag} framing"); continue
                rcd, back = dec(outb)
                if not (rcd == 0 and back == data):
                    log.append(f"FAIL {tag} SELF-FAIL sz{len(outb)}")
                    refutes.append(f"{tag} SELF-FAIL")
            else:
                grid["raw"] += 1
                if not is_raw_n6(outb, n):
                    log.append(f"FAIL {tag} badRAW {len(outb)}"); pinmiss.append(tag); continue
                rcd, back = dec(outb)
                if not (rcd == 0 and back == data):
                    log.append(f"FAIL {tag} RAWSELF-FAIL"); refutes.append(tag)
        # e00
        spec = pspec + trailR(R)
        data = runs(spec); n = len(data)
        rc0, r0 = enc(data, "e00")
        if not (rc0 == 0 and is_raw_n6(r0, n)):
            log.append(f"FAIL GRID/{pname}/R{R}/e00 not-RAW"); pinmiss.append(f"{pname}/R{R}/e00")
        rcd, bd = dec(r0)
        if not (rcd == 0 and bd == data):
            log.append(f"FAIL GRID/{pname}/R{R}/e00 SELF"); refutes.append(f"{pname}/e00 SELF")

# ---- R12CD pins (M30-T5 sizes; inputs reconstructed) ----
R12 = {
    "A1": ([(A,12),(X,3),(B,18)], 33, 27),
    "B": ([(A,12),(X,5),(B,18)], 35, 30),
    "C": ([(A,12),(X,6),(B,18)], 36, 31),
    "LR": ([(X,5),(A,12),(B,16)], 33, 30),
    "E": ([(A,12),(X,3),(B,300)], 315, 34),
    "VETO-G3": ([(A,12),(X,3),(B,16)], 31, 30),
}
for name, (spec, n, size) in R12.items():
    data = runs(spec)
    assert len(data) == n, (name, len(data))
    by = {}
    for sel in SELS:
        tag = f"R12CD-{name}/{sel}"
        rc, comp = enc(data, sel)
        # Lane-exact inputs NOT in-wall: record size vs pin, assert legs.
        log.append(f"INFO {tag} size={len(comp)} pin={size} "
                   f"{'HIT' if len(comp) == size else 'input-gap'}")
        if not check(rc == 0 and comp[0:1] == b"\x01", f"{tag} COMP-fires"):
            pinmiss.append(f"{tag} no-COMP"); continue
        p = parse_comp(comp, n)
        if not check(p.get("ok"), f"{tag} framing {p.get('err','ok')}"):
            refutes.append(f"{tag} framing"); continue
        by[sel] = comp
        rc2, back = dec(comp)
        if not check(rc2 == 0 and back == data, f"{tag} SELF"):
            refutes.append(f"{tag} SELF-FAIL")
    if len(by) == 3:
        b = list(by.values())
        check(b[0] == b[1] == b[2], f"R12CD-{name} PINSEL")
    rc0, r0 = enc(data, "e00")
    check(rc0 == 0 and is_raw_n6(r0, n), f"R12CD-{name}/e00 RAW")

# ---- R12CD grid: wide-gap exact-end + REM9 veto ----
wgrid = {"comp": 0, "raw": 0}
for a in (10, 12):
    for g in (3, 5, 12):
        for b in (10, 16, 20):
            spec = [(A,a),(X,g),(B,b)]; n = a+g+b
            for sel in SELS:
                data = runs(spec)
                tag = f"W/a{a}g{g}b{b}/{sel}"
                rc, outb = enc(data, sel)
                if rc != 0:
                    log.append(f"FAIL {tag} enc"); refutes.append(tag); continue
                if outb[0:1] == b"\x01":
                    wgrid["comp"] += 1
                    p = parse_comp(outb, n)
                    if not p.get("ok"):
                        log.append(f"FAIL {tag} framing-{p.get('err')}")
                        refutes.append(tag); continue
                    rcd, back = dec(outb)
                    if not (rcd == 0 and back == data):
                        log.append(f"FAIL {tag} SELF-FAIL"); refutes.append(tag)
                else:
                    wgrid["raw"] += 1
                    log.append(f"INFO {tag} RAW (wide-gap no-fire? n{n})")
for L in (3, 5):
    spec = [(X,L),(A,12),(B,16)]; n = L+28
    for sel in SELS:
        data = runs(spec)
        tag = f"WL/L{L}/{sel}"
        rc, outb = enc(data, sel)
        if outb[0:1] == b"\x01":
            wgrid["comp"] += 1
            p = parse_comp(outb, n)
            rcd, back = dec(outb)
            if not (p.get("ok") and rcd == 0 and back == data):
                log.append(f"FAIL {tag} leg"); refutes.append(tag)
        else:
            wgrid["raw"] += 1
            log.append(f"INFO {tag} RAW (lead-gap no-fire? n{n})")
# REM9 veto: rlast<10 -> RAW
for b in (8, 9):
    spec = [(A,12),(X,3),(B,b)]; n = 15+b
    for sel in SELS:
        data = runs(spec)
        tag = f"REM9/b{b}/{sel}"
        rc, outb = enc(data, sel)
        if not check(rc == 0 and not outb[0:1] == b"\x01" and is_raw_n6(outb, n),
                     f"{tag} VETO-RAW"):
            pinmiss.append(tag)
        rcd, back = dec(outb)
        check(rcd == 0 and back == data, f"{tag} SELF")

# ---- freeze battery (prior pins) ----
FZ = []
FZ.append(("run22", bytes([0x41])*22, "e05", 23))
FZ.append(("altAB23", alt("AB", 23), "e05", 24))
FZ.append(("u19n24", runs([("A",12),("B",12)]), "e05", 25))
u28 = bytes([0x23])*32 + bytes([0xAA])*3 + bytes([0xBB])*4
FZ.append(("u28n39", u28, "e05", 32))
FZ.append(("AABA100", alt("AABA", 100), "e05", 28))
tp9 = bytes(list(range(9)))*(100//9+1)
FZ.append(("p9n100", tp9[:100], "e05", None))
FZ.append(("o53", bytes(22027), "e00", 53))
FZ.append(("o79", bytes(62880), "e00", 79))
FZ.append(("sliver16394", bytes(16394), "e00", 41))
for name, data, sel, size in FZ:
    rc, outb = enc(data, sel)
    n = len(data)
    if size is None:
        log.append(f"INFO FZ/{name}/{sel} size={len(outb)} tag={outb[0]:#x}")
    else:
        if not check(rc == 0 and len(outb) == size,
                     f"FZ/{name}/{sel} size {len(outb)}=={size}"):
            pinmiss.append(f"FZ/{name} size{len(outb)}")
    rcd, back = dec(outb)
    if not check(rcd == 0 and back == data, f"FZ/{name}/{sel} SELF"):
        refutes.append(f"FZ/{name} SELF-FAIL")
# enc0/enc1 + rejects
rc, e0 = enc(b"", "e05")
check(rc == 0 and e0 == b"\xff", "FZ/enc0 ff")
rc, e1 = enc(b"A", "e05")
check(rc == 0 and e1 == bytes([0,1,0,0,0,0x41,0xff]), "FZ/enc1 7B")
for lv in ("0", "1", "5", "9", "e02", "e0f"):
    rc, _ = enc(bytes(32), lv if lv.startswith("e") else lv)
    check(rc == 10, f"FZ/reject-{lv} rc10")

fails = [l for l in log if l.startswith("FAIL")]
passes = [l for l in log if l.startswith("PASS")]
infos = [l for l in log if l.startswith("INFO")]
with open("TRAIL-R12CD.txt", "w") as f:
    f.write(f"TRAIL/R12CD M34: grid comp={grid['comp']} raw={grid['raw']} "
            f"r10plus_comp={grid['r12_comp']} wgrid comp={wgrid['comp']} "
            f"raw={wgrid['raw']} refutes={len(refutes)} pinmiss={len(pinmiss)} "
            f"logpass={len(passes)} logfail={len(fails)}\n")
    f.write("REFUTES: " + str(refutes) + "\nPINMISS: " + str(pinmiss) + "\n")
    for l in log:
        f.write(l + "\n")
print(f"gridC={grid['comp']} gridR={grid['raw']} r10+={grid['r12_comp']} "
      f"wC={wgrid['comp']} wR={wgrid['raw']} refutes={len(refutes)} "
      f"pinmiss={len(pinmiss)} logfail={len(fails)}")
for l in fails[:30] + infos[:30]:
    print(l)
