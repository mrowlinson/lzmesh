#!/usr/bin/env python3
# run_u7 — OUT_CAP sweep {exact, exact-1, exact/2} on 4 copy-heavy streams.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cells import *

HERE = os.path.dirname(os.path.abspath(__file__))
VEC = os.path.join(HERE, "vec")
log = open(os.path.join(HERE, "logs", "u7.log"), "w")

def emit(s):
    print(s, flush=True); log.write(s + "\n")

STREAMS = {
    "u1L256": os.path.join(VEC, "u1_L256.in"),
    "u2D64k": os.path.join(VEC, "u2_D65536.in"),
    "u3R123": os.path.join(VEC, "u3_R123.in"),
    "u4bmix": os.path.join(VEC, "u4b_mix_e09.enc"),
}
for name, path in STREAMS.items():
    stream = open(path, "rb").read()
    # exact: oversize cap first to learn true size (cap>>exact returns exact)
    ret_big, full = run_dec(stream, 1 << 26, f"u7_{name}_big")
    exact = ret_big
    assert exact > 0, name
    for cap in (exact, exact - 1, exact // 2):
        ret, out = run_dec(stream, cap, f"u7_{name}_{cap}")
        prefix_ok = (out == full[:len(out)]) and len(out) == (ret if ret <= cap else cap)
        emit(f"U7 stream={name} streamlen={len(stream)} exact={exact} cap={cap} "
             f"ret={ret} outlen={len(out)} prefix_ok={int(prefix_ok)} "
             f"out_sha={sha(out) if out else '-'} full_sha={sha(full)}")
log.close()
