#!/usr/bin/env python3
"""QA-map — 4-value tag maps (bit2-preserving) all 7 lanes x 9 shapes + L7-tail probes.
Oracle-only. Writes res_qa_map.txt."""
import sys, struct, random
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
    u = int.from_bytes((idx + b'\0\0\0')[:4], 'little')
    fs = [(u >> (ib * k)) & ((1 << ib) - 1) for k in range(7)]
    pay = fo - idxs - bo
    return ds, bo, fo, ib, idx, fs + [pay - sum(fs)]

rng = random.Random(7)
cands = {
    "ab100": bytes(b"AB"[i % 2] for i in range(100)),
    "sparse128": bytes((i * 53 + 3) % 97 == 0 and (i % 5 + 1) or 0 for i in range(128)),
    "abc100": bytes(b"ABC"[i % 3] for i in range(100)),
    "mix128": bytes(rng.choice(b"ABC") for _ in range(128)),
    "period4-100": bytes((i % 4) + 65 for i in range(100)),
    "period12-120": bytes((i % 12) + 65 for i in range(120)),
    "period16-128": bytes((i % 16) + 65 for i in range(128)),
    "period150": bytes((i % 8) + 65 for i in range(150)),
    "period200": bytes((i % 8) + 65 for i in range(200)),
}
out = []
for nm, data in cands.items():
    e = encode(data, 0xe00)
    ds, bo, fo, ib, idx, lanes = parse_lanes(e)
    st0, _, _ = dec(e, ds)
    out.append(f"== {nm} base={st0} ds={ds} bo={bo} fo={fo} ib={ib} idx={idx.hex()} L0={lanes[0]} lanes={lanes[1:]}")
    cur = bo + lanes[0]
    for k in range(1, 8):
        pos = cur
        b = e[pos]
        pat = ''
        for t in range(4):
            m = bytearray(e); m[pos] = (b & 0xFC) | t
            s, _, _ = dec(bytes(m), ds)
            pat += '1' if s == "ok" else '0'
        out.append(f"  L{k}[0]@{pos} base=0x{b:02x} pat={pat}")
        cur += lanes[k]
    # L7 last-byte probe (non-uniform shapes): is the tag at lane end?
    if nm in ("period150", "period200", "period12-120", "period16-128"):
        L7start = bo + lanes[0] + sum(lanes[1:7])
        for pos, tag in [(L7start + lanes[7] - 1, "L7[last]"), (L7start + 1, "L7[1]")]:
            b = e[pos]
            pat = ''
            for t in range(4):
                m = bytearray(e); m[pos] = (b & 0xFC) | t
                s, _, _ = dec(bytes(m), ds)
                pat += '1' if s == "ok" else '0'
            out.append(f"  {tag}@{pos} base=0x{b:02x} pat={pat}")
out.append(f"TOTAL oracle decodes: {ND[0]}")
txt = '\n'.join(out)
open('/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/q3/res_qa_map.txt', 'w').write(txt + '\n')
print(txt)
