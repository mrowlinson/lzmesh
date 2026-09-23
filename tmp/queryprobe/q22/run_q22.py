"""run_q22.py — Q22 probes: sk1 seed sweep + sub-25:1 skews. oq.py black-box only."""
import sys
import os
import json
import hashlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + "/..")
import oq

HERE = os.path.dirname(os.path.abspath(__file__))
MASK = 0xFFFFFFFF


# --- in-wall recipes (run_q21.py verbatim) ---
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


SK1R = runs([(1, 7, 200), (8, 0x2C, 10)])
SK21 = runs([(1, 7, 210), (8, 0x2C, 10)])
SK22 = runs([(1, 7, 220), (8, 0x2C, 10)])
SK23 = runs([(1, 7, 230), (8, 0x2C, 10)])
SK24 = runs([(1, 7, 240), (8, 0x2C, 10)])
assert len(SK1R) == 1770
assert (len(SK21), len(SK22), len(SK23), len(SK24)) == (1840, 1910, 1980, 2050)

VECS = {
    "s": [("S-sk1f%d" % sd, shuf(SK1R, sd), 0xE01)
          for sd in (3, 17, 42, 777, 31337)],
    "m": [("M-sk21", shuf(SK21, 7), 0xE01),
          ("M-sk22", shuf(SK22, 7), 0xE01),
          ("M-sk23", shuf(SK23, 7), 0xE01),
          ("M-sk24", shuf(SK24, 7), 0xE01)],
}
for leg in VECS.values():
    for _, data, _ in leg:
        assert len(set(data)) == 44, len(set(data))


def g(pc, k):
    return pc.get(k) if isinstance(pc, dict) else "?"


def main(only):
    for leg in [leg for leg in "sm" if leg in only]:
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
        json.dump(res, open(os.path.join(HERE, "res_q22_%s.json" % leg), "w"),
                  indent=1)
        print("LEG-%s FILED res_q22_%s.json" % (leg, leg), flush=True)


if __name__ == "__main__":
    main(sys.argv[1:] or ["s", "m"])
