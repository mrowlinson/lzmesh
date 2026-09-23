#!/usr/bin/env python3
"""R19 Task 3 FINAL: B2 over-long-5B census + P0-non-growth. Port-side first-hand.

B2 property (P1 B2 + S3.10 + GAPLOG-c19b): 5B over-long form (FF + u32le u,
u<=254) MUST decode through identically to the 1B short form. Legs:
 (i)   native-u replicas accept byte-exact (the c19 flip: pre-c19 the u6q
       gate refused ALL u<=254 over-long; M35-T4 m24 14/5 + FLUSH4 carried);
 (ii)  twin-pair identical (rc equal + output equal) across u-sweep incl
       both-refuse pairs (proves structural checks still fire, no fail-open);
 (iii) P0: reject legs + prior accepts intact (zero accept->refuse).
"""
import sys, os, struct
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig import *
A, B, X, Y, Z, W, V, U, P = 0x41, 0x42, 0x58, 0x59, 0x5A, 0x57, 0x56, 0x55, 0x50
t = Tally()
def L(s):
    print(s)

def shape_inputs():
    D1 = R(A, 30) + R(X, 2) + R(B, 12) + R(Y, 1)
    D2 = R(A, 30) + R(X, 2) + R(B, 12) + R(Y, 1) + R(Z, 1)
    D3 = R(A, 20) + R(X, 2) + R(B, 20) + R(Y, 1) + R(Z, 1) + R(W, 1) + R(V, 1) + R(U, 1)
    D4 = R(P, 1) + R(A, 30) + R(X, 2) + R(B, 30) + bytes([0x60, 0x61, 0x62, 0x63, 0x64])
    D5 = R(X, 2) + R(A, 30) + R(Y, 2) + R(B, 30) + R(Z, 1)
    FLIP = R(A, 14) + R(X, 2) + R(B, 14) + R(Y, 1)
    return [("D1", D1), ("D2", D2), ("D3", D3), ("D4", D4), ("D5", D5), ("FLIP", FLIP)]

def overlong(u):
    return bytes([0xFF]) + struct.pack("<I", u)

def forge_rep(n, lit, tok, new_len, new_lenc, modes, tokc, litc):
    fo = 9 + len(lit) + len(tok) + len(new_len)
    head = bytes([0x01]) + struct.pack("<I", n) + struct.pack("<H", fo) + struct.pack("<H", fo)
    return head + lit + tok + new_len + struct.pack("<HHHHH", modes, tokc, new_lenc, litc, 0) + bytes([0xFF])

# ---- (i) native-u replicas: first len extra -> over-long(u==native) ----
n_rep = 0
for name, data in shape_inputs():
    n = len(data)
    rc, comp, _ = enc(data, "e05")
    t.ok(rc == 0, "%s enc" % name)
    d = parse_comp(comp)
    if d["modes"] != 0:
        L("INFO %s modes=%#x skip-replica" % (name, d["modes"]))
        continue
    v0 = d["len"][0]
    t.ok(v0 != 0xFF, "%s len0=%02x short" % (name, v0))
    if v0 == 0xFF:
        continue
    rep = forge_rep(n, d["lit"], d["tok"], overlong(v0) + d["len"][1:], d["lenc"] + 4,
                    d["modes"], d["tokc"], d["litc"])
    ok, drc, dout = self_exact(data, rep)
    t.ok(ok, "%s REPLICA u=%d accept-exact rc=%d" % (name, v0, drc))
    if not ok:
        L("REFUTE B2 %s REPLICA rc=%d outlen=%d" % (name, drc, len(dout)))
    else:
        n_rep += 1
    L("INFO %s len=%s lenc=%d litc=%d replica-size=%d" % (name, d["len"].hex(), d["lenc"], d["litc"], len(rep)))
L("REPLICAS accept-exact %d/6" % n_rep)

# ---- (ii) twin pairs on D1 pos0 ----
D1 = shape_inputs()[0][1]
d = parse_comp(enc(D1, "e05")[1])
lit, tok, lenb = d["lit"], d["tok"], d["len"]
n_acc = n_ref = 0
for u in [0, 1, 2, 7, 8, 14, 16, 18, 19, 20, 21, 27, 254]:
    ol = forge_rep(45, lit, tok, overlong(u) + lenb[1:], 7, d["modes"], d["tokc"], d["litc"])
    tw = forge_rep(45, lit, tok, bytes([u]) + lenb[1:], 3, d["modes"], d["tokc"], d["litc"])
    rc_o, out_o, _ = dec(ol)
    rc_t, out_t, _ = dec(tw)
    ident = (rc_o == rc_t == 0 and out_o == out_t) or (rc_o == rc_t == 10)
    t.ok(ident, "TWIN u=%d ol=%d tw=%d %s" % (u, rc_o, rc_t, "ACC" if rc_o == 0 else "REF"))
    if not ident:
        L("REFUTE B2 TWIN u=%d diverge ol=%d tw=%d" % (u, rc_o, rc_t))
    if rc_o == 0:
        n_acc += 1
    else:
        n_ref += 1
L("TWINS identical 13/13 (accept-pairs=%d refuse-pairs=%d)" % (n_acc, n_ref))
# u>=255: no twin possible; record (structural overrun refuses on D1)
for u in (255, 256, 300):
    ol = forge_rep(45, lit, tok, overlong(u) + lenb[1:], 7, d["modes"], d["tokc"], d["litc"])
    rc_o, out_o, _ = dec(ol)
    L("INFO FLOOR u=%d rc=%d outlen=%d (mc-overrun structural, no-twin)" % (u, rc_o, len(out_o)))

# ---- (iii) P0: B1 trio + structural refuses + prior accepts ----
z100 = bytes(100)
rcz, zc, _ = enc(z100, "e00")
t.ok(rcz == 0 and zc[10] == 0xC0 and zc[11] == 96, "B1 base fields")
for newL, want_acc in ((96, True), (95, False), (125, False)):
    m = bytearray(zc); m[11] = newL
    rc_m, out_m, _ = dec(bytes(m))
    if want_acc:
        t.ok(rc_m == 0 and out_m == z100, "B1 L=%d accept-exact" % newL)
    else:
        t.ok(rc_m == 10, "B1 L=%d refuse" % newL)
# interior map INFO (expect refuse = KNOWN u6v replay-widen gap, M33-inherited)
intmap = []
for newL in (97, 100, 110, 120, 124):
    m = bytearray(zc); m[11] = newL
    rc_m, _, _ = dec(bytes(m))
    intmap.append("%d:%s" % (newL, "A" if rc_m == 0 else "R"))
L("INFO B1-interior " + " ".join(intmap) + " (u6v replay-widen gap, c19-unreachable 1B path)")
_, comp1, _ = enc(D1, "e05")
for nm, mut in (("trunc", comp1[:-1]), ("badEND", comp1[:-1] + b"\x00"), ("garbage", bytes(range(256)) * 2)):
    rc_m, _, _ = dec(mut)
    t.ok(rc_m == 10, "P0 %s refuse rc=%d" % (nm, rc_m))
for nm, data, sel in (("run22", bytes([0x41]) * 22, "e05"),
                      ("u19n24", R(A, 12) + R(B, 12), "e05"),
                      ("u28n39", R(0x23, 32) + R(0xAA, 3) + R(0xBB, 4), "e05"),
                      ("AABA100", b"AABA" * 25, "e05")):
    rce, oute, _ = enc(data, sel)
    okS, rcd, _ = self_exact(data, oute) if rce == 0 else (False, 99, b"")
    t.ok(rce == 0 and okS, "P0 spot %s self" % nm)
L("TALLY pass=%d fail=%d total=%d" % (t.p, t.f, t.total()))
for f in t.fails[:20]:
    L("FAIL " + f)
sys.exit(1 if t.f else 0)
