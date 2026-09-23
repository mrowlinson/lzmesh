"""run_q19.py — Q19 HUF-byte probes. Rig: oq.py black-box only."""
import sys
import os
import json
import hashlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + "/..")
import oq

HERE = os.path.dirname(os.path.abspath(__file__))
MASK = 0xFFFFFFFF

# --- in-wall recipes (run_q11.py verbatim + run_q17.py CT) ---
C = bytes(list(range(1, 8)) * 10 + list(range(1, 0x2D)) * 10)
assert len(C) == 510 and len(set(C)) == 44


def CT(n):
    return (C * ((n + 509) // 510))[:n]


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


def stride(c, s):
    n = len(c)
    return bytes(c[(i * s) % n] for i in range(n))


def runs(spec):
    out = bytearray()
    for lo, hi, c in spec:
        for s in range(lo, hi + 1):
            out += bytes([s]) * c
    return bytes(out)


J1 = shuf(runs([(1, 7, 10), (8, 0x2C, 5)]), 7)
J2 = shuf(runs([(1, 7, 40), (8, 0x2C, 20)]), 7)
J4 = shuf(runs([(1, 7, 160), (8, 0x2C, 80)]), 7)
J5 = shuf(runs([(1, 7, 320), (8, 0x2C, 160)]), 7)
assert (len(J1), len(J2), len(J4), len(J5)) == (255, 1020, 4080, 8160)
assert len(set(J1)) == len(set(J2)) == len(set(J4)) == len(set(J5)) == 44

VECS = {
    "h": [("H-y4096", CT(4096), 0xE01), ("H-h1", shuf(C, 7), 0xE01),
          ("H-h4", stride(C, 37), 0xE01), ("H-j1", J1, 0xE01),
          ("H-j2", J2, 0xE01)],
    "s": [("S-ct1024", CT(1024), 0xE01), ("S-ct2048", CT(2048), 0xE01)],
    "l": [("L-h1e05", shuf(C, 7), 0xE05), ("L-h1e09", shuf(C, 7), 0xE09),
          ("L-y4096e05", CT(4096), 0xE05), ("L-y4096e09", CT(4096), 0xE09)],
    "b": [("B-j4", J4, 0xE01), ("B-j5", J5, 0xE01)],
}


def g(pc, k):
    return pc.get(k) if isinstance(pc, dict) else "?"


def main(only):
    for leg in [leg for leg in "hslb" if leg in only]:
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
        json.dump(res, open(os.path.join(HERE, "res_q19_%s.json" % leg), "w"),
                  indent=1)
        print("LEG-%s FILED res_q19_%s.json" % (leg, leg), flush=True)


if __name__ == "__main__":
    main(sys.argv[1:] or ["h", "s", "l", "b"])
