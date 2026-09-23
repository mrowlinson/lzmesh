#!/usr/bin/env python3
"""probe_N — N-rule discriminator: seek 2B-lane+ds>100 or 3B/5B-lane+ds<=100 (oracle-only)."""
import sys, struct
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe')
from oq import verdict, encode

def parse_lanes(e):
    ds, bo, fo = struct.unpack_from("<IHH", e, 1)
    ib = e[fo - 1] >> 3
    idxs = max(4, (7 * ib + 12) >> 3)
    idx = e[fo - idxs:fo]
    u = int.from_bytes((idx + b'\0\0\0')[:4], 'little')
    fs = [(u >> (ib * k)) & ((1 << ib) - 1) for k in range(7)]
    pay = fo - idxs - bo
    return ds, bo, fo, ib, fs + [pay - sum(fs)]

def family(e):
    ds, bo, fo = struct.unpack_from("<IHH", e, 1)
    modes, tc, lc, litc, dc = struct.unpack_from("<HHHHH", e, fo)
    return modes, tc, lc, litc, dc

cands = []
import random
rng = random.Random(7)
for nm, data in [
    ("sparse150", bytes((i * 37 + 11) % 251 == 0 and (i % 7 + 1) or 0 for i in range(150))),
    ("sparse200", bytes((i * 37 + 11) % 251 == 0 and (i % 7 + 1) or 0 for i in range(200))),
    ("sparse128", bytes((i * 53 + 3) % 97 == 0 and (i % 5 + 1) or 0 for i in range(128))),
    ("period64", bytes((i % 8) + 65 for i in range(64))),
    ("period100", bytes((i % 8) + 65 for i in range(100))),
    ("alpha100", bytes(rng.randrange(256) for _ in range(100))),
    ("alpha128", bytes(rng.randrange(256) for _ in range(128))),
    ("alpha64", bytes(rng.randrange(256) for _ in range(64))),
]:
    e = encode(data, 0xe00)
    if not e or e[0] != 1:
        print(f"{nm}: RAW/empty"); continue
    ds, bo, fo = struct.unpack_from("<IHH", e, 1)
    if fo <= bo:
        print(f"{nm}: bo==fo ds={ds}"); continue
    try:
        _, _, _, ib, lanes = parse_lanes(e)
        modes, tc, lc, litc, dc = family(e)
    except Exception as ex:
        print(f"{nm}: parsefail {ex}"); continue
    tag = ''
    if lanes[1:] and len(set(lanes[1:])) == 1:
        ll = lanes[1]
        if (ll == 2 and ds > 100) or (ll in (3, 5) and ds <= 100):
            tag = '  <<< DISCRIMINATOR'
            cands.append((nm, e, ds, ll, lanes))
    print(f"{nm}: len={len(e)} ds={ds} L0={lanes[0]} L1..={lanes[1:]} modes={modes:#x} tc={tc} lc={lc} dc={dc}{tag}")

for nm, e, ds, ll, lanes in cands[:2]:
    print(f"\n== head sweeps {nm} ds={ds} lane-len={ll}")
    bo = struct.unpack_from("<HH", e, 5)[0]
    cur = bo + lanes[0]
    for k in range(1, 8):
        pos = cur
        acc = []
        for v in range(256):
            m = bytearray(e); m[pos] = v
            st, _, _ = verdict(bytes(m), 0xe00, ds)
            if st == "ok":
                acc.append(v)
        h = [sum(1 for v in acc if (v & 3) == k) for k in range(4)]
        kind = 'ACTIVE' if h == [0, 64, 64, 0] else ('inactive' if h == [64, 0, 0, 0] else 'OTHER!')
        print(f"  L{k}[0]@{pos} base=0x{e[pos]:02x} n={len(acc)} hist={h} {kind}")
        cur += lanes[k]
