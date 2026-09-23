#!/usr/bin/env python3
"""Q17 runner: 13 vectors (legs x/y/z), alg 0xE01, x2 encodes each.

Clone of run_q16.py pattern. Recipes in-wall only (C ex Q16 basis).
Usage: run_q17.py [x|y|z|all]. Writes res_q17_<leg>.json with
INPUT + OUTPUT hex together. No out-of-wall reads.
"""
import json, os, sys, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + "/..")
import oq

ALG = 0xE01
HERE = os.path.dirname(os.path.abspath(__file__))

C = bytes(list(range(1, 8)) * 10 + list(range(1, 0x2D)) * 10)
assert len(C) == 510 and len(set(C)) == 44

def CT(n):
    return (C * ((n + 509) // 510))[:n]

Z1 = C[:-1] + bytes([1])      # tail flip 2C -> 01, u stays 44
Z2 = bytes([0xFF]) + C[1:]    # new symbol at [0], u = 45
assert len(Z1) == 510 and len(set(Z1)) == 44
assert len(Z2) == 510 and len(set(Z2)) == 45

VECS = {'z1': Z1, 'z2': Z2}
EXPECT = {'z1': (510, 44), 'z2': (510, 45)}
for n in (32, 34, 36, 38, 48, 50):
    VECS['x%d' % n] = C[:n]
    EXPECT['x%d' % n] = (n, 7)
for n in (4096, 4097, 5000, 65000, 65536):
    VECS['y%d' % n] = CT(n)
    EXPECT['y%d' % n] = (n, 44)
LEGS = {'x': ['x%d' % n for n in (32, 34, 36, 38, 48, 50)],
        'y': ['y%d' % n for n in (4096, 4097, 5000, 65000, 65536)],
        'z': ['z1', 'z2']}

def analyze(name, data):
    n, u = len(data), len(set(data))
    assert (n, u) == EXPECT[name], (name, n, u)
    b1 = oq.encode(data, ALG)
    assert b1 is not None, (name, "encode-fail")
    b2 = oq.encode(data, ALG)
    assert b2 is not None, (name, "rerun-fail")
    assert b1 == b2, (name, "NONDETERMINISM")
    st, ret, out = oq.verdict(b1, ALG, n)
    rt = (st == "ok" and out == data)
    tag = b1[0]
    rec = {"vec": name, "n": n, "u": u, "tag": "%02x" % tag,
           "outlen": len(b1), "in_hex": data.hex(), "hex": b1.hex(),
           "rt_ok": rt, "dec_len": ret,
           "sha256": hashlib.sha256(b1).hexdigest(),
           "rerun_ident": True, "encodes": 2}
    if tag == 0x01:
        p = oq.parse_comp(b1)
        if isinstance(p, dict):
            rec["parse"] = p
            fo = p.get("fo")
            if fo is not None and len(b1) >= fo + 10:
                rec["counts_hex"] = b1[fo:fo + 10].hex()
            if fo is not None and fo > 9:
                rec["body_hex"] = b1[9:fo - 1].hex()
                rec["idx_byte"] = "%02x" % b1[fo - 1]
                rec["body_len"] = (fo - 1) - 9
            bl = p.get("blklen")
            if bl is not None:
                rec["multiblock"] = len(b1) > bl + 1
    else:
        rec["head16"] = b1[:16].hex()
    return rec

def main(legs):
    total = 0
    for leg in legs:
        out = {}
        for name in LEGS[leg]:
            r = analyze(name, VECS[name])
            out[name] = r
            total += 2
            p = r.get("parse", {})
            print("%s n=%d u=%d tag=%s out=%d rt=%s modes=%s m=%s tc=%s lc=%s litc=%s dc=%s bo=%s fo=%s body=%s blklen=%s multi=%s sha=%s" % (
                name, r["n"], r["u"], r["tag"], r["outlen"], r["rt_ok"],
                ("0x%04x" % p.get("modes")) if p.get("modes") is not None else "-",
                ("%d%d%d%d" % (p.get("m1", -1), p.get("m2", -1), p.get("m3", -1), p.get("m4", -1))) if p else "-",
                p.get("tc", "-"), p.get("lc", "-"), p.get("litc", "-"), p.get("dc", "-"),
                p.get("bo", "-"), p.get("fo", "-"), r.get("body_len", "-"),
                p.get("blklen", "-"), r.get("multiblock", "-"),
                r["sha256"][:12]), flush=True)
        fn = os.path.join(HERE, "res_q17_%s.json" % leg)
        json.dump(out, open(fn, "w"), indent=1)
        print("wrote", fn, flush=True)
    print("encodes this call: %d" % total, flush=True)

if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else "all"
    main(['x', 'y', 'z'] if arg == "all" else [arg])
