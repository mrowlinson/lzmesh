#!/usr/bin/env python3
"""R20 rig: black-box port_cli driver + framing parser. Frozen binary only."""
import os, struct, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
BIN = os.path.join(HERE, "bin-freeze", "port_cli.frozen")
SCRATCH = os.path.join(HERE, "scratch")
SELS = ["e01", "e05", "e09"]

def run(args, data):
    p = subprocess.run([BIN] + args, input=data, capture_output=True, timeout=120)
    return p.returncode, p.stdout

def enc(data, sel):
    return run(["enc", sel], data)

def dec(data, sel="e05"):
    return run(["dec", sel], data)

def u32le(b, o): return struct.unpack_from("<I", b, o)[0]
def u16le(b, o): return struct.unpack_from("<H", b, o)[0]

def parse_single(b):
    """Parse single-block COMP or RAW. Returns dict or raises ValueError."""
    if len(b) < 1: raise ValueError("empty")
    tag = b[0]
    if tag == 0x00:
        if len(b) < 6: raise ValueError("short raw")
        ds = u32le(b, 1)
        if len(b) != ds + 6: raise ValueError(f"raw len {len(b)} != ds+6 {ds+6}")
        if b[-1] != 0xFF: raise ValueError("raw no END")
        return {"tag": 0, "ds": ds, "total": len(b)}
    if tag == 0x01:
        if len(b) < 10: raise ValueError("short comp header")
        ds, bo, fo = u32le(b, 1), u16le(b, 5), u16le(b, 7)
        if len(b) != fo + 11: raise ValueError(f"comp len {len(b)} != fo+11 {fo+11}")
        if b[-1] != 0xFF: raise ValueError("comp no END")
        modes, tokc, lenc, litc, distc = struct.unpack_from("<HHHHH", b, fo)
        return {"tag": 1, "ds": ds, "bo": bo, "fo": fo, "modes": modes,
                "tokc": tokc, "lenc": lenc, "litc": litc, "distc": distc,
                "total": len(b)}
    raise ValueError(f"bad tag {tag:#x}")

def self_exact(raw, comp, dsel="e05"):
    rc, out = dec(comp, dsel)
    return rc == 0 and out == raw, rc, len(out)

def emit_all(raw):
    """enc across e01/e05/e09. Returns {sel: (rc, out)}."""
    return {s: enc(raw, s) for s in SELS}

def pinsel_ident(em):
    outs = [em[s][1] for s in SELS]
    return outs[0] == outs[1] == outs[2]

def fmt_hex(b, n=64):
    h = b[:n].hex()
    return " ".join(h[i:i+2] for i in range(0, len(h), 2)) + ("..." if len(b) > n else "")
