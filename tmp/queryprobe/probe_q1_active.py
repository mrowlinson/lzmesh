#!/usr/bin/env python3
"""probe_q1_active — exactly-one-active-tag tests + (L4,L5) low2 map + s07p L1 (oracle-only)."""
import sys
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe')
from oq import verdict
import subprocess

QP = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/'
b01 = open(QP + 'R8R1-base.bin', 'rb').read()

def t(b, raw=100):
    st, ret, _ = verdict(bytes(b), 0xe00, raw)
    return f"{st}/{ret}"

print("== s01-base active-tag manipulations (L4=L4[0]@27, L5=L5[0]@29)")
base = bytearray(b01)
tests = {
    'base(L4=00,L5=02)': {},
    'no-active(L4=00,L5=00)': {29: 0x00},
    'two-active(L4=02,L5=02)': {27: 0x02},
    'two-active(L4=01,L5=02)': {27: 0x01},
    'swap-active(L4=02,L5=00)': {27: 0x02, 29: 0x00},
    'swap-active(L4=01,L5=00)': {27: 0x01, 29: 0x00},
    'L4=03,L5=00': {27: 0x03, 29: 0x00},
    'L4=00,L5=01': {29: 0x01},
    'L4=00,L5=03': {29: 0x03},
    'second-active-L1(L1=02)': {21: 0x02},
    'second-active-L2(L2=06)': {23: 0x06},
    'second-active-L3(L3=01)': {25: 0x01},
    'second-active-L6(L6=02)': {31: 0x02},
    'second-active-L7(L7=02)': {33: 0x02},
    'move-active-L5->L2(L5=00,L2=02)': {29: 0x00, 23: 0x02},
    'move-active-L5->L3(L5=00,L3=02)': {29: 0x00, 25: 0x02},
    'move-active-L5->L6(L5=00,L6=02)': {29: 0x00, 31: 0x02},
    'move-active-L5->L1(L5=00,L1=02)': {29: 0x00, 21: 0x02},
}
for name, ch in tests.items():
    m = bytearray(base)
    for k, v in ch.items():
        m[k] = v
    print(f"  {name}: {t(m)}")

print("\n== (L4[0]&3 x L5[0]&3) map, high bits 0, s01 context")
for a in range(4):
    row = []
    for c in range(4):
        m = bytearray(base); m[27] = a; m[29] = c
        st, _, _ = verdict(bytes(m), 0xe00, 100)
        row.append('OK' if st == 'ok' else '..')
    print(f"  L4={a}: {row}  (cols L5=0..3)")
