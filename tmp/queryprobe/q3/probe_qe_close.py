#!/usr/bin/env python3
"""QE-close — modes {00,40,80} on oracle's own R=1/R=2 trailing-short emits. Oracle-only."""
import sys, struct
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe')
from oq import verdict, encode

ND = [0]
def dec(blob, alg, ds):
    ND[0] += 1
    st, ret, out = verdict(blob, alg, ds)
    return st, ret, out

out = []
for R in [1, 2]:
    data = bytes([0x23]) * 32 + bytes([0x41, 0x42, 0x43]) + bytes([0x44]) * R
    e = encode(data, 0xe01)
    ds = len(data)
    st0, r0, o0 = dec(e, 0xe01, ds)
    d, bo, fo = struct.unpack_from("<IHH", e, 1)
    out.append(f"R={R} native: {st0} ret={r0} len={len(e)}")
    for mv in [0x0000, 0x0040, 0x0080]:
        m = bytearray(e); struct.pack_into("<H", m, fo, mv)
        st, ret, o = dec(bytes(m), 0xe01, ds)
        extra = (" SAME" if o == o0 else f" DIFF {o.hex()}") if st == "ok" else ""
        out.append(f"  modes=0x{mv:04x}: {st} ret={ret}{extra}")
out.append(f"TOTAL oracle decodes: {ND[0]}")
txt = '\n'.join(out)
open('/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/q3/res_qe_close.txt', 'w').write(txt + '\n')
print(txt)
