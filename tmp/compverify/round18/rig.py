#!/usr/bin/env python3
"""R18 rig: port_cli driver + COMP framing parser + shape builders.
DUT = frozen bin-freeze/port_cli-m34. No oracle, no lane contact."""
import os, struct, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
PORT = os.path.join(HERE, "bin-freeze", "port_cli-m34")
IODIR = os.path.join(HERE, "tmp_io")
os.makedirs(IODIR, exist_ok=True)

BYTES = {"A": 0x41, "B": 0x42, "C": 0x43, "V": 0x56, "W": 0x57,
         "X": 0x58, "Y": 0x59, "Z": 0x5A}

def runs(spec):
    """spec = list[(letter, count)] -> bytes."""
    out = bytearray()
    for letter, count in spec:
        out += bytes([BYTES[letter]]) * count
    return bytes(out)

def alt(pattern, n):
    """tile letter-pattern to length n."""
    out = bytearray()
    i = 0
    while len(out) < n:
        out.append(BYTES[pattern[i % len(pattern)]])
        i += 1
    return bytes(out)

def _run(args, data, env_cap=None):
    inp = os.path.join(IODIR, "in.bin")
    outp = os.path.join(IODIR, "out.bin")
    with open(inp, "wb") as f:
        f.write(data)
    env = dict(os.environ)
    if env_cap is not None:
        env["DECODE_SIZE"] = str(env_cap)
    with open(inp, "rb") as fin, open(outp, "wb") as fout:
        p = subprocess.run([PORT] + args, stdin=fin, stdout=fout,
                           stderr=subprocess.DEVNULL)
    with open(outp, "rb") as f:
        out = f.read()
    return p.returncode, out

def enc(data, sel):
    """sel in e00/e01/e05/e09. Returns (rc, bytes)."""
    return _run(["enc", sel], data)

def dec(data, cap=None):
    """Selector-blind decode (level arg required by CLI arity, use e05)."""
    return _run(["dec", "e05"], data, env_cap=cap)

def parse_comp(b, n):
    """Single-block COMP structural parse. Returns dict with ok flags."""
    r = {"ok": False, "total": len(b)}
    if len(b) < 12 or b[0] != 0x01:
        r["err"] = "tag/len"
        return r
    ds, = struct.unpack_from("<I", b, 1)
    bo, = struct.unpack_from("<H", b, 5)
    fo, = struct.unpack_from("<H", b, 7)
    r.update(tag=b[0], ds=ds, bo=bo, fo=fo)
    if ds != n:
        r["err"] = "ds!=n"; return r
    if not (bo >= 9): r["err"] = "C4"; return r
    if not (bo <= fo): r["err"] = "C5"; return r
    if not (fo < ds): r["err"] = "C6"; return r
    if len(b) != fo + 11: r["err"] = "len!=fo+11"; return r
    if b[fo + 10] != 0xFF: r["err"] = "END"; return r
    modes, tokc, lenc, litc, distc = struct.unpack_from("<HHHHH", b, fo)
    r.update(modes=modes, tokc=tokc, lenc=lenc, litc=litc, distc=distc)
    if tokc == 0: r["err"] = "C8"; return r
    if tokc > ds: r["err"] = "C9"; return r
    if lenc > ds: r["err"] = "C10"; return r
    if litc > ds: r["err"] = "C11"; return r
    if distc > tokc: r["err"] = "C12"; return r
    # TIER-2: pre-ff outpos <= n  <=> total <= n+1
    if len(b) > n + 1: r["err"] = "TIER2"; return r
    r["ok"] = True
    return r

def is_raw_n6(b, n):
    return (len(b) == n + 6 and len(b) >= 7 and b[0] == 0x00 and
            struct.unpack_from("<I", b, 1)[0] == n and b[-1] == 0xFF)

def selfexact(data, comp):
    rc, out = dec(comp)
    return rc == 0 and out == data
