"""run_q20.py — Q20 probes: j3 re-file + maxlen skew + L5/L9 VIS. oq.py black-box only."""
import sys
import os
import json
import hashlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + "/..")
import oq

HERE = os.path.dirname(os.path.abspath(__file__))
MASK = 0xFFFFFFFF

# --- in-wall recipes (run_q19.py verbatim) ---
C = bytes(list(range(1, 8)) * 10 + list(range(1, 0x2D)) * 10)
assert len(C) == 510 and len(set(C)) == 44


def xs32(state):
    x = state & MASK
    while True:
        x ^= ((x << 13) & MASK)
        x &= MASK
        x ^= (x >> 17)
        x ^= ((x << 5) & MASK)
        x &= MASK
        yield x


def shuf(a, seed):
    a = list(a)
    g = xs32(seed)
    for i in range(len(a) - 1, 0, -1):
        j = next(g) % (i + 1)
        a[i], a[j] = a[j], a[i]
    return bytes(a)


def runs(spec):
    out = bytearray()
    for lo, hi, c in spec:
        for s in range(lo, hi + 1):
            out += bytes([s]) * c
    return bytes(out)


J1 = shuf(runs([(1, 7, 10), (8, 0x2C, 5)]), 7)
J3 = shuf(runs([(1, 7, 80), (8, 0x2C, 40)]), 7)
SK1 = shuf(runs([(1, 7, 200), (8, 0x2C, 10)]), 7)
SK2 = shuf(runs([(1, 3, 400), (4, 0x2C, 10)]), 7)
SK3 = shuf(runs([(1, 1, 800), (2, 0x2C, 10)]), 7)
assert (len(J1), len(J3)) == (255, 2040)
assert (len(SK1), len(SK2), len(SK3)) == (1770, 1610, 1230)
for v in (J1, J3, SK1, SK2, SK3):
    assert len(set(v)) == 44, len(set(v))

VECS = {
    "j": [("J-j3", J3, 0xE01)],
    "m": [("M-sk1", SK1, 0xE01), ("M-sk2", SK2, 0xE01),
          ("M-sk3", SK3, 0xE01)],
    "v": [("V-h1e05", shuf(C, 7), 0xE05), ("V-h1e09", shuf(C, 7), 0xE09),
          ("V-j1e05", J1, 0xE05), ("V-j1e09", J1, 0xE09)],
}


def g(pc, k):
    return pc.get(k) if isinstance(pc, dict) else "?"


def main(only):
    for leg in [leg for leg in "jmv" if leg in only]:
        res = {}
        for name, data, alg in VECS[leg]:
            b1 = oq.encode(data, alg)
            if b1 is None:
                res[name] = {"alg": hex(alg), "n": len(data),
                             "in_hex": data.hex(), "refused": True}
                print(name, "REFUSED", flush=True)
                continue
            try:
                pc = oq.parse_comp(b1)
            except Exception as e:  # noqa: BLE001
                pc = {"parse_error": str(e)}
            try:
                st, ret, out = oq.verdict(b1, alg, len(data))
                rtok = (st == "ok" and out == data)
            except Exception as e:  # noqa: BLE001
                st, rtok = "verdict-err:%s" % e, False
            try:
                b2 = oq.encode(data, alg)
            except Exception:  # noqa: BLE001
                b2 = None
            ident = (b2 == b1) if b2 is not None else False
            bo, fo = g(pc, "bo"), g(pc, "fo")
            lane = ""
            if (isinstance(bo, int) and isinstance(fo, int)
                    and 0 <= bo <= fo <= len(b1)):
                lane = b1[bo:fo].hex()
            rec = {"alg": hex(alg), "n": len(data), "u": len(set(data)),
                   "in_hex": data.hex(), "out_hex": b1.hex(),
                   "outlen": len(b1), "parse": pc, "lane_hex": lane,
                   "verdict": st, "rt_ok": rtok, "rerun_ident": ident,
                   "sha256": hashlib.sha256(b1).hexdigest()}
            res[name] = rec
            m = "".join(str(g(pc, k)) for k in ("m1", "m2", "m3", "m4"))
            print(f"{name}: n={len(data)} u={len(set(data))} alg={hex(alg)} "
                  f"out={len(b1)} modes={g(pc, 'modes')} m={m} "
                  f"tc={g(pc, 'tc')} lc={g(pc, 'lc')} litc={g(pc, 'litc')} "
                  f"dc={g(pc, 'dc')} bo={bo} fo={fo} ib={g(pc, 'ib')} "
                  f"idx={g(pc, 'idx_size')} laneB={len(lane) // 2} "
                  f"rt={'ok' if rtok else 'FAIL'} ident={ident} "
                  f"{rec['sha256'][:12]}", flush=True)
        json.dump(res, open(os.path.join(HERE, "res_q20_%s.json" % leg), "w"),
                  indent=1)
        print("LEG-%s FILED res_q20_%s.json" % (leg, leg), flush=True)


if __name__ == "__main__":
    main(sys.argv[1:] or ["j", "m", "v"])
