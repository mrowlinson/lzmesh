#!/usr/bin/env python3
"""amortrun — cell generator + encode + parse driver. terse.
U1 recipe: P(L distinct A0+i) + CC*(d-L) + P + DD*200. control flips last byte 2nd P.
"""
import os, subprocess, sys
H = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/amortcost'
ENC = H + '/amortenc'
PARSE = H + '/amortparse.py'

def gen_u1(L, d):
    P = bytes(0xA0 + i for i in range(L))
    data = P + bytes([0xCC]) * (d - L) + P + bytes([0xDD]) * 200
    ctrl = bytearray(data)
    # flip last byte of 2nd P (offset d+L-1)
    ctrl[d + L - 1] ^= 0xFF
    return bytes(data), bytes(ctrl)

def enc(inb, name):
    pin = f'{H}/{name}.bin'; pout = f'{H}/{name}.lz'
    open(pin, 'wb').write(inb)
    r = subprocess.run([ENC, pin, pout, 'E05'], capture_output=True, text=True)
    return pin, pout, r.stdout.strip() + ' ' + r.stderr.strip()

def parse(pout):
    r = subprocess.run([sys.executable, PARSE, pout], capture_output=True, text=True)
    return r.stdout

if __name__ == '__main__':
    for L, d in [(3, 4095), (3, 4096)]:
        pb, cb = gen_u1(L, d)
        _, po, pr = enc(pb, f'rep_L{L}d{d}_p')
        _, co, cr = enc(cb, f'rep_L{L}d{d}_c')
        print(f'=== L{L} d{d} probe {pr}')
        print(parse(po))
        print(f'=== L{L} d{d} ctrl {cr}')
        print(parse(co))
