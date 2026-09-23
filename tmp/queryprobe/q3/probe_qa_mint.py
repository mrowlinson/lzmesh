#!/usr/bin/env python3
"""QA-mint — mint e00 COMP shapes + cheap-N (base + 7 heads x 4 tags, bit2-preserving).
Oracle-only. Writes res_qa_mint.txt."""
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
    return ds, bo, fo, ib, fs + [pay - sum(fs)]

def cheapN(e):
    """Return (N, per-head pattern) or (None, reason). Assumes base accepted."""
    ds, bo, fo = struct.unpack_from("<IHH", e, 1)
    st, _, _ = dec(e, ds)
    if st != "ok":
        return None, "base-refused"
    _, _, _, _, lanes = parse_lanes(e)
    cur = bo + lanes[0]
    nact = 0
    pats = []
    for k in range(1, 8):
        pos = cur
        b = e[pos]
        acc = []
        for t in range(4):
            m = bytearray(e); m[pos] = (b & 0xFC) | t
            s, _, _ = dec(bytes(m), ds)
            acc.append('1' if s == "ok" else '0')
        pat = ''.join(acc)  # tags 00,01,10,11
        pats.append(pat)
        if pat == '0110':
            nact += 1
        elif pat == '1000':
            pass
        else:
            return None, f"ambiguous L{k} pat={pat} base=0x{b:02x}"
        cur += lanes[k]
    return nact, '|'.join(pats)

rng = random.Random(7)
cands = {
    "period64": bytes((i % 8) + 65 for i in range(64)),
    "period100": bytes((i % 8) + 65 for i in range(100)),
    "period128": bytes((i % 8) + 65 for i in range(128)),
    "period150": bytes((i % 8) + 65 for i in range(150)),
    "period200": bytes((i % 8) + 65 for i in range(200)),
    "period4-100": bytes((i % 4) + 65 for i in range(100)),
    "period12-120": bytes((i % 12) + 65 for i in range(120)),
    "period16-128": bytes((i % 16) + 65 for i in range(128)),
    "sparse128": bytes((i * 53 + 3) % 97 == 0 and (i % 5 + 1) or 0 for i in range(128)),
    "sparse150": bytes((i * 37 + 11) % 251 == 0 and (i % 7 + 1) or 0 for i in range(150)),
    "sparse200": bytes((i * 37 + 11) % 251 == 0 and (i % 7 + 1) or 0 for i in range(200)),
    "runs100": bytes(65 if i < 50 else 66 for i in range(100)),
    "runs128": bytes(65 if i < 64 else 66 for i in range(128)),
    "mix100": bytes(rng.choice(b"AB") for _ in range(100)),
    "mix128": bytes(rng.choice(b"ABC") for _ in range(128)),
    "abc100": bytes(b"ABC"[i % 3] for i in range(100)),
    "ab100": bytes(b"AB"[i % 2] for i in range(100)),
}
out = []
out.append("name: result ds L0 lanes L0[0] modes tc lc dc cheapN pats [decodes]")
for nm, data in cands.items():
    e = encode(data, 0xe00)
    if not e or e[0] != 1:
        out.append(f"{nm}: RAW/empty"); continue
    ds, bo, fo = struct.unpack_from("<IHH", e, 1)
    if fo <= bo:
        out.append(f"{nm}: bo==fo ds={ds} len={len(e)}"); continue
    try:
        _, _, _, ib, lanes = parse_lanes(e)
        modes, tc, lc, litc, dc = struct.unpack_from("<HHHHH", e, fo)
    except Exception as ex:
        out.append(f"{nm}: parsefail {ex}"); continue
    n0 = ND[0]
    n, info = cheapN(e)
    out.append(f"{nm}: COMP ds={ds} L0={lanes[0]} lanes={lanes[1:]} L0[0]=0x{e[bo]:02x} "
               f"modes={modes:#x} tc={tc} lc={lc} dc={dc} N={n} pats={info} d={ND[0]-n0}")
# known-shape controls
for nm, e in [("R8R1", open('/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/R8R1-base.bin','rb').read())]:
    ds, bo, fo = struct.unpack_from("<IHH", e, 1)
    _, _, _, ib, lanes = parse_lanes(e)
    modes, tc, lc, litc, dc = struct.unpack_from("<HHHHH", e, fo)
    n0 = ND[0]
    n, info = cheapN(e)
    out.append(f"{nm}: COMP ds={ds} L0={lanes[0]} lanes={lanes[1:]} L0[0]=0x{e[bo]:02x} "
               f"modes={modes:#x} tc={tc} lc={lc} dc={dc} N={n} pats={info} d={ND[0]-n0}")
out.append(f"TOTAL oracle decodes: {ND[0]}")
txt = '\n'.join(out)
open('/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/q3/res_qa_mint.txt', 'w').write(txt + '\n')
print(txt)
