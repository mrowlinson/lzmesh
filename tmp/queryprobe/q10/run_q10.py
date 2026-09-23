#!/usr/bin/env python3
"""Q10 runner: legs d (alleq hunt), e5 (repeats-first, self-contained),
f (periodic), g (entropy control). e1-e4,e6 need Q9-ANSWERS (wall-forbidden).
Usage: run_q10.py d|e5|f|g|all"""
import sys, os, json, struct, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + "/..")
from oq import encode, verdict, parse_comp

ALG = 0xE01
Q10 = os.path.dirname(os.path.abspath(__file__))

def one(name, data):
    b = encode(data, ALG)
    if b is None:
        return {"name": name, "n": len(data), "err": "encode-None"}
    st, ret, out = verdict(b, ALG, len(data))
    r = {"name": name, "n": len(data),
         "sha_in12": hashlib.sha256(bytes(data)).hexdigest()[:12],
         "tag": b[0], "outlen": len(b),
         "kind": "RAW" if b[0] == 0x00 else ("COMP" if b[0] == 0x01 else "END/OTHER"),
         "rt": "ok" if (st == "ok" and out == bytes(data)) else "MISMATCH(%s,%s)" % (st, ret),
         "hex": b.hex()}
    if b[0] == 0x01:
        p = parse_comp(b)
        r["comp"] = p if isinstance(p, dict) else {"parse_err": p}
    elif b[0] == 0x00 and len(b) >= 5:
        ds = struct.unpack_from("<I", b, 1)[0]
        r["raw_ds"] = ds
        r["raw_verbatim"] = (len(b) == len(data) + 6 and b[5:5+len(data)] == bytes(data) and b[-1] == 0xFF)
    return r

def leg_d():
    vecs = []
    ns = [12,14,16,18,20,22,24,26,28,30,32,40,48,56,64]
    for i, n in enumerate(ns, 1):
        vecs.append(("d%02d" % i, bytes([0x41]) * n))
    vecs.append(("d16", bytes([0x00]) * 16))
    vecs.append(("d17", bytes([0x00]) * 48))
    return [one(nm, d) for nm, d in vecs]

def leg_e5():
    # e3 multiset repeats-first: 01..07 x10 first, then 01..2C x10 = 510B
    data = bytes(range(0x01, 0x08)) * 10 + bytes(range(0x01, 0x2D)) * 10
    assert len(data) == 510
    return [one("e5", data)]

def leg_f():
    return [
        one("f1", bytes([0x41, 0x42]) * 256),
        one("f2", bytes([0x41, 0x42, 0x43, 0x44]) * 128),
        one("f3", bytes(range(0x10)) * 32),
        one("f4", bytes([0x41]) * 256 + bytes([0x42]) * 256),
    ]

def leg_g():
    x = 1
    lcg = bytearray()
    for _ in range(512):
        x = (1103515245 * x + 12345) % (2 ** 31)
        lcg.append((x >> 16) & 0xFF)
    return [
        one("g1", bytes(range(256)) * 2),
        one("g2", bytes(range(256)) * 8),
        one("g3", bytes(lcg)),
    ]

LEGS = {"d": leg_d, "e5": leg_e5, "f": leg_f, "g": leg_g}

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    legs = LEGS if which == "all" else {which: LEGS[which]}
    for ln, fn in legs.items():
        res = fn()
        with open(os.path.join(Q10, "res_q10%s.json" % ln), "w") as f:
            json.dump(res, f, indent=1)
        for r in res:
            extra = ""
            if r.get("kind") == "COMP" and isinstance(r.get("comp"), dict):
                c = r["comp"]
                extra = " ds=%s bo=%s fo=%s modes=%04x m=%s%s%s%s tc=%s lc=%s litc=%s dc=%s end=%s" % (
                    c.get("ds"), c.get("bo"), c.get("fo"), c.get("modes", 0),
                    c.get("m1"), c.get("m2"), c.get("m3"), c.get("m4"),
                    c.get("tc"), c.get("lc"), c.get("litc"), c.get("dc"), c.get("end_ok"))
            print("%s n=%d tag=%02x %s outlen=%d rt=%s%s" % (
                r["name"], r["n"], r.get("tag", -1), r.get("kind"), r.get("outlen"), r.get("rt"), extra))
