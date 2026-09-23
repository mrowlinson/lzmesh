#!/usr/bin/env python3
"""R19 Task 2: TC2 census on M35 frozen binary. Port-side first-hand."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig import *

A, B, X, Y, Z, W, V, U, P = 0x41, 0x42, 0x58, 0x59, 0x5A, 0x57, 0x56, 0x55, 0x50
C = 0x43
t = Tally()
log = []

def L(s):
    log.append(s)
    print(s)

def trail(pattern, r):
    if pattern == "A":
        return bytes([0x60 + i for i in range(r)])
    return bytes([0x6F - i for i in range(r)])

# ---- goldens ----
D1 = R(A, 30) + R(X, 2) + R(B, 12) + R(Y, 1)
D2 = R(A, 30) + R(X, 2) + R(B, 12) + R(Y, 1) + R(Z, 1)
D3 = R(A, 20) + R(X, 2) + R(B, 20) + R(Y, 1) + R(Z, 1) + R(W, 1) + R(V, 1) + R(U, 1)
D4 = R(P, 1) + R(A, 30) + R(X, 2) + R(B, 30) + bytes([0x60, 0x61, 0x62, 0x63, 0x64])
D5 = R(X, 2) + R(A, 30) + R(Y, 2) + R(B, 30) + R(Z, 1)
FLIP = R(A, 14) + R(X, 2) + R(B, 14) + R(Y, 1)
GOLD = [("D1", D1, 45, 31, 1, 0x00, None), ("D2", D2, 46, 32, 2, None, None),
        ("D3", D3, 47, 36, 5, None, None), ("D4", D4, 68, 37, 5, None, 10),
        ("D5", D5, 65, 33, 1, None, None), ("FLIP", FLIP, 31, 31, 1, None, None)]
TERMT = {1: 0x40, 2: 0x80}

for name, data, n, size, r, modes_pin, litc_pin in GOLD:
    t.ok(len(data) == n, "%s n=%d" % (name, len(data)))
    outs = {}
    for sel in SELS:
        rc, out, err = enc(data, sel)
        t.ok(rc == 0, "%s %s enc rc=%d" % (name, sel, rc))
        if rc != 0:
            L("REFUTE-CAND %s %s enc rc=%d err=%r" % (name, sel, rc, err[:80]))
            continue
        t.ok(len(out) == size, "%s %s size %d want %d" % (name, sel, len(out), size))
        try:
            d = parse_comp(out)
        except ValueError as e:
            t.ok(False, "%s %s framing %s" % (name, sel, e))
            continue
        t.ok(True, "%s %s framing" % (name, sel))
        t.ok(d["ds"] == n, "%s %s ds" % (name, sel))
        t.ok(d["bo"] == d["fo"], "%s %s bo==fo %d" % (name, sel, d["bo"]))
        t.ok(d["distc"] == 0, "%s %s distc" % (name, sel))
        t.ok(d["tokc"] == 3, "%s %s tokc=%d" % (name, sel, d["tokc"]))
        if modes_pin is not None:
            t.ok(d["modes"] == modes_pin, "%s %s modes=%#x" % (name, sel, d["modes"]))
        if litc_pin is not None:
            t.ok(d["litc"] == litc_pin, "%s %s litc=%d" % (name, sel, d["litc"]))
        if d["modes"] == 0 and d["tok"] is not None:
            want = TERMT.get(r, 0xC0)
            t.ok(d["tok"][-1] == want, "%s %s termtok=%02x" % (name, sel, d["tok"][-1]))
            if r >= 3:
                t.ok(d["len"][-1] == r - 3, "%s %s lentail=%02x" % (name, sel, d["len"][-1]))
        ok, drc, dout = self_exact(data, out)
        t.ok(ok, "%s %s SELF rc=%d" % (name, sel, drc))
        if not ok:
            L("REFUTE %s %s SELF-FAIL rc=%d outlen=%d" % (name, sel, drc, len(dout)))
        outs[sel] = out
        # lit lane content check: live+trailing bytes
        if name == "D1":
            L("D1 %s lit=%s tok=%s len=%s modes=%#x tokc=%d lenc=%d litc=%d bo=%d" % (
                sel, d["lit"].hex(), d["toklen"][:d["tokc"]].hex() if d["tok"] is not None else "?",
                d["len"].hex() if d["len"] is not None else d["toklen"][d["tokc"]:].hex() if d["tok"] is None else "?",
                d["modes"], d["tokc"], d["lenc"], d["litc"], d["bo"]))
    if len(outs) == 3:
        t.ok(outs["e01"] == outs["e05"] == outs["e09"], "%s PINSEL-ident" % name)
    # determinism
    rc2, out2, _ = enc(data, "e05")
    t.ok(rc2 == 0 and out2 == outs.get("e05"), "%s determ" % name)
    # e00 RAW
    rc0, out0, _ = enc(data, "e00")
    RAW_DATA_HOLDER[0] = data
    try:
        check_raw(out0, n)
        t.ok(rc0 == 0, "%s e00 RAW" % name)
    except (ValueError, IndexError) as e:
        t.ok(False, "%s e00 %s" % (name, e))
        continue
    ok0, _, _ = self_exact(data, out0)
    t.ok(ok0, "%s e00 SELF" % name)

# ---- vetoes ----
VETO = [
    ("V-multi", R(A, 30) + R(X, 2) + R(B, 20) + R(Y, 2) + R(C, 12) + R(Z, 1), "RAW"),
    ("V-adj", R(A, 30) + R(X, 1) + R(Y, 1) + R(B, 12) + R(Z, 1), "RAW"),
    ("V-R10", R(A, 30) + R(X, 2) + R(B, 12) + trail("A", 10), "RAW"),
    ("V-blocked", R(A, 30) + R(X, 2) + R(B, 4) + R(Y, 1), "RAW"),
    ("V-exact", R(A, 30) + R(X, 2) + R(B, 30), "COMP"),
    ("V-tier2", R(A, 9) + R(X, 2) + R(B, 9) + R(Y, 1), "RAW"),
    ("V-u30shape", R(A, 30) + R(X, 1) + R(B, 12) + R(Y, 1), "COMP"),
]
for name, data, want in VETO:
    n = len(data)
    for sel in SELS:
        rc, out, _ = enc(data, sel)
        t.ok(rc == 0, "%s %s enc rc" % (name, sel))
        if rc != 0:
            continue
        if want == "RAW":
            RAW_DATA_HOLDER[0] = data
            try:
                check_raw(out, n)
                t.ok(True, "%s %s RAW" % (name, sel))
            except (ValueError, IndexError) as e:
                t.ok(False, "%s %s want-RAW got-COMP? %s size=%d" % (name, sel, e, len(out)))
                L("NOTE %s %s size=%d tag=%02x" % (name, sel, len(out), out[0]))
        else:
            if out[0] == 0x01:
                try:
                    d = parse_comp(out)
                    t.ok(d["ds"] == n and d["bo"] == d["fo"], "%s %s COMP framing" % (name, sel))
                    L("NOTE %s %s COMP size=%d modes=%#x tokc=%d lenc=%d litc=%d" % (
                        name, sel, len(out), d["modes"], d["tokc"], d["lenc"], d["litc"]))
                except ValueError as e:
                    t.ok(False, "%s %s COMP framing %s" % (name, sel, e))
            else:
                t.ok(False, "%s %s want-COMP got-RAW size=%d" % (name, sel, len(out)))
        ok, drc, _ = self_exact(data, out)
        t.ok(ok, "%s %s SELF" % (name, sel))

# ---- sweep: 4 live x R1..9 x 2 patt x 3 sel ----
LIVES = {
    "L1": R(A, 30) + R(X, 2) + R(B, 12),
    "L2": R(A, 20) + R(X, 2) + R(B, 20),
    "L3": R(P, 1) + R(A, 30) + R(X, 2) + R(B, 30),
    "L4": R(X, 2) + R(A, 30) + R(Y, 2) + R(B, 30),
}
flips = 0
raws = 0
mixed = 0
for lname, live in LIVES.items():
    for r in range(1, 10):
        for patt in ("A", "B"):
            data = live + trail(patt, r)
            n = len(data)
            tags = {}
            for sel in SELS:
                rc, out, _ = enc(data, sel)
                t.ok(rc == 0, "sw %s R%d %s %s enc" % (lname, r, patt, sel))
                if rc != 0:
                    continue
                tags[sel] = out[0]
                if out[0] == 0x01:
                    flips += 1
                    try:
                        d = parse_comp(out)
                        t.ok(d["ds"] == n and d["bo"] == d["fo"] and d["distc"] == 0,
                             "sw %s R%d %s %s framing" % (lname, r, patt, sel))
                    except ValueError as e:
                        t.ok(False, "sw %s R%d %s %s framing %s" % (lname, r, patt, sel, e))
                else:
                    raws += 1
                    RAW_DATA_HOLDER[0] = data
                    try:
                        check_raw(out, n)
                        t.ok(True, "sw %s R%d %s %s RAW" % (lname, r, patt, sel))
                    except (ValueError, IndexError) as e:
                        t.ok(False, "sw %s R%d %s %s RAW %s" % (lname, r, patt, sel, e))
                ok, drc, _ = self_exact(data, out)
                t.ok(ok, "sw %s R%d %s %s SELF" % (lname, r, patt, sel))
                if out[0] == 0x01 and not ok:
                    L("REFUTE sw %s R%d %s %s SELF-FAIL" % (lname, r, patt, sel))
            if len(set(tags.values())) > 1:
                mixed += 1
                L("MIXED-TAG %s R%d %s %r" % (lname, r, patt, tags))
L("SWEEP flips=%d raws=%d mixed=%d (216 cells x3 legs)" % (flips // 1, raws, mixed))
L("TALLY pass=%d fail=%d total=%d" % (t.p, t.f, t.total()))
if t.fails:
    L("FAILURES:")
    for f in t.fails[:40]:
        L("  " + f)
sys.exit(1 if t.f else 0)
