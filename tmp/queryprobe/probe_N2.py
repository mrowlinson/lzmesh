#!/usr/bin/env python3
"""probe_N2 — period100 (ds=100, lanes 6/5B): active count discriminates N-rule (oracle-only)."""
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
print(f"ds={ds} bo={bo} fo={fo} ib={ib} lanes={lanes} (ds-rule->N=1, lane-len-rule->N=2)")
cur = bo + lanes[0]
nact = 0
for k in range(1, 8):
    pos = cur
    acc = []
    for v in range(256):
        m = bytearray(e); m[pos] = v
        st, _, _ = verdict(bytes(m), 0xe00, ds)
        if st == "ok":
            acc.append(v)
    h = [sum(1 for v in acc if (v & 3) == k) for k in range(4)]
    act = (h == [0, 64, 64, 0])
    nact += act
    print(f"  L{k}[0]@{pos} base=0x{e[pos]:02x} n={len(acc)} hist={h} {'ACTIVE' if act else ''}")
    cur += lanes[k]
print(f"N = {nact}")
