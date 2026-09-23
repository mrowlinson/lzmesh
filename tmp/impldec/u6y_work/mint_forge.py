#!/usr/bin/env python3
"""u6y task-2: mint natives (frozen enc ONLY, input-minting, no port dec) +
forge exact-R20 B2 battery (replicas + twins + floors) + lane-decode all.
Usage: mint_forge.py <workdir>
Writes vec/*.bin + MANIFEST.txt (idx, kind, key, rawlen). Lane verdicts via
redrive_y separately; compare with check_y.py.
Forge logic transcribed from own-rig round20/b2_durable.py (allowed read)."""
import os, struct, subprocess, sys

WORK = sys.argv[1]
VEC = os.path.join(WORK, "vec")
BIN = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compverify/round20/bin-freeze/port_cli.frozen"
SELS = ["e01", "e05", "e09"]
A, B, X, Y = bytes([0x41]), bytes([0x42]), bytes([0x58]), bytes([0x59])

def run(args, data):
    p = subprocess.run([BIN] + args, input=data, capture_output=True, timeout=120)
    return p.returncode, p.stdout

def enc(data, sel):
    return run(["enc", sel], data)

def u32le(b, o): return struct.unpack_from("<I", b, o)[0]
def u16le(b, o): return struct.unpack_from("<H", b, o)[0]

def parse_single(b):
    tag = b[0]
    if tag == 0x00:
        ds = u32le(b, 1)
        assert len(b) == ds + 6 and b[-1] == 0xFF
        return {"tag": 0, "ds": ds, "total": len(b)}
    if tag == 0x01:
        ds, bo, fo = u32le(b, 1), u16le(b, 5), u16le(b, 7)
        assert len(b) == fo + 11, (len(b), fo)
        assert b[-1] == 0xFF
        modes, tokc, lenc, litc, distc = struct.unpack_from("<HHHHH", b, fo)
        return {"tag": 1, "ds": ds, "bo": bo, "fo": fo, "modes": modes,
                "tokc": tokc, "lenc": lenc, "litc": litc, "distc": distc,
                "total": len(b)}
    raise ValueError(f"bad tag {tag:#x}")

def lane_lens(p):
    m1, m2, m3 = p["modes"]&7, (p["modes"]>>3)&7, (p["modes"]>>6)&7
    m4 = (p["modes"]>>9)&7
    def ln(mode, cnt):
        if cnt == 0: return 0
        if mode == 0: return cnt
        if mode == 1: return 1
        return None
    ll, tl, nl, dl = ln(m1,p["litc"]), ln(m2,p["tokc"]), ln(m3,p["lenc"]), ln(m4,p["distc"])
    if None in (ll,tl,nl,dl): return None
    return ll, tl, nl, dl

def split_lanes(comp, p):
    llens = lane_lens(p)
    if llens is None: return None
    ll, tl, nl, dl = llens
    reg = comp[9:p["bo"]]
    if len(reg) != ll+tl+nl+dl: return None
    lit = reg[:ll]; tok = reg[ll:ll+tl]; ln = reg[ll+tl:ll+tl+nl]; dist = reg[ll+tl+nl:]
    return lit, tok, ln, dist

def rebuild_with_len(comp, p, new_len):
    parts = split_lanes(comp, p)
    assert parts is not None
    lit, tok, _, dist = parts
    new_reg = lit + tok + new_len + dist
    delta = len(new_len) - (p["lenc"] if ((p["modes"]>>6)&7)==0 else 1)
    nbo, nfo = p["bo"]+delta, p["fo"]+delta
    footer = comp[p["fo"]:p["fo"]+10]
    out = bytearray()
    out += comp[0:5] + struct.pack("<H", nbo) + struct.pack("<H", nfo)
    out += new_reg + footer + b"\xff"
    return bytes(out)

def overlong(u):
    return b"\xff" + struct.pack("<I", u)

SHAPES = {
    "FLIP": A*14+X*2+B*14+Y*1,
    "T0": A*9+B*9+bytes([0x43])*9+Y*1,
    "L2R5": A*12+X*1+B*12+Y*2+bytes([0x43])*12+bytes([0x51])*5,
    "u19n24": A*12+B*12,
}

os.makedirs(VEC, exist_ok=True)
man = []
def emit(kind, key, compbytes, rawbytes):
    idx = len(man)
    with open(os.path.join(VEC, f"v{idx:03d}.bin"), "wb") as f:
        f.write(compbytes)
    with open(os.path.join(VEC, f"v{idx:03d}.raw"), "wb") as f:
        f.write(rawbytes)
    man.append((idx, kind, key, len(compbytes), len(rawbytes)))

# natives first (SELF-exact control through lane dec)
NAT = {}
for name, raw in SHAPES.items():
    for sel in SELS:
        rc, comp = enc(raw, sel)
        assert rc == 0, (name, sel, rc)
        NAT[(name, sel)] = comp
        p = parse_single(comp)
        print(f"native {name} {sel}: {len(comp)}B tag={p['tag']}" +
              (f" ds={p['ds']} bo={p['bo']} fo={p['fo']} modes={p['modes']:#06x} "
               f"tok={p['tokc']} len={p['lenc']} lit={p['litc']} dist={p['distc']}" if p["tag"]==1 else f" ds={p['ds']}") +
              f" hex={comp[:16].hex()}",
              flush=True)
        emit("native", f"{name}/{sel}", comp, raw)

# replicas (exact R20 logic)
for name, raw in SHAPES.items():
    for sel in SELS:
        comp = NAT[(name, sel)]
        p = parse_single(comp)
        if p["tag"] != 1: continue
        parts = split_lanes(comp, p)
        if parts is None: continue
        lit, tok, ln, dist = parts
        if len(ln) == 0: continue
        u = ln[0]
        forge = rebuild_with_len(comp, p, overlong(u) + ln[1:])
        fp = parse_single(forge)
        print(f"replica {name} {sel}: u={u:#04x} {len(forge)}B bo={fp['bo']} fo={fp['fo']}", flush=True)
        emit("replica", f"{name}/{sel}/u={u}", forge, raw)

# twins on FLIP e05, u=0..27+254 (exact R20 logic)
raw = SHAPES["FLIP"]
comp = NAT[("FLIP", "e05")]
p = parse_single(comp)
assert p["tag"] == 1
parts = split_lanes(comp, p)
lit, tok, ln, dist = parts
print(f"twin base: native first-len u={ln[0]:#04x}, comp {len(comp)}B", flush=True)
for u in list(range(28)) + [254]:
    twin = rebuild_with_len(comp, p, bytes([u]) + ln[1:])
    ol = rebuild_with_len(comp, p, overlong(u) + ln[1:])
    emit("twin1B", f"u={u}", twin, raw)
    emit("twinOL", f"u={u}", ol, raw)

# floors u>=255 (exact R20 logic)
for u in (255, 256, 0x10000, 0xFFFFFFF6):
    ol = rebuild_with_len(comp, p, overlong(u) + ln[1:])
    emit("floor", f"u={u:#x}", ol, raw)

with open(os.path.join(WORK, "MANIFEST.txt"), "w") as f:
    for idx, kind, key, clen, rlen in man:
        f.write(f"{idx:03d} {kind} {key} clen={clen} rawlen={rlen}\n")
print(f"emitted {len(man)} vectors", flush=True)
