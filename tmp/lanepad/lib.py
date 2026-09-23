#!/usr/bin/env python3
"""lanepad lib: block walk + lane index parse (per 02 Part A S2/S3.3), harness wrapper."""
import json, os, struct, subprocess, sys, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
HARNESS = os.path.join(HERE, "harness")

def run_harness(args):
    p = subprocess.run([HARNESS] + args, capture_output=True, text=True, cwd=HERE)
    return p

def harness_info():
    p = run_harness(["info"])
    return p.stdout + p.stderr

def enc_bytes(data: bytes, sel=0xE05):
    inp = os.path.join(HERE, "_t_in.bin")
    outp = os.path.join(HERE, "_t_out.bin")
    with open(inp, "wb") as f:
        f.write(data)
    p = run_harness(["enc", "%X" % sel, inp, outp])
    ret = None
    for tok in p.stdout.split():
        if tok.startswith("ret="):
            ret = int(tok.split("=")[1])
    enc = b""
    if ret and ret > 0:
        with open(outp, "rb") as f:
            enc = f.read()
    return enc, p.stdout + p.stderr

def dec_bytes(enc: bytes, dstcap: int):
    inp = os.path.join(HERE, "_t_din.bin")
    outp = os.path.join(HERE, "_t_dout.bin")
    with open(inp, "wb") as f:
        f.write(enc)
    p = run_harness(["dec", inp, outp, str(dstcap)])
    ret = None
    for tok in p.stdout.split():
        if tok.startswith("ret="):
            ret = int(tok.split("=")[1])
    dec = b""
    if ret and ret > 0:
        try:
            with open(outp, "rb") as f:
                dec = f.read()
        except FileNotFoundError:
            dec = b""
    return ret if ret is not None else 0, dec, p.stdout + p.stderr

def block_walk(enc: bytes):
    """returns (blocks, terminator_pos, ok). blocks: list of dicts."""
    blocks = []
    pos = 0
    n = len(enc)
    while pos < n:
        tag = enc[pos]
        if tag == 0xFF:
            return blocks, pos, True
        elif tag == 0x00:
            if pos + 5 > n:
                return blocks, pos, False
            ds = struct.unpack_from("<I", enc, pos + 1)[0]
            blocks.append({"tag": 0, "pos": pos, "ds": ds, "bo": None, "fo": None, "len": 5 + ds})
            pos += 5 + ds
        elif tag == 0x01:
            if pos + 9 > n:
                return blocks, pos, False
            ds = struct.unpack_from("<I", enc, pos + 1)[0]
            bo = struct.unpack_from("<H", enc, pos + 5)[0]
            fo = struct.unpack_from("<H", enc, pos + 7)[0]
            blocks.append({"tag": 1, "pos": pos, "ds": ds, "bo": bo, "fo": fo, "len": fo + 10})
            pos += fo + 10
        else:
            return blocks, pos, False
    return blocks, pos, False

def parse_comp_block(enc: bytes, b):
    """parse footer + bitstream lane index. mutates b with details. returns b."""
    pos = b["pos"]; bo = b["bo"]; fo = b["fo"]
    n = len(enc)
    out = dict(b)
    out["ok"] = False
    out["err"] = ""
    if pos + fo + 10 > n:
        out["err"] = "footer past end"
        return out
    flags, tok, lenc, litc, disc = struct.unpack_from("<HHHHH", enc, pos + fo)
    out.update({"flags": flags, "tokc": tok, "lenc": lenc, "litc": litc, "disc": disc,
                "modes": [(flags >> (3*i)) & 7 for i in range(4)]})
    rs = fo - bo
    out["region_size"] = rs
    if rs == 0:
        out["ib"] = None; out["isz"] = 0; out["pay"] = 0
        out["lanes"] = []
        out["ok"] = True
        return out
    if rs < 0:
        out["err"] = "neg region"
        return out
    last = enc[pos + fo - 1]
    ib = last >> 3
    out["ib"] = ib
    out["last_byte"] = last
    if ib < 1 or ib > 23:
        out["err"] = "ib %d out of range" % ib
        out["lanes"] = []
        return out
    isz = max(4, (7*ib + 12)//8)
    out["isz"] = isz
    if rs <= isz:
        out["err"] = "region<=isz"
        out["lanes"] = []
        return out
    pay = rs - isz
    out["pay"] = pay
    # index bytes at region offset pay..pay+isz-1
    idx_off = pos + bo + pay
    # read 7 fields LSB-first
    lens = []
    for i in range(7):
        bitpos = i*ib
        bytepos = bitpos // 8
        shift = bitpos % 8
        # load u32le
        if idx_off + bytepos + 4 > n + 64:
            pass
        v = 0
        for k in range(4):
            ai = idx_off + bytepos + k
            byte = enc[ai] if 0 <= ai < n else 0
            v |= byte << (8*k)
        f = (v >> shift) & ((1 << ib) - 1) if ib < 32 else 0
        lens.append(f)
    s7 = sum(lens)
    lane7 = pay - s7
    lens.append(lane7)
    out["lane_lens"] = lens
    lanes = []
    off = 0
    for i, L in enumerate(lens):
        lanes.append({"i": i, "start": off, "len": L,
                      "abs_start": pos + bo + off})
        off += L
    out["lanes"] = lanes
    out["lane7_implicit"] = lane7
    out["ok"] = True
    return out

def total_decoded(blocks):
    return sum(b["ds"] for b in blocks)

def hexbytes(b: bytes):
    return " ".join("%02x" % x for x in b)

if __name__ == "__main__":
    print(harness_info())
