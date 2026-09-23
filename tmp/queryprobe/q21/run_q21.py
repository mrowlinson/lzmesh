"""run_q21.py — Q21 probes: sk1-neighborhood + steep-skew-dc0 + i1 L5/L9. oq.py black-box only."""
import sys
import os
import json
import hashlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + "/..")
import oq

HERE = os.path.dirname(os.path.abspath(__file__))
MASK = 0xFFFFFFFF


# --- in-wall recipes (run_q20.py + run_q11.py verbatim) ---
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


def stride(a, s):
    n = len(a)
    return bytes(a[(i * s) % n] for i in range(n))


def runs(spec):
    out = bytearray()
    for lo, hi, c in spec:
        for s in range(lo, hi + 1):
            out += bytes([s]) * c
    return bytes(out)


SK1R = runs([(1, 7, 200), (8, 0x2C, 10)])
SK1D = runs([(1, 7, 250), (8, 0x2C, 10)])
SK1E = runs([(1, 7, 300), (8, 0x2C, 10)])
SK2R = runs([(1, 3, 400), (4, 0x2C, 10)])
SK3R = runs([(1, 1, 800), (2, 0x2C, 10)])
I1 = shuf(runs([(1, 0x2C, 11)]), 7)
assert (len(SK1R), len(SK1D), len(SK1E)) == (1770, 2120, 2470)
assert (len(SK2R), len(SK3R), len(I1)) == (1610, 1230, 484)

VECS = {
    "s": [("S-sk1b", shuf(SK1R, 99), 0xE01),
          ("S-sk1c", shuf(SK1R, 1234), 0xE01),
          ("S-sk1d", shuf(SK1D, 7), 0xE01),
          ("S-sk1e", shuf(SK1E, 7), 0xE01)],
    "t": [("T-sk2s", stride(SK2R, 37), 0xE01),
          ("T-sk3s", stride(SK3R, 37), 0xE01),
          ("T-sk2b", shuf(SK2R, 99), 0xE01)],
    "v": [("V-i1e05", I1, 0xE05), ("V-i1e09", I1, 0xE09)],
}
for leg in VECS.values():
    for _, data, _ in leg:
        assert len(set(data)) == 44, len(set(data))


def g(pc, k):
    return pc.get(k) if isinstance(pc, dict) else "?"


def main(only):
    for leg in [leg for leg in "stv" if leg in only]:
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
        json.dump(res, open(os.path.join(HERE, "res_q21_%s.json" % leg), "w"),
                  indent=1)
        print("LEG-%s FILED res_q21_%s.json" % (leg, leg), flush=True)


if __name__ == "__main__":
    main(sys.argv[1:] or ["s", "t", "v"])
