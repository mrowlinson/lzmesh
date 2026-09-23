#!/usr/bin/env python3
"""QC-bisect — u32=0xFFFFFFxx boundary (4 decodes). Oracle-only."""
import sys, struct
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe')
from oq import verdict

ND = [0]
S313 = (b"\x01" + struct.pack("<I", 16777216) + struct.pack("<HH", 16, 16) + b"\x41\x07"
       + b"\xff" + struct.pack("<I", 0xFFFFFFFF)
       + struct.pack("<HHHHH", 0x0009, 1, 5, 1, 0) + b"\xff")
DS = 16777216
out = []
for xx in [0x01, 0x7F, 0x80, 0xFB, 0xFC]:
    m = bytearray(S313); struct.pack_into("<I", m, 12, 0xFFFFFF00 | xx)
    ND[0] += 1
    st, ret, o = verdict(bytes(m), 0xe05, DS)
    out.append(f"u32=0xffffff{xx:02x}: {st} ret={ret}")
out.append(f"TOTAL oracle decodes: {ND[0]}")
txt = '\n'.join(out)
open('/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/q3/res_qc_bisect.txt', 'w').write(txt + '\n')
print(txt)
