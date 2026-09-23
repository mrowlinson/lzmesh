#!/usr/bin/env python3
"""QC-pin — pin exact u32 low-byte boundary (6 decodes). Oracle-only."""
import sys, struct
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe')
from oq import verdict

ND = [0]
S313 = (b"\x01" + struct.pack("<I", 16777216) + struct.pack("<HH", 16, 16) + b"\x41\x07"
       + b"\xff" + struct.pack("<I", 0xFFFFFFFF)
       + struct.pack("<HHHHH", 0x0009, 1, 5, 1, 0) + b"\xff")
DS = 16777216
out = []
for xx in [0xC0, 0xE0, 0xF0, 0xF8, 0xF9, 0xFA]:
    m = bytearray(S313); struct.pack_into("<I", m, 12, 0xFFFFFF00 | xx)
    ND[0] += 1
    st, ret, o = verdict(bytes(m), 0xe05, DS)
    out.append(f"u32=0xffffff{xx:02x}: {st} ret={ret}")
out.append(f"TOTAL oracle decodes: {ND[0]}")
txt = '\n'.join(out)
open('/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/q3/res_qc_pin.txt', 'w').write(txt + '\n')
print(txt)
