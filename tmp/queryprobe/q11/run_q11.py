#!/usr/bin/env python3
"""Q11 runner: 18 skewed/shuffled vectors, alg 0xE01, rt check. No Q9/Q10 reads."""
import json, struct, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + "/..")
import oq

ALG = 0xE01
MASK = 0xFFFFFFFF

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

def stride(C, s):
    n = len(C)
    return bytes(C[(i * s) % n] for i in range(n))

def deal10(C):
    runs = sorted(C)  # stable ascending (ints) == runs
    piles = [runs[t] for t in range(len(runs))]
    P = [[piles[t] for t in range(len(piles)) if t % 10 == p] for p in range(10)]
    out = []
    for p in P:
        out += p
    return bytes(out)

def lcg_xs(seed, n):
    g = xs32(seed)
    return bytes((next(g) >> 16) & 0xFF for _ in range(n))

def runs(spec):
    """spec: list of (lo,hi,count). Hot groups first in given order."""
    out = bytearray()
    for lo, hi, c in spec:
        for s in range(lo, hi + 1):
            out += bytes([s]) * c
    return bytes(out)

# Canonical C: 01..07 x10, then 01..2C x10
C = bytes(list(range(1, 8)) * 10 + list(range(1, 0x2D)) * 10)
assert len(C) == 510, len(C)

VECS = {}
# leg h
VECS['h1'] = shuf(C, 7)
VECS['h2'] = shuf(C, 1234)
VECS['h3'] = shuf(C, 99)
VECS['h4'] = stride(C, 37)
VECS['h5'] = stride(C, 113)
VECS['h6'] = deal10(C)
# leg i (runs hot-first, SHUF(7))
VECS['i1'] = shuf(runs([(1, 0x2C, 11)]), 7)
VECS['i2'] = shuf(runs([(1, 0x0E, 15), (0x0F, 0x2C, 10)]), 7)
VECS['i3'] = shuf(runs([(1, 2, 45), (3, 0x2C, 10)]), 7)
VECS['i4'] = shuf(runs([(1, 2, 66), (3, 0x2C, 9)]), 7)
# leg j (runs hot-first, SHUF(7))
VECS['j1'] = shuf(runs([(1, 7, 10), (8, 0x2C, 5)]), 7)
VECS['j2'] = shuf(runs([(1, 7, 40), (8, 0x2C, 20)]), 7)
VECS['j3'] = shuf(runs([(1, 7, 80), (8, 0x2C, 40)]), 7)
# leg k
VECS['k1'] = shuf(runs([(1, 2, 100), (3, 8, 52)]), 7)
VECS['k2'] = shuf(runs([(1, 1, 92), (2, 0x10, 28)]), 7)
VECS['k3'] = shuf(runs([(1, 8, 14), (9, 0x40, 7)]), 7)
# leg l
VECS['l1'] = shuf(runs([(1, 0x2C, 11)]), 99)
VECS['l2'] = lcg_xs(1, 2048)

EXPECT_N = {'h1':510,'h2':510,'h3':510,'h4':510,'h5':510,'h6':510,
            'i1':484,'i2':510,'i3':510,'i4':510,'j1':255,'j2':1020,'j3':2040,
            'k1':512,'k2':512,'k3':504,'l1':484,'l2':2048}
EXPECT_U = {'h1':44,'h2':44,'h3':44,'h4':44,'h5':44,'h6':44,
            'i1':44,'i2':44,'i3':44,'i4':44,'j1':44,'j2':44,'j3':44,
            'k1':8,'k2':16,'k3':64,'l1':44,'l2':None}

def analyze(name, data):
    n = len(data)
    u = len(set(data))
    assert n == EXPECT_N[name], (name, n)
    if EXPECT_U[name] is not None:
        assert u == EXPECT_U[name], (name, u)
    blob = oq.encode(data, ALG)
    assert blob is not None, (name, "encode-fail")
    st, ret, out = oq.verdict(blob, ALG, n)
    rt = (st == "ok" and out == data)
    tag = blob[0]
    kind = "COMP" if tag == 0x01 else ("RAW?" if tag in (0x00,) else "tag%02x" % tag)
    rec = {"vec": name, "n": n, "u": u, "tag": "%02x" % tag, "kind": kind,
           "outlen": len(blob), "hex": blob.hex(), "rt_ok": rt,
           "dec_len": ret, "store_n6": n + 6}
    if tag == 0x01:
        p = oq.parse_comp(blob)
        if isinstance(p, dict):
            rec["parse"] = p
            fo = p.get("fo")
            if fo is not None and len(blob) >= fo + 10:
                rec["counts_hex"] = blob[fo:fo + 10].hex()
                rec["tail_hex"] = blob[fo:min(len(blob), fo + 12)].hex()
            # body region: header(9) .. fo-1 (idx byte at fo-1), counts at fo
            if fo is not None and fo > 9:
                rec["body_hex"] = blob[9:fo - 1].hex()
                rec["idx_byte"] = "%02x" % blob[fo - 1]
                rec["body_len"] = (fo - 1) - 9
    else:
        # non-COMP: dump head/tail for framing inspection
        rec["head16"] = blob[:16].hex()
    return rec

def main(which):
    out = {}
    for name in which:
        r = analyze(name, VECS[name])
        out[name] = r
        p = r.get("parse", {})
        print("%s n=%d u=%d tag=%s kind=%s out=%d rt=%s modes=%s m=%s tc=%s lc=%s litc=%s dc=%s bo=%s fo=%s" % (
            name, r["n"], r["u"], r["tag"], r["kind"], r["outlen"], r["rt_ok"],
            ("0x%04x" % p.get("modes")) if p.get("modes") is not None else "-",
            ("%d%d%d%d" % (p.get("m1", -1), p.get("m2", -1), p.get("m3", -1), p.get("m4", -1))) if p else "-",
            p.get("tc", "-"), p.get("lc", "-"), p.get("litc", "-"), p.get("dc", "-"),
            p.get("bo", "-"), p.get("fo", "-")), flush=True)
    tag = "".join(sorted(which))
    fn = os.path.join(os.path.dirname(os.path.abspath(__file__)), "res_q11_%s.json" % (
        "h" if set(which) == set("h%d" % i for i in range(1, 7)) else
        "ijk" if set(which) == set("i%d" % i for i in range(1, 5)) | set("j%d" % i for i in range(1, 4)) | set("k%d" % i for i in range(1, 4)) else
        "l" if set(which) == {"l1", "l2"} else tag))
    json.dump(out, open(fn, "w"), indent=1)
    print("wrote", fn, flush=True)

if __name__ == "__main__":
    legs = {"h": ["h%d" % i for i in range(1, 7)],
            "ijk": ["i%d" % i for i in range(1, 5)] + ["j%d" % i for i in range(1, 4)] + ["k%d" % i for i in range(1, 4)],
            "l": ["l1", "l2"]}
    main(legs[sys.argv[1]])
