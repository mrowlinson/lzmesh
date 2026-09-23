#!/usr/bin/env python3
"""QA-final — reverse verify (R8R1 L0[8]->00) + L0[8] value map + tail dump.
Oracle-only. Writes res_qa_final.txt."""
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
out.append(f"R8R1 heads: {[f'{r8[p]:02x}' for p in hp8]}; runs100 heads: {[f'{ru[p]:02x}' for p in hp]}")

# 1. reverse: R8R1 L0[8] 02->00, expect bit0/N=2 (base 0-odd ref; +2odds ok)
m = bytearray(r8); m[bo8 + 8] = 0x00
st, _, _ = dec(bytes(m), ds8)
out.append(f"R8R1 L0[8]->00 base: {st} (expect refused: 0 odds under N=2-bit0)")
m2 = bytearray(m); m2[hp8[0]] = 0x01; m2[hp8[1]] = 0x01
st2, r2, _ = dec(bytes(m2), ds8)
out.append(f"  +L1odd+L2odd (2 odds): {st2} ret={r2} (expect ok)")
m3 = bytearray(m); m3[hp8[0]] = 0x01
st3, _, _ = dec(bytes(m3), ds8)
out.append(f"  +L1odd only (1 odd): {st3} (expect refused)")
m4 = bytearray(m); m4[hp8[0]] = 0x03
st4, _, _ = dec(bytes(m4), ds8)
out.append(f"  +L1=03 only (11-tag,1 odd): {st4} (expect refused: count)")

# 2. L0[8] value map on runs100: tells = base, +L2even, +L1even, +L3odd
#    N=2-bit0 sig: base ok, L2even ref | N=1-low2 sig: base ref, L2even ok
for v in [0x01, 0x03, 0x04, 0x05, 0x0a, 0x0c, 0x10, 0xff]:
    m = bytearray(ru); m[bo + 8] = v
    st, _, _ = dec(bytes(m), ds)
    row = [f"L0[8]=0x{v:02x}: base={st}"]
    for nm, mods in [("L2even", [(1, 0x80)]), ("L1even", [(0, 0x00)]), ("L3odd", [(2, 0x81)])]:
        m2 = bytearray(m)
        for (li, val) in mods:
            m2[hp[li]] = val
        s, _, _ = dec(bytes(m2), ds)
        row.append(f"{nm}={s}")
    out.append(' '.join(row))

# 3. tail dump (parse-only): abc/mix full lanes for bit1-pinning correlation
import random
rng = random.Random(7)
A = encode(bytes(b"ABC"[i % 3] for i in range(100)), 0xe00)
M = encode(bytes(rng.choice(b"ABC") for _ in range(128)), 0xe00)
for nm, b in [("abc100", A), ("mix128", M)]:
    d, o, f, i, x, ln = parse_lanes(b)
    out.append(f"{nm} L0={b[o:o+ln[0]].hex()}")
    cur = o + ln[0]
    for k in range(1, 8):
        out.append(f"  L{k}={b[cur:cur+ln[k]].hex()}")
        cur += ln[k]
out.append(f"TOTAL oracle decodes: {ND[0]}")
txt = '\n'.join(out)
open('/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/q3/res_qa_final.txt', 'w').write(txt + '\n')
print(txt)
