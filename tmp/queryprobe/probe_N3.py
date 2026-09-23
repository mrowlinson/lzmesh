#!/usr/bin/env python3
"""probe_N3 — p100 L0 dump + L0[4] sweep shape (N-rule last attempt, oracle-only)."""
import sys, struct
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe')
from oq import verdict, encode

data = bytes((i % 8) + 65 for i in range(100))
e = encode(data, 0xe00)
ds, bo, fo = struct.unpack_from("<IHH", e, 1)
ib = e[fo - 1] >> 3
idxs = max(4, (7 * ib + 12) >> 3)
idx = e[fo - idxs:fo]
u = int.from_bytes((idx + b'\0\0\0')[:4], 'little')
fs = [(u >> (ib * k)) & ((1 << ib) - 1) for k in range(7)]
pay = fo - idxs - bo
lanes = fs + [pay - sum(fs)]
L0 = e[bo:bo + lanes[0]]
print(f"L0 ({lanes[0]}B): {L0.hex()}")
print(f"L0[4]=0x{L0[4]:02x} pc={bin(L0[4]).count('1')} L0[5]=0x{L0[5]:02x} pc={bin(L0[5]).count('1')}")
acc = []
for v in range(256):
    m = bytearray(e); m[bo + 4] = v
    st, _, _ = verdict(bytes(m), 0xe00, ds)
    if st == "ok":
        acc.append(v)
pcs = sorted(set(bin(v).count('1') for v in acc))
print(f"L0[4] sweep: n={len(acc)} popcounts={pcs}")
print('vals:', ' '.join('0x%02x' % v for v in acc[:40]), '...' if len(acc) > 40 else '')
