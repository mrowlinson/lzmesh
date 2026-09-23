"""run_q18.py — Q18 corrected-shape probes. Rig: oq.py black-box only."""
import sys
import json
import hashlib

sys.path.insert(0, "..")
import oq


def Cext(n):
    r = bytearray()
    for i in range(n):
        if i < 77:
            r.append((i % 7) + 1)
        elif i < 114:
            r.append(i - 77 + 8)
        else:
            r.append(((i - 114) % 44) + 1)
    return bytes(r)


def VIS(n):
    return bytes((i % 95) + 0x20 for i in range(n))


VECS = {
    "a": [("a1", Cext(256), 0xE01), ("a2", Cext(510), 0xE01),
          ("a3", Cext(1024), 0xE01), ("a4", Cext(2048), 0xE01)],
    "b": [("b1", b"\x2a" * 64, 0xE01), ("b2", b"\x00" * 128, 0xE01),
          ("b3", b"AB" * 64, 0xE01)],
    "c": [("c1", Cext(1024), 0xE05), ("c2", Cext(1024), 0xE09),
          ("c3", VIS(1024), 0xE05)],
}


def enc(data, alg):
    r = oq.encode(data, alg)
    if r is None:
        return None
    if isinstance(r, tuple):
        for e in r:
            if isinstance(e, (bytes, bytearray)):
                return bytes(e)
        return None
    return bytes(r)


def g(pc, k):
    return pc.get(k) if isinstance(pc, dict) else "?"


def main(only):
    for leg in [l for l in "abc" if l in only]:
        res = {}
        for name, data, alg in VECS[leg]:
            try:
                b1 = enc(data, alg)
            except Exception as e:  # noqa: BLE001
                res[name] = {"error": "enc1:%s" % e}
                print(name, "ENC-ERR", e, flush=True)
                continue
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
                v = oq.verdict(b1, alg, len(data))
                vst = v[0] if isinstance(v, tuple) else str(v)
                vdec = (bytes(v[2]).hex() if isinstance(v, tuple)
                        and len(v) > 2
                        and isinstance(v[2], (bytes, bytearray)) else None)
                rtok = (vst == "ok" and vdec == data.hex())
            except Exception as e:  # noqa: BLE001
                vst, rtok = "verdict-err:%s" % e, False
            try:
                b2 = enc(data, alg)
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
                   "verdict": vst, "rt_ok": rtok, "rerun_ident": ident,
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
        json.dump(res, open("res_q18_%s.json" % leg, "w"), indent=1)
        print("LEG-%s FILED res_q18_%s.json" % (leg, leg), flush=True)


if __name__ == "__main__":
    main(sys.argv[1:] or ["a", "b", "c"])
