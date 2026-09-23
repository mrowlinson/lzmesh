#!/usr/bin/env python3
"""Q16 runner: 11 vectors (legs u/v/w), alg 0xE01, x2 encodes each.

Clone of run_q15.py pattern. Recipes in-wall only (C/SHUF ex Q11/Q15).
Usage: run_q16.py [u|v|w|all]. Writes res_q16_<leg>.json with
INPUT + OUTPUT hex together. No out-of-wall reads.
"""
import json, os, sys, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + "/..")
import oq

ALG = 0xE01
MASK = 0xFFFFFFFF
HERE = os.path.dirname(os.path.abspath(__file__))

# Q15 e5 golden (ex Q15-ANSWERS L24, in-wall): w0 must reproduce it.
E5_SHA = "7294a0f509c2156d098ecd33cc0ac1017eb7b687a0e3709f5831f3e165db7c4d"

C = bytes(list(range(1, 8)) * 10 + list(range(1, 0x2D)) * 10)
assert len(C) == 510 and len(set(C)) == 44
W1 = bytes([2]) + C[1:]  # 1B flip at index 0: 01 -> 02
assert len(W1) == 510 and len(set(W1)) == 44
SK1 = bytes([1] * 467 + list(range(2, 0x2D)))  # extreme skew
assert len(SK1) == 510 and len(set(SK1)) == 44
SK2 = bytes([1] * 200 + [b for s in range(2, 11) for b in [s] * 8]
            + [b for s in range(11, 0x2D) for b in [s] * 7])  # moderate skew
assert len(SK2) == 510 and len(set(SK2)) == 44, (len(SK2), len(set(SK2)))

VECS = {'w0': C, 'w1': W1, 'sk1': SK1, 'sk2': SK2}
for n in range(40, 47):
    VECS['g%d' % n] = C[:n]
EXPECT = {'w0': (510, 44), 'w1': (510, 44),
          'sk1': (510, 44), 'sk2': (510, 44)}
for n in range(40, 47):
    EXPECT['g%d' % n] = (n, 7)
LEGS = {'u': ['g%d' % n for n in range(40, 47)],
        'v': ['sk1', 'sk2'],
        'w': ['w0', 'w1']}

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
    if name == 'w0':
        rec["e5_golden_match"] = (rec["sha256"] == E5_SHA)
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
            print("%s n=%d u=%d tag=%s out=%d rt=%s modes=%s m=%s tc=%s lc=%s litc=%s dc=%s bo=%s fo=%s body=%s sha=%s%s" % (
                name, r["n"], r["u"], r["tag"], r["outlen"], r["rt_ok"],
                ("0x%04x" % p.get("modes")) if p.get("modes") is not None else "-",
                ("%d%d%d%d" % (p.get("m1", -1), p.get("m2", -1), p.get("m3", -1), p.get("m4", -1))) if p else "-",
                p.get("tc", "-"), p.get("lc", "-"), p.get("litc", "-"), p.get("dc", "-"),
                p.get("bo", "-"), p.get("fo", "-"), r.get("body_len", "-"),
                r["sha256"][:12],
                (" e5match=%s" % r["e5_golden_match"]) if name == 'w0' else ""), flush=True)
        fn = os.path.join(HERE, "res_q16_%s.json" % leg)
        json.dump(out, open(fn, "w"), indent=1)
        print("wrote", fn, flush=True)
    print("encodes this call: %d" % total, flush=True)

if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else "all"
    main(['u', 'v', 'w'] if arg == "all" else [arg])
