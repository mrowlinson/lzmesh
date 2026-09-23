#!/usr/bin/env python3
"""u6z R19-EXACT rebuild: transcribe round19/b2_census.py forge method EXACT
(shape_inputs + overlong + forge_rep with lenc+4), mint natives via frozen
enc e05 input-only, gate pins vs B2-CENSUS.txt + COMPVERIFY-R19 §2, emit
vec-r19/ (CC set + frozen-count mirror set) + MANIFEST-R19.txt.
Usage: r19_rebuild.py <workdir>"""
import os, struct, subprocess, sys

WORK = sys.argv[1]
VEC = os.path.join(WORK, "vec-r19")
os.makedirs(VEC, exist_ok=True)
BIN = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compverify/round20/bin-freeze/port_cli.frozen"
A, B, X, Y, Z, W, V, U, P = 0x41, 0x42, 0x58, 0x59, 0x5A, 0x57, 0x56, 0x55, 0x50
R = lambda c, n: bytes([c]) * n

def enc(data, sel):
    p = subprocess.run([BIN, "enc", sel], input=data, capture_output=True, timeout=120)
    return p.returncode, p.stdout

# ---- EXACT transcription of b2_census.py ----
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
# ---- end transcription ----

def parse(b, strict=True):
    assert b[0] == 1 and b[-1] == 0xFF
    ds, bo, fo = struct.unpack_from("<IHH", b, 1)
    assert len(b) == fo + 11, (len(b), fo)
    modes, tokc, lenc, litc, distc = struct.unpack_from("<HHHHH", b, fo)
    assert modes == 0, f"need modes0 got {modes:#x}"
    lit = b[9:9 + litc]; tok = b[9 + litc:9 + litc + tokc]; ln = b[9 + litc + tokc:bo]
    if strict:
        assert len(ln) == lenc, (len(ln), lenc)
    return {"ds": ds, "bo": bo, "fo": fo, "modes": modes, "tokc": tokc,
            "lenc": lenc, "litc": litc, "distc": distc,
            "lit": lit, "tok": tok, "len": ln}

# R19-record pins (B2-CENSUS.txt INFO + §2 sizes)
PINS = {
    "D1":   {"size": 31, "len": "140002",   "lenc": 3, "litc": 5, "raw": 45},
    "D2":   {"size": 32, "len": "140002",   "lenc": 3, "litc": 6, "raw": 46},
    "D3":   {"size": 36, "len": "0a000a02", "lenc": 4, "litc": 9, "raw": 47},
    "D4":   {"size": 37, "len": "14001402", "lenc": 4, "litc": 10, "raw": 68},
    "D5":   {"size": 33, "len": "140014",   "lenc": 3, "litc": 7, "raw": 65},
    "FLIP": {"size": 31, "len": "040004",   "lenc": 3, "litc": 5, "raw": 31},
}

man = []
def emit(kind, key, cb, rb):
    i = len(man)
    open(os.path.join(VEC, f"r{i:03d}.bin"), "wb").write(cb)
    open(os.path.join(VEC, f"r{i:03d}.raw"), "wb").write(rb)
    man.append((i, kind, key, len(cb), len(rb)))

NAT = {}
for name, data in shape_inputs():
    assert len(data) == PINS[name]["raw"], (name, len(data))
    rc, comp = enc(data, "e05")
    assert rc == 0, (name, rc)
    d = parse(comp)
    pin = PINS[name]
    ok = (len(comp) == pin["size"] and d["len"].hex() == pin["len"]
          and d["lenc"] == pin["lenc"] and d["litc"] == pin["litc"]
          and d["bo"] == d["fo"] and d["ds"] == len(data) and d["distc"] == 0
          and d["modes"] == 0)
    print(f"native {name}: {len(comp)}B ds={d['ds']} bo=fo={d['bo']} "
          f"len={d['len'].hex()} lenc={d['lenc']} litc={d['litc']} tokc={d['tokc']} "
          f"PIN-{'OK' if ok else 'MISMATCH ***'}", flush=True)
    assert ok, f"pin gate failed for {name}"
    NAT[name] = (data, comp, d)
    emit("r19native", f"{name}/e05", comp, data)

# CC replicas (R19 lines 51-52: new_lenc = lenc+4)
for name, data in shape_inputs():
    _, comp, d = NAT[name]
    v0 = d["len"][0]
    assert v0 != 0xFF
    rep = forge_rep(len(data), d["lit"], d["tok"], overlong(v0) + d["len"][1:],
                    d["lenc"] + 4, d["modes"], d["tokc"], d["litc"])
    dp = parse(rep)
    assert len(rep) == len(comp) + 4 and dp["lenc"] == d["lenc"] + 4
    print(f"CC-replica {name}: u={v0:#04x} {len(rep)}B lenc {d['lenc']}->{dp['lenc']}", flush=True)
    emit("r19cc-replica", f"{name}/u={v0}", rep, data)

# Frozen-count mirror replicas (R20-method: lenc unchanged)
for name, data in shape_inputs():
    _, comp, d = NAT[name]
    v0 = d["len"][0]
    rep = forge_rep(len(data), d["lit"], d["tok"], overlong(v0) + d["len"][1:],
                    d["lenc"], d["modes"], d["tokc"], d["litc"])
    dp = parse(rep, strict=False)
    assert len(rep) == len(comp) + 4 and dp["lenc"] == d["lenc"]
    emit("r19fz-replica", f"{name}/u={v0}", rep, data)
print("frozen-mirror replicas: 6 emitted", flush=True)

# Twins on D1 (R19 lines 63-80: OL lenc=7, twin lenc=3, ds=45)
D1data, _, dd = NAT["D1"]
lit, tok, lenb = dd["lit"], dd["tok"], dd["len"]
TWIN_U = [0, 1, 2, 7, 8, 14, 16, 18, 19, 20, 21, 27, 254]
assert len(D1data) == 45
for u in TWIN_U:
    ol = forge_rep(45, lit, tok, overlong(u) + lenb[1:], 7, dd["modes"], dd["tokc"], dd["litc"])
    tw = forge_rep(45, lit, tok, bytes([u]) + lenb[1:], 3, dd["modes"], dd["tokc"], dd["litc"])
    assert parse(ol)["lenc"] == 7 and parse(tw)["lenc"] == 3
    emit("r19cc-twin1B", f"u={u}", tw, D1data)
    emit("r19cc-twinOL", f"u={u}", ol, D1data)
# Frozen-count mirror twins (OL lenc=3, R20-method)
for u in TWIN_U:
    ol = forge_rep(45, lit, tok, overlong(u) + lenb[1:], 3, dd["modes"], dd["tokc"], dd["litc"])
    tw = forge_rep(45, lit, tok, bytes([u]) + lenb[1:], 3, dd["modes"], dd["tokc"], dd["litc"])
    emit("r19fz-twin1B", f"u={u}", tw, D1data)
    emit("r19fz-twinOL", f"u={u}", ol, D1data)
print(f"twins: {len(TWIN_U)} CC pairs + {len(TWIN_U)} frozen pairs", flush=True)

# Floors (R19 lines 82-85: OL lenc=7)
for u in (255, 256, 300):
    ol = forge_rep(45, lit, tok, overlong(u) + lenb[1:], 7, dd["modes"], dd["tokc"], dd["litc"])
    emit("r19cc-floor", f"u={u}", ol, D1data)

with open(os.path.join(WORK, "MANIFEST-R19.txt"), "w") as f:
    for i, k, key, cl, rl in man:
        f.write(f"{i:03d} {k} {key} clen={cl} rawlen={rl}\n")
print(f"emitted {len(man)} R19 vectors", flush=True)

# Cross-check: R19 FLIP CC-replica must equal u6y vec-cc c001 (same transform)
r19flip = open(os.path.join(VEC, "r011.bin"), "rb").read()
u6yflip = open(os.path.join(WORK, "vec-cc", "c001.bin"), "rb").read()
print("XCHECK R19-FLIP-CC vs u6y-c001:", "BYTE-IDENTICAL" if r19flip == u6yflip else "DIFFER ***")
