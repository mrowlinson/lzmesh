#!/usr/bin/env python3
"""probe_trig2 — L0[8] trigger: any-head-bit2 vs L2-specific (2 decodes, oracle-only)."""
import sys
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe')
from oq import verdict

QP = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/'
b01 = open(QP + 'R8R1-base.bin', 'rb').read()
# s01 + L2=0000 (clear L2 bit2) + L1[0]=04 (set bit2 on another INACTIVE head); active stays L5.
# predict STRICT [01 OK, 03 ..] if any-head-trigger; LOOSE [01 .., 03 OK] if L2-specific.
for v in (0x01, 0x03):
    m = bytearray(b01); m[23] = 0x00; m[21] = 0x04; m[19] = v
    st, _, _ = verdict(bytes(m), 0xe00, 100)
    print(f"  L0[8]=0x{v:02x}: {st}")
