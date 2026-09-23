#!/usr/bin/env python3
"""QA-full — full head sweeps: 7 heads on runs100 (R8R1-geometry twin) + L1-only map.
Oracle-only. Writes res_qa_full.txt."""
import sys, struct, random
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe')
from oq import verdict, encode

ND = [0]
def dec(blob, ds):
    ND[0] += 1
    return verdict(blob, 0xe00, ds)

def parse_lanes(e):
    ds, bo, fo = struct.unpack_from("<IHH", e, 1)
    ib = e[fo - 1] >> 3
    idxs = max(4, (7 * ib + 12) >> 3)
    idx = e[fo - idxs:fo]
    u = int.from_bytes((idx + b'\0\0\0')[:4], 'little')
    fs = [(u >> (ib * k)) & ((1 << ib) - 1) for k in range(7)]
    pay = fo - idxs - bo
    return ds, bo, fo, ib, idx, fs + [pay - sum(fs)]

def sweep(e, ds, pos):
    acc = []
    for v in range(256):
        m = bytearray(e); m[pos] = v
        s, _, _ = dec(bytes(m), ds)
        if s == "ok":
            acc.append(v)
    h2 = [sum(1 for v in acc if (v & 3) == k) for k in range(4)]
    hb0 = [sum(1 for v in acc if (v & 1) == k) for k in range(2)]
    hb1 = [sum(1 for v in acc if (v & 2) == k) for k in (0, 2)]
    return acc, h2, hb0, hb1

rng = random.Random(7)
cands = {
    "runs100": bytes(65 if i < 50 else 66 for i in range(100)),
    "sparse128": bytes((i * 53 + 3) % 97 == 0 and (i % 5 + 1) or 0 for i in range(128)),
    "period16-128": bytes((i % 16) + 65 for i in range(128)),
    "period12-120": bytes((i % 12) + 65 for i in range(120)),
    "period4-100": bytes((i % 4) + 65 for i in range(100)),
    "mix128": bytes(rng.choice(b"ABC") for _ in range(128)),
    "abc100": bytes(b"ABC"[i % 3] for i in range(100)),
    "ab100": bytes(b"AB"[i % 2] for i in range(100)),
    "period150": bytes((i % 8) + 65 for i in range(150)),
    "period200": bytes((i % 8) + 65 for i in range(200)),
}
out = []
blobs = {}
for nm, data in cands.items():
    blobs[nm] = encode(data, 0xe00)

# 7-head full sweep on runs100
nm = "runs100"
e = blobs[nm]
ds, bo, fo, ib, idx, lanes = parse_lanes(e)
modes, tc, lc, litc, dc = struct.unpack_from("<HHHHH", e, fo)
out.append(f"== {nm} ds={ds} bo={bo} fo={fo} ib={ib} idx={idx.hex()} L0={lanes[0]} lanes={lanes[1:]} L0[0]=0x{e[bo]:02x} modes={modes:#x} tc={tc} lc={lc} litc={litc} dc={dc}")
cur = bo + lanes[0]
for k in range(1, 8):
    pos = cur
    acc, h2, hb0, hb1 = sweep(e, ds, pos)
    out.append(f"  L{k}[0]@{pos} base=0x{e[pos]:02x} n={len(acc)} low2={h2} bit0={hb0} bit1x2={hb1}")
    if len(acc) <= 16:
        out.append(f"    vals={' '.join(f'{v:02x}' for v in acc)}")
    cur += lanes[k]

# L1-only map on the rest
for nm, e in blobs.items():
    if nm == "runs100":
        continue
    ds, bo, fo, ib, idx, lanes = parse_lanes(e)
    modes, tc, lc, litc, dc = struct.unpack_from("<HHHHH", e, fo)
    pos = bo + lanes[0]
    acc, h2, hb0, hb1 = sweep(e, ds, pos)
    out.append(f"== {nm} ds={ds} bo={bo} fo={fo} ib={ib} idx={idx.hex()} L0={lanes[0]} lanes={lanes[1:]} L0[0]=0x{e[bo]:02x} modes={modes:#x} tc={tc} lc={lc} litc={litc} dc={dc}")
    out.append(f"  L1[0]@{pos} base=0x{e[pos]:02x} n={len(acc)} low2={h2} bit0={hb0} bit1x2={hb1}")
    if len(acc) <= 16:
        out.append(f"    vals={' '.join(f'{v:02x}' for v in acc)}")
out.append(f"TOTAL oracle decodes: {ND[0]}")
txt = '\n'.join(out)
open('/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/q3/res_qa_full.txt', 'w').write(txt + '\n')
print(txt)
