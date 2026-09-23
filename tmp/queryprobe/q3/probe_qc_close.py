#!/usr/bin/env python3
"""QC-close — top-byte-FF vs threshold (3 decodes). Oracle-only."""
import sys, struct
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe')
from oq import verdict

ND = [0]
def dec(blob, alg, ds):
    ND[0] += 1
    st, ret, out = verdict(blob, 0xe00, ds)
    return st, ret, out

S313 = (b"\x01" + struct.pack("<I", 16777216) + struct.pack("<HH", 16, 16) + b"\x41\x07"
       + b"\xff" + struct.pack("<I", 0xFFFFFFFF)
       + struct.pack("<HHHHH", 0x0009, 1, 5, 1, 0) + b"\xff")
DS = 16777216
out = []
for u, pred in [(0xFF000000, "ref-topbyte"), (0xFE000000, "ok-topbyte"), (0x01FFFFFF, "ok-topbyte")]:
    m = bytearray(S313); struct.pack_into("<I", m, 12, u)
    st, ret, o = dec(bytes(m), 0xe05, DS)
    out.append(f"u32=0x{u:08x}: {st} ret={ret} pred={pred}")
out.append(f"TOTAL oracle decodes: {ND[0]}")
txt = '\n'.join(out)
open('/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/q3/res_qc_close.txt', 'w').write(txt + '\n')
print(txt)
