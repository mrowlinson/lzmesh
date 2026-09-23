#!/usr/bin/env python3
"""Q15 runner: 7 vectors (legs p/q/r/s/t), alg 0xE01, x2 encodes each.

Recipes copied exactly from run_q11.py (Q11 round filial).
Usage: run_q15.py [p|q|r|s|t|all]. Writes res_q15_<leg>.json with
INPUT + OUTPUT hex together. No Q7/Q9/Q10/pack reads.
"""
import json, os, sys, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + "/..")
import oq

ALG = 0xE01
MASK = 0xFFFFFFFF
HERE = os.path.dirname(os.path.abspath(__file__))

def xs32(state):
    x = state & MASK
    while True:
        x ^= ((x << 13) & MASK); x &= MASK
        x ^= (x >> 17)
        x ^= ((x << 5) & MASK); x &= MASK
        yield x

def shuf(a, seed):
    a = list(a)
    g = xs32(seed)
    for i in range(len(a) - 1, 0, -1):
        j = next(g) % (i + 1)
        a[i], a[j] = a[j], a[i]
    return bytes(a)

C = bytes(list(range(1, 8)) * 10 + list(range(1, 0x2D)) * 10)
assert len(C) == 510 and len(set(C)) == 44
BLOCK51 = bytes([b for s in range(1, 8) for b in (s, s)] + list(range(8, 0x2D)))
assert len(BLOCK51) == 51 and len(set(BLOCK51)) == 44

VECS = {
    'e5':  C,
    'h1':  shuf(C, 7),
    'r43': C[:43],
    'd8':  bytes(list(range(1, 9)) * 63),
    'd9':  bytes(list(range(1, 10)) * 56),
    't5a': BLOCK51,
    't5b': bytes(list(range(1, 52)) * 10),
}
EXPECT = {'e5': (510, 44), 'h1': (510, 44), 'r43': (43, 7),
          'd8': (504, 8), 'd9': (504, 9), 't5a': (51, 44),
          't5b': (510, 51)}
LEGS = {'p': ['e5'], 'q': ['h1'], 'r': ['r43'], 's': ['d8', 'd9'],
        't': ['t5a', 't5b']}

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
           "rt_ok": rt, "dec_len": ret, "store_n6": n + 6,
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
            print("%s n=%d u=%d tag=%s out=%d rt=%s modes=%s m=%s tc=%s lc=%s litc=%s dc=%s bo=%s fo=%s body=%s sha=%s" % (
                name, r["n"], r["u"], r["tag"], r["outlen"], r["rt_ok"],
                ("0x%04x" % p.get("modes")) if p.get("modes") is not None else "-",
                ("%d%d%d%d" % (p.get("m1", -1), p.get("m2", -1), p.get("m3", -1), p.get("m4", -1))) if p else "-",
                p.get("tc", "-"), p.get("lc", "-"), p.get("litc", "-"), p.get("dc", "-"),
                p.get("bo", "-"), p.get("fo", "-"), r.get("body_len", "-"),
                r["sha256"][:12]), flush=True)
        fn = os.path.join(HERE, "res_q15_%s.json" % leg)
        json.dump(out, open(fn, "w"), indent=1)
        print("wrote", fn, flush=True)
    print("encodes this call: %d" % total, flush=True)

if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else "all"
    main(['p', 'q', 'r', 's', 't'] if arg == "all" else [arg])
