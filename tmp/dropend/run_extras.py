#!/usr/bin/env python3
import subprocess, os

D = os.path.dirname(os.path.abspath(__file__))
BIN = os.path.join(D, 'dropend')

def dec(stream, srclen, cap, orig=None):
    cmd = [BIN, 'dec', os.path.join(D, stream), str(srclen), str(cap)]
    if orig:
        cmd.append(os.path.join(D, orig))
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        return f"ERR:{p.stderr.strip()}"
    return p.stdout.strip()

M1 = 's_m300k_a4.bin'; O1 = 'in_m300k_a4.bin'
M1_LAST_OFF = 85479          # offset of last block (block5)
M1_PRE_DS = 307200 - 21038   # ds of blocks 0..4 = 286162
S1 = 's_s100.bin'; OS1 = 'in_s100.bin'
S2 = 's_s5k.bin'; OS2 = 'in_s5k.bin'

print("E2 cut-at-last-block-start srclen=85479 (blocks0-4 complete, no END):")
for cap in (M1_PRE_DS-1, M1_PRE_DS, M1_PRE_DS+1, 307200):
    print(f"  cap={cap}: {dec(M1, M1_LAST_OFF, cap, O1)}")

print("E3 cut-inside-last-block srclen=85579 (+100 into block5):")
for cap in (M1_PRE_DS, M1_PRE_DS+50, 307200):
    print(f"  cap={cap}: {dec(M1, M1_LAST_OFF+100, cap, O1)}")

print("E3b cut-inside-last-block srclen=85480 (+1, tag only):")
for cap in (M1_PRE_DS, M1_PRE_DS+1, 307200):
    print(f"  cap={cap}: {dec(M1, M1_LAST_OFF+1, cap, O1)}")

print("E4 S1-single-comp srclen=74 mid-block cap stop:")
for cap in (1, 50, 99, 100):
    print(f"  cap={cap}: {dec(S1, 74, cap, OS1)}")

print("E5 S2-single-raw short-header probes:")
for srclen, cap in ((4, 1053576), (5, 1053576), (5, 5000), (6, 1053576), (6, 1)):
    print(f"  srclen={srclen} cap={cap}: {dec(S2, srclen, cap, OS2)}")

print("E6 determinism spot re-run:")
print(f"  S1 notail cap=100a: {dec(S1, 74, 100)}")
print(f"  S1 notail cap=100b: {dec(S1, 74, 100)}")
print(f"  M1 notail cap=fb a: {dec(M1, 91802, 16536)}")
print(f"  M1 notail cap=fb b: {dec(M1, 91802, 16536)}")
print(f"  S2 notail cap=ds a: {dec(S2, 5005, 5000)}")
print(f"  S2 notail cap=ds b: {dec(S2, 5005, 5000)}")
