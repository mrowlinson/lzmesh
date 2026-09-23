#!/usr/bin/env python3
"""QA-form — class/pinning form closers (4 decodes). Oracle-only."""
import sys, struct
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe')
from oq import verdict, encode

ND = [0]
def dec(blob, ds):
    ND[0] += 1
    st, ret, out = verdict(blob, 0xe00, ds)
    return st, ret, out

def parse_lanes(e):
    ds, bo, fo = struct.unpack_from("<IHH", e, 1)
    ib = e[fo - 1] >> 3
    idxs = max(4, (7 * ib + 12) >> 3)
    idx = e[fo - idxs:fo]
    u = int.from_bytes((idx + b'\0' * 8)[:8], 'little')
    fs = [(u >> (ib * k)) & ((1 << ib) - 1) for k in range(7)]
    pay = fo - idxs - bo
    return ds, bo, fo, ib, idx, fs + [pay - sum(fs)]

def heads(e, lanes, bo):
    cur = bo + lanes[0]; hp = []
    for k in range(1, 8):
        hp.append(cur); cur += lanes[k]
    return hp

out = []
r8 = open('/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/R8R1-base.bin','rb').read()
ru = encode(bytes(65 if i < 50 else 66 for i in range(100)), 0xe00)
ds, bo, fo, ib, idx, lanes = parse_lanes(ru)
ds8, bo8, fo8, ib8, idx8, lanes8 = parse_lanes(r8)
hp = heads(ru, lanes, bo)
hp8 = heads(r8, lanes8, bo8)
# (a) runs100+L0[8]=02, L5=02+L1even+L2even: {01,10}/N=1->ok else ref
m = bytearray(ru); m[bo+8] = 0x02; m[hp[4]] = 0x02; m[hp[0]] = 0x00; m[hp[1]] = 0x80
out.append(f"(a) ru+02 L5=10-only: {dec(bytes(m), ds)[0]} (ok=>cls0110/N=1)")
# (b) runs100+L0[8]=02, L1=03+L2even: bit0free/N=1->ok; low2cls01->ref
m = bytearray(ru); m[bo+8] = 0x02; m[hp[0]] = 0x03; m[hp[1]] = 0x80
out.append(f"(b) ru+02 L1=11-only: {dec(bytes(m), ds)[0]} (ok=>bit0free/N=1; ref=>low2cls01)")
# (c) R8R1+L0[8]=00, L5->01 (odd on L5, bit1 1->0): positionalL1->ok; oddfollow->ref
m = bytearray(r8); m[bo8+8] = 0x00; m[hp8[4]] = 0x01
out.append(f"(c) r8+00 L5=01: {dec(bytes(m), ds8)[0]} (ok=>positional; ref=>oddfollow)")
# (d) R8R1+L0[8]=00, L5->03 (odd, bit1=base1): expect ok both
m = bytearray(r8); m[bo8+8] = 0x00; m[hp8[4]] = 0x03
out.append(f"(d) r8+00 L5=03: {dec(bytes(m), ds8)[0]} (expect ok)")
out.append(f"TOTAL oracle decodes: {ND[0]}")
txt = '\n'.join(out)
open('/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/q3/res_qa_form.txt', 'w').write(txt + '\n')
print(txt)
