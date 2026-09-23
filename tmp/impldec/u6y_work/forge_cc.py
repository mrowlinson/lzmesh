#!/usr/bin/env python3
"""u6y T6: count-consistent over-long forges (M35-T5/c19b-style).
Same over-long form FF+u32le (S3.10), but lenc+=4 in footer (grammar-legal:
declared count matches form length). RAW-len shapes only (FLIP, L2R5);
u19n24 (REPEAT-len) + T0 (lenc=0) structurally excluded, documented.
Emits vec-cc/*.bin + MANIFEST-CC.txt. Score with check logic inline.
Usage: forge_cc.py <workdir>
"""
import os, struct, subprocess, sys
WORK = sys.argv[1]
VEC = os.path.join(WORK, "vec-cc")
os.makedirs(VEC, exist_ok=True)
BIN = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compverify/round20/bin-freeze/port_cli.frozen"
SELS = ["e01", "e05", "e09"]
A, B, X, Y = bytes([0x41]), bytes([0x42]), bytes([0x58]), bytes([0x59])

def enc(data, sel):
    p = subprocess.run([BIN, "enc", sel], input=data, capture_output=True, timeout=120)
    return p.returncode, p.stdout

def u32le(b, o): return struct.unpack_from("<I", b, o)[0]
def u16le(b, o): return struct.unpack_from("<H", b, o)[0]

def parse_single(b):
    ds, bo, fo = u32le(b, 1), u16le(b, 5), u16le(b, 7)
    assert b[0] == 1 and len(b) == fo + 11 and b[-1] == 0xFF
    modes, tokc, lenc, litc, distc = struct.unpack_from("<HHHHH", b, fo)
    return {"tag": 1, "ds": ds, "bo": bo, "fo": fo, "modes": modes,
            "tokc": tokc, "lenc": lenc, "litc": litc, "distc": distc, "total": len(b)}

def split_lanes(comp, p):
    m1, m2, m3 = p["modes"]&7, (p["modes"]>>3)&7, (p["modes"]>>6)&7
    m4 = (p["modes"]>>9)&7
    def ln(mode, cnt):
        if cnt == 0: return 0
        if mode == 0: return cnt
        if mode == 1: return 1
        return None
    ll, tl, nl, dl = ln(m1,p["litc"]), ln(m2,p["tokc"]), ln(m3,p["lenc"]), ln(m4,p["distc"])
    assert None not in (ll,tl,nl,dl)
    reg = comp[9:p["bo"]]
    assert len(reg) == ll+tl+nl+dl
    return reg[:ll], reg[ll:ll+tl], reg[ll+tl:ll+tl+nl], reg[ll+tl+nl:]

def rebuild_cc(comp, p, new_len):
    """Count-consistent rebuild: new len-lane + lenc adjusted + bo/fo shift."""
    lit, tok, _, dist = split_lanes(comp, p)
    new_reg = lit + tok + new_len + dist
    old_lan = p["lenc"] if ((p["modes"]>>6)&7)==0 else 1
    delta = len(new_len) - old_lan
    nbo, nfo = p["bo"]+delta, p["fo"]+delta
    modes, tokc, lenc, litc, distc = struct.unpack_from("<HHHHH", comp, p["fo"])
    nlenc = lenc + (len(new_len) - old_lan)
    footer = struct.pack("<HHHHH", modes, tokc, nlenc, litc, distc)
    out = bytearray()
    out += comp[0:5] + struct.pack("<H", nbo) + struct.pack("<H", nfo)
    out += new_reg + footer + b"\xff"
    return bytes(out)

def overlong(u):
    return b"\xff" + struct.pack("<I", u)

SHAPES = {
    "FLIP": A*14+X*2+B*14+Y*1,
    "L2R5": A*12+X*1+B*12+Y*2+bytes([0x43])*12+bytes([0x51])*5,
}
man = []
def emit(kind, key, cb, rb):
    i = len(man)
    open(os.path.join(VEC, f"c{i:03d}.bin"), "wb").write(cb)
    open(os.path.join(VEC, f"c{i:03d}.raw"), "wb").write(rb)
    man.append((i, kind, key, len(cb), len(rb)))

NAT = {}
for name, raw in SHAPES.items():
    for sel in SELS:
        rc, comp = enc(raw, sel)
        assert rc == 0
        NAT[(name, sel)] = comp
        p = parse_single(comp)
        assert ((p["modes"]>>6)&7) == 0, "need RAW len lane"
        parts = split_lanes(comp, p)
        u = parts[2][0]
        forge = rebuild_cc(comp, p, overlong(u) + parts[2][1:])
        fp = parse_single(forge)
        print(f"CC-replica {name} {sel}: u={u:#04x} {len(forge)}B lenc {p['lenc']}->{fp['lenc']} bo={fp['bo']} fo={fp['fo']}", flush=True)
        emit("cc-replica", f"{name}/{sel}/u={u}", forge, raw)

# CC twins on FLIP e05
raw = SHAPES["FLIP"]
comp = NAT[("FLIP", "e05")]
p = parse_single(comp)
ln = split_lanes(comp, p)[2]
for u in list(range(28)) + [254]:
    t1 = rebuild_cc(comp, p, bytes([u]) + ln[1:])   # 1B, counts same (delta 0)
    ol = rebuild_cc(comp, p, overlong(u) + ln[1:])  # OL, lenc+=4
    emit("cc-twin1B", f"u={u}", t1, raw)
    emit("cc-twinOL", f"u={u}", ol, raw)

with open(os.path.join(WORK, "MANIFEST-CC.txt"), "w") as f:
    for i, k, key, cl, rl in man:
        f.write(f"{i:03d} {k} {key} clen={cl} rawlen={rl}\n")
print(f"emitted {len(man)} CC vectors", flush=True)
