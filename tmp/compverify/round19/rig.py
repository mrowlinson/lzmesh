#!/usr/bin/env python3
"""R19 shared rig: frozen port_cli black-box + framing parse. No oracle."""
import os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
CLI = os.path.join(HERE, "bin-freeze", "port_cli")
SELS = ["e01", "e05", "e09"]

def run_cli(args, data, env_extra=None):
    env = dict(os.environ)
    if env_extra:
        env.update(env_extra)
    p = subprocess.run([CLI] + args, input=data, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE, env=env, timeout=60)
    return p.returncode, p.stdout, p.stderr

def enc(data, sel):
    return run_cli(["enc", sel], data)  # rc, out, err

def dec(data, sel="e05"):
    return run_cli(["dec", sel], data)

def u16(b):
    return b[0] | (b[1] << 8)

def u32(b):
    return b[0] | (b[1] << 8) | (b[2] << 16) | (b[3] << 24)

def parse_comp(out):
    """Parse no-Huffman COMP. Returns dict or raises ValueError."""
    d = {}
    d["size"] = len(out)
    d["tag"] = out[0]
    if d["tag"] != 0x01:
        raise ValueError("tag %02x not COMP" % d["tag"])
    d["ds"] = u32(out[1:5])
    d["bo"] = u16(out[5:7])
    d["fo"] = u16(out[7:9])
    fo = d["fo"]
    if len(out) != fo + 11:
        raise ValueError("size %d != fo+11 %d" % (len(out), fo + 11))
    f = out[fo:fo + 10]
    d["modes"] = u16(f[0:2])
    d["tokc"] = u16(f[2:4])
    d["lenc"] = u16(f[4:6])
    d["litc"] = u16(f[6:8])
    d["distc"] = u16(f[8:10])
    d["end"] = out[fo + 10]
    if d["end"] != 0xFF:
        raise ValueError("END %02x" % d["end"])
    d["lit"] = out[9:9 + d["litc"]]
    rest = out[9 + d["litc"]:fo]
    d["toklen"] = rest
    # unfolded split valid iff modes==0 (no REPEAT folds)
    if d["modes"] == 0:
        if len(rest) < d["tokc"]:
            raise ValueError("toklen %d < tokc %d" % (len(rest), d["tokc"]))
        d["tok"] = rest[:d["tokc"]]
        d["len"] = rest[d["tokc"]:]
        if len(d["len"]) != d["lenc"]:
            raise ValueError("lenlane %d != lenc %d" % (len(d["len"]), d["lenc"]))
    else:
        d["tok"] = None
        d["len"] = None
    return d

def check_raw(out, n):
    """RAW n+6 structural check. Returns dict or raises."""
    if out[0] != 0x00:
        raise ValueError("tag %02x not RAW" % out[0])
    if len(out) != n + 6:
        raise ValueError("RAW size %d != n+6 %d" % (len(out), n + 6))
    if u32(out[1:5]) != n:
        raise ValueError("RAW ds %d != n %d" % (u32(out[1:5]), n))
    if out[-1] != 0xFF:
        raise ValueError("RAW END %02x" % out[-1])
    if out[5:5 + n] != RAW_DATA_HOLDER[0]:
        raise ValueError("RAW payload mismatch")
    return {"tag": 0, "size": len(out), "ds": n}

RAW_DATA_HOLDER = [b""]

def self_exact(data, comp, sel_dec="e05"):
    rc, out, _ = dec(comp, sel_dec)
    return (rc == 0 and out == data, rc, out)

def R(b, n):
    return bytes([b]) * n

class Tally:
    def __init__(self):
        self.p = 0
        self.f = 0
        self.fails = []
    def ok(self, cond, msg):
        if cond:
            self.p += 1
        else:
            self.f += 1
            self.fails.append(msg)
    def total(self):
        return self.p + self.f
