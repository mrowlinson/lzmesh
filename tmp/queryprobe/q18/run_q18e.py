"""run_q18e.py — Q18 leg (e): CT-recipe recovery test. Rig: oq.py black-box."""
import sys
import json
import hashlib

sys.path.insert(0, "..")
sys.path.insert(0, ".")
import oq
from run_q18 import Cext, enc, g

# Theory: Q17 CT(n) tiles C[0:128] (tc ~= n/128 across y4096/4097/5000/
# 65000/65536: 32/32/38/510/514). e1 predicts y4096-ident:
# out=162 modes=0x490 m=0222 tc=32 lc=57 litc=46 dc=31 bo=55 fo=151
# sha256=673f193f9767d3414ac51aafb67e6e09da3c5b44ea92729e81fa2c97e15430d8
TILE = Cext(128)
VECS = [("e1", TILE * 32, 0xE01)]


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
    json.dump(res, open("res_q18_e.json", "w"), indent=1)
    print("LEG-e FILED res_q18_e.json", flush=True)


if __name__ == "__main__":
    main()
