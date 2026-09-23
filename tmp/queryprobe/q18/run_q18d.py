"""run_q18d.py — Q18 follow-up leg (d). Rig: oq.py black-box only."""
import sys
import json
import hashlib

sys.path.insert(0, "..")
sys.path.insert(0, ".")
import oq
from run_q18 import Cext, enc, g

VECS = [("d1", Cext(3072), 0xE01), ("d2", Cext(4096), 0xE05)]


def main():
    res = {}
    for name, data, alg in VECS:
        b1 = enc(data, alg)
        pc = oq.parse_comp(b1)
        v = oq.verdict(b1, alg, len(data))
        vst = v[0] if isinstance(v, tuple) else str(v)
        vdec = (bytes(v[2]).hex() if isinstance(v, tuple) and len(v) > 2
                and isinstance(v[2], (bytes, bytearray)) else None)
        rtok = (vst == "ok" and vdec == data.hex())
        b2 = enc(data, alg)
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
    json.dump(res, open("res_q18_d.json", "w"), indent=1)
    print("LEG-d FILED res_q18_d.json", flush=True)


if __name__ == "__main__":
    main()
