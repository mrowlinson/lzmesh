#!/usr/bin/env python3
"""probe_q1_lanes — per-lane head/tail sweeps + stability + output diffs."""
import sys
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe')
from oq import verdict

QP = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/'
base = open(QP + 'R8R1-base.bin', 'rb').read()
_, _, BOUT = verdict(base, 0xe00, 100)
# lanes: L0=[11,21) L1=[21,23) L2=[23,25) L3=[25,27) L4=[27,29) L5=[29,31) L6=[31,33) L7=[33,35)
LANES = {'L1': (21, 23), 'L2': (23, 25), 'L3': (25, 27), 'L4': (27, 29),
         'L5': (29, 31), 'L6': (31, 33), 'L7': (33, 35)}


def sweep(b, pos):
    acc = []
    for v in range(256):
        m = bytearray(b)
        m[pos] = v
        st, ret, out = verdict(bytes(m), 0xe00, 100)
        if st == "ok":
            acc.append(v)
    return acc


def pat(acc):
    # low-2-bit histogram of accepts
    h = [sum(1 for v in acc if (v & 3) == k) for k in range(4)]
    return h


print("== lane head/tail sweeps (base byte, n_acc, low2-histogram [00,01,10,11])")
for name, (a, e) in LANES.items():
    for pos in range(a, e):
        acc = sweep(base, pos)
        print(f"{name}[{pos - a}]@{pos} base=0x{base[pos]:02x} acc={len(acc)} hist={pat(acc)}")
print()
print("== byte29 sweep stability under byte28 variants")
for b28 in (0x00, 0x01, 0x02, 0xFF):
    m = bytearray(base)
    m[28] = b28
    acc = sweep(bytes(m), 29)
    print(f"b28=0x{b28:02x} -> b29 acc={len(acc)} hist={pat(acc)}")
print()
print("== accepted-b29 output diff positions (vs base out, 100B)")
b = bytearray(base)
for v in (0x01, 0x02, 0x05, 0x06, 0x09, 0x42, 0x82, 0xC2):
    b[29] = v
    st, ret, out = verdict(bytes(b), 0xe00, 100)
    nz = [i for i in range(100) if out[i] != BOUT[i]] if st == "ok" else None
    print(f"b29=0x{v:02x} {st} ndiff={len(nz) if nz is not None else '-'} pos={nz[:24] if nz is not None else ''}")
