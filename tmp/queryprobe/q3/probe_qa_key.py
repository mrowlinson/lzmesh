#!/usr/bin/env python3
"""QA-key — fixed idx parse (8B), ib=5 remap, L0-transplant regime-key test.
Oracle-only. Writes res_qa_key.txt."""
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

def tagpat(e, ds, pos):
    b = e[pos]
    pat = ''
    for t in range(4):
        m = bytearray(e); m[pos] = (b & 0xFC) | t
        s, _, _ = dec(bytes(m), ds)
        pat += '1' if s == "ok" else '0'
    return pat

out = []
# --- 1. ib=5 remap ---
for nm, data in [
    ("period150", bytes((i % 8) + 65 for i in range(150))),
    ("period200", bytes((i % 8) + 65 for i in range(200))),
    ("period12-120", bytes((i % 12) + 65 for i in range(120))),
    ("period16-128", bytes((i % 16) + 65 for i in range(128))),
    ("period128", bytes((i % 8) + 65 for i in range(128))),
]:
    e = encode(data, 0xe00)
    ds, bo, fo, ib, idx, lanes = parse_lanes(e)
    st0, _, _ = dec(e, ds)
    out.append(f"== {nm} base={st0} ds={ds} bo={bo} fo={fo} ib={ib} idx={idx.hex()} L0={lanes[0]} lanes={lanes[1:]}")
    cur = bo + lanes[0]
    for k in range(1, 8):
        if lanes[k] <= 0:
            out.append(f"  L{k} EMPTY"); continue
        pat = tagpat(e, ds, cur)
        out.append(f"  L{k}[0]@{cur} base=0x{e[cur]:02x} pat={pat}")
        cur += lanes[k]

# --- 2. L0 transplant: runs100 <- R8R1 L0[1..9] wholesale ---
r8 = open('/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/R8R1-base.bin','rb').read()
ru = encode(bytes(65 if i < 50 else 66 for i in range(100)), 0xe00)
ds, bo, fo, ib, idx, lanes = parse_lanes(ru)
ds8, bo8, fo8, ib8, idx8, lanes8 = parse_lanes(r8)
out.append(f"runs100 L0={ru[bo:bo+10].hex()} R8R1 L0={r8[bo8:bo8+10].hex()}")
assert (ds,bo,fo,lanes) == (ds8,bo8,fo8,lanes8), "geometry mismatch!"
Lpos = []
cur = bo + lanes[0]
for k in range(1, 8):
    Lpos.append(cur); cur += lanes[k]
m = bytearray(ru)
for j in range(1, 10):
    m[bo + j] = r8[bo8 + j]
st, ret, o = dec(bytes(m), ds)
out.append(f"wholesale L0[1..9] R8R1->runs100: {st} ret={ret}")
if st == "refused":
    # tell: under flipped low2/N=1 regime, base heads (2 actives) refuse; kill one -> ok?
    m2 = bytearray(m); m2[Lpos[1]] = 0x80  # L2 81->80
    st2, ret2, o2 = dec(bytes(m2), ds)
    out.append(f"  +L2even (1 active left): {st2} ret={ret2}")
    m3 = bytearray(m); m3[Lpos[0]] = 0x00; m3[Lpos[1]] = 0x80  # 0 actives
    st3, _, _ = dec(bytes(m3), ds)
    out.append(f"  +L1even+L2even (0 actives): {st3}")
    # alternative: still bit0/N=2 but L0 bytes broke T/other gate?
    m4 = bytearray(ru); m4[Lpos[1]] = 0x80  # sanity: runs100 1-odd refuses
    st4, _, _ = dec(bytes(m4), ds)
    out.append(f"  sanity runs100+L2even (1 odd): {st4}")
else:
    pat = tagpat(bytes(m), ds, Lpos[0])
    out.append(f"  accepted; L1 class now pat={pat} (was 0101)")
out.append(f"TOTAL oracle decodes: {ND[0]}")
txt = '\n'.join(out)
open('/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/q3/res_qa_key.txt', 'w').write(txt + '\n')
print(txt)
