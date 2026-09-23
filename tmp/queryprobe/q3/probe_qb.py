#!/usr/bin/env python3
"""QB — narrow skip-iff-unused, ONE script: R8R1 m1 2->0 (noHuff) + index corrupt.
Oracle-only. Writes res_qb.txt."""
import sys, struct
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe')
from oq import verdict

ND = [0]
def dec(blob, alg, ds):
    ND[0] += 1
    st, ret, out = verdict(blob, alg, ds)
    return st, ret, out

e = open('/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/R8R1-base.bin','rb').read()
ds, bo, fo = struct.unpack_from("<IHH", e, 1)
modes, tc, lc, litc, dc = struct.unpack_from("<HHHHH", e, fo)
out = [f"base ds={ds} bo={bo} fo={fo} modes={modes:#x} m1={modes&7} dc={dc}: {dec(e, 0xe00, ds)[0]}"]
# m1 2->0 (Huffman->RAW): modes 0x4a -> 0x48
m = bytearray(e); struct.pack_into("<H", m, fo, modes & ~7)
st, ret, o0 = dec(bytes(m), 0xe00, ds)
out.append(f"m1->0 (modes 0x{modes & ~7:04x}): {st} ret={ret}")
if st == "ok":
    ib = e[fo - 1] >> 3
    idxs = max(4, (7 * ib + 12) >> 3)
    for nm, mods in [("idx0^ff", [(fo - idxs, m[fo - idxs] ^ 0xFF)]),
                     ("idx0=00", [(fo - idxs, 0x00)]),
                     ("idxlast^ff", [(fo - 1, m[fo - 1] ^ 0xFF)])]:
        m2 = bytearray(m)
        for p, v in mods:
            m2[p] = v
        s, r, o = dec(bytes(m2), 0xe00, ds)
        extra = (" SAME" if o == o0 else " DIFF") if s == "ok" else ""
        out.append(f"  corrupt {nm}: {s}{extra}")
else:
    out.append("forge base refused -> narrow skip-iff-unused REMAINS UNTESTED (no natural shape, forge dead)")
out.append(f"TOTAL oracle decodes: {ND[0]}")
txt = '\n'.join(out)
open('/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/q3/res_qb.txt', 'w').write(txt + '\n')
print(txt)
