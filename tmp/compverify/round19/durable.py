#!/usr/bin/env python3
"""R19 Task 4: TC1/TRAIL/R12CD durability + freeze + pins + primes-proxy."""
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig import *
A, B, C, X, Y = 0x41, 0x42, 0x43, 0x58, 0x59
t = Tally()
def L(s):
    print(s)

# ---- 1. freeze battery (R18 pins, e05 unless noted) ----
L("== freeze ==")
FREEZE = [
    ("run22", bytes([A]) * 22, "e05", 23, "COMP"),
    ("altAB23", (b"AB" * 11) + b"A", "e05", 24, "COMP"),
    ("u19n24", R(A, 12) + R(B, 12), "e05", 25, "COMP"),
    ("u28n39", R(0x23, 32) + R(0xAA, 3) + R(0xBB, 4), "e05", 32, "COMP"),
    ("AABA100", b"AABA" * 25, "e05", 28, "COMP"),
    ("o53", bytes(22027), "e00", 53, "COMP"),
    ("o79", bytes(62880), "e00", 79, "COMP"),
    ("sliver16394", bytes(16394), "e00", 41, "COMP"),
    ("p9n100", bytes(range(9)) * 11 + bytes([0]), "e05", 38, "COMP"),
]
for name, data, sel, size, kind in FREEZE:
    rc, out, _ = enc(data, sel)
    t.ok(rc == 0, "%s enc rc" % name)
    if rc != 0:
        L("DUR-NOTE %s enc rc=%d" % (name, rc)); continue
    t.ok(len(out) == size, "%s size=%d want %d" % (name, len(out), size))
    if out[0] == 0x01:
        try:
            d = parse_comp(out)
            t.ok(d["ds"] == len(data), "%s ds" % name)
        except ValueError as e:
            if "fo+11" in str(e):
                # multi-block L0: single trailing END; leg = size + header
                # sanity + trailing END + SELF (decoder walked all blocks)
                fo1 = u16(out[7:9])
                f1 = out[fo1:fo1 + 10]
                sane = (out[0] == 0x01 and out[-1] == 0xFF and u16(out[5:7]) == fo1
                        and fo1 + 11 <= len(out) and u32(out[1:5]) > 0 and len(f1) == 10)
                t.ok(sane, "%s multi-header" % name)
                L("INFO %s multi-block ds1=%d fo1=%d modes=%#x" % (
                    name, u32(out[1:5]), fo1, u16(f1[0:2])))
            else:
                t.ok(False, "%s framing %s" % (name, e))
    else:
        t.ok(kind == "RAW", "%s tag RAW size=%d" % (name, len(out)))
    ok, drc, _ = self_exact(data, out)
    t.ok(ok, "%s SELF" % name)
# enc0/enc1: 1-byte inputs -> 7B RAW + SELF
for nm, data in (("enc0-ff", bytes([0xFF])), ("enc1-00", bytes([0x00]))):
    for sel in ("e00", "e05"):
        rc, out, _ = enc(data, sel)
        RAW_DATA_HOLDER[0] = data
        try:
            check_raw(out, 1)
            t.ok(rc == 0, "%s %s RAW7" % (nm, sel))
        except (ValueError, IndexError) as e:
            t.ok(False, "%s %s %s size=%d" % (nm, sel, e, len(out) if rc == 0 else -1))
        if rc == 0:
            ok, _, _ = self_exact(data, out)
            t.ok(ok, "%s %s SELF" % (nm, sel))
# invalid selectors -> rc 10 (CLI boundary)
for args in (["enc", "e02"], ["enc", "e0f"], ["enc", "1"], ["enc", "0"], ["dec", "e02"]):
    p = subprocess.run([CLI] + args, input=b"ABCDEFGH", stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE, timeout=30)
    t.ok(p.returncode == 10, "CLI %s rc=%d" % (" ".join(args), p.returncode))

# ---- 2. TRAIL T-goldens (T0 certain; T2/T4 near; rest solve-attempts) ----
L("== trail ==")
def tatt(name, data, want_size, leg):
    outs = {}
    for sel in SELS:
        rc, out, _ = enc(data, sel)
        if rc != 0:
            if leg:
                t.ok(False, "%s %s enc rc=%d" % (name, sel, rc))
            else:
                L("INFO %s %s enc rc=%d" % (name, sel, rc))
            continue
        outs[sel] = out
        ok, _, _ = self_exact(data, out)
        if leg:
            t.ok(len(out) == want_size, "%s %s size=%d want %d" % (name, sel, len(out), want_size))
            t.ok(ok, "%s %s SELF" % (name, sel))
        else:
            L("INFO %s %s size=%d want %d self=%s tag=%02x" % (name, sel, len(out), want_size, ok, out[0]))
            t.ok(ok, "%s %s SELF" % (name, sel))
    if len(outs) == 3 and leg:
        t.ok(outs["e01"] == outs["e05"] == outs["e09"], "%s PINSEL" % name)
T0 = R(A, 9) + R(B, 9) + R(C, 9) + R(Y, 1)
tatt("T0", T0, 28, True)
tatt("T2", R(A, 20) + R(B, 20) + bytes([0x60, 0x61]), 28, False)
tatt("T4", R(A, 20) + R(B, 20) + bytes([0x60]), 27, False)
tatt("T1", R(A, 20) + R(B, 10) + bytes([0x60]), 25, False)
tatt("T3", R(A, 15) + R(B, 15) + bytes([0x60, 0x61, 0x62]), 28, False)
tatt("T5", R(A, 150) + R(B, 150) + bytes([0x60]), 29, False)
tatt("T9", R(A, 15) + R(B, 15) + bytes(range(0x60, 0x69)), 34, False)

# ---- 3. A30 ladder + TIER-RAW directions ----
L("== ladder ==")
for r in range(1, 10):
    data = R(A, 30) + bytes([0x60 + i for i in range(r)])
    rc, out, _ = enc(data, "e05")
    ok, _, _ = self_exact(data, out) if rc == 0 else (False, 0, b"")
    L("INFO A30+R%d size=%d tag=%02x self=%s" % (r, len(out), out[0], ok))
    t.ok(rc == 0 and ok and out[0] == 0x01 and 25 <= len(out) <= 34, "A30+R%d COMP-ladder" % r)
for nm, data in (("RUN22+R1", R(A, 22) + bytes([0x60])), ("N24+R1", R(A, 12) + R(B, 12) + bytes([0x60]))):
    rc, out, _ = enc(data, "e05")
    ok, _, _ = self_exact(data, out) if rc == 0 else (False, 0, b"")
    L("INFO %s size=%d tag=%02x self=%s" % (nm, len(out) if rc == 0 else -1, out[0] if rc == 0 else 0, ok))
    t.ok(ok, "%s SELF" % nm)

# ---- 4. R12CD-family proxy: wide-gap exact-end forges ----
L("== r12cd-proxy ==")
for nm, data in (("WG-A30G5", R(A, 30) + R(X, 5) + R(B, 12)),
                 ("WG-lead3", R(X, 3) + R(A, 30) + R(B, 12)),
                 ("REM9-r8", R(A, 30) + R(X, 2) + R(B, 8)),
                 ("REM9-r9", R(A, 30) + R(X, 2) + R(B, 9))):
    for sel in SELS:
        rc, out, _ = enc(data, sel)
        ok, _, _ = self_exact(data, out) if rc == 0 else (False, 0, b"")
        if out and out[0] == 0x01 and rc == 0:
            try:
                d = parse_comp(out)
                L("INFO %s %s COMP size=%d modes=%#x tokc=%d lenc=%d litc=%d self=%s" % (
                    nm, sel, len(out), d["modes"], d["tokc"], d["lenc"], d["litc"], ok))
            except ValueError as e:
                L("INFO %s %s COMP-FRAME-ERR %s" % (nm, sel, e))
                t.ok(False, "%s %s framing" % (nm, sel))
        else:
            L("INFO %s %s %s size=%d self=%s" % (nm, sel, "RAW" if rc == 0 else "ERR", len(out) if rc == 0 else -1, ok))
        t.ok(rc == 0 and ok, "%s %s legs" % (nm, sel))

L("TALLY pass=%d fail=%d total=%d" % (t.p, t.f, t.total()))
for f in t.fails[:30]:
    L("FAIL " + f)
sys.exit(1 if t.f else 0)
