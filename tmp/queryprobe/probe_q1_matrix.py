#!/usr/bin/env python3
"""probe_q1_matrix — L0[4] set x active-position matrix + L2[0]-value coupling (oracle-only)."""
import sys
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe')
from oq import verdict

QP = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/'
b01 = open(QP + 'R8R1-base.bin', 'rb').read()

HEADS = {'L1': 21, 'L2': 23, 'L3': 25, 'L4': 27, 'L5': 29, 'L6': 31, 'L7': 33}

def mk(active):
    m = bytearray(b01)
    for nm, p in HEADS.items():
        m[p] = 0x00
    m[HEADS[active]] = 0x02
    return m

print("== L0[4] in {02,06,04,FE,00} x active@{L1..L7} (others-zeroed heads)")
print("   cols: 02 06 04 FE 00")
for lact in ('L1', 'L2', 'L3', 'L4', 'L5', 'L6', 'L7'):
    row = []
    for v in (0x02, 0x06, 0x04, 0xFE, 0x00):
        m = mk(lact); m[15] = v
        st, _, _ = verdict(bytes(m), 0xe00, 100)
        row.append('OK' if st == 'ok' else '..')
    print(f"  {lact}: {row}")

print("\n== L2[0]-value coupling: active@L5 fixed, L2[0] in {00,04,08,0c} x L0[4] in {02,06}")
for l2v in (0x00, 0x04, 0x08, 0x0C):
    row = []
    for v in (0x02, 0x06):
        m = bytearray(b01); m[23] = l2v; m[15] = v
        st, _, _ = verdict(bytes(m), 0xe00, 100)
        row.append('OK' if st == 'ok' else '..')
    print(f"  L2[0]={l2v:#04x}: {row} (cols 02,06)")

print("\n== L5[0]-value coupling: active@L2 (L2[0]=02,L5=00), L5[0] in {00,04,08} x L0[4] in {02,06}")
for l5v in (0x00, 0x04, 0x08):
    row = []
    for v in (0x02, 0x06):
        m = bytearray(b01); m[23] = 0x02; m[29] = l5v; m[15] = v
        st, _, _ = verdict(bytes(m), 0xe00, 100)
        row.append('OK' if st == 'ok' else '..')
    print(f"  L5[0]={l5v:#04x}: {row} (cols 02,06)")
