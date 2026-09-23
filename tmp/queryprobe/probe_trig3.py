#!/usr/bin/env python3
"""probe_trig3 — T scope: head-only vs whole-lane (2 decodes, oracle-only)."""
import sys
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe')
from oq import verdict

QP = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/'
b01 = open(QP + 'R8R1-base.bin', 'rb').read()
# s01 + L2=(00,04): head bit2 CLEAR, tail bit2 SET. STRICT [01 OK,03 ..] => whole-lane; LOOSE => head-only.
for v in (0x01, 0x03):
    m = bytearray(b01); m[23] = 0x00; m[24] = 0x04; m[19] = v
    st, _, _ = verdict(bytes(m), 0xe00, 100)
    print(f"  L0[8]=0x{v:02x}: {st}")
