#!/usr/bin/env python3
"""probe_q2_dssweep — len/tok byte accept sets vs ds (run inputs, e00)."""
import sys
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe')
from oq import verdict, encode, parse_comp


def sweep(b, pos, raw):
    acc = []
    for v in range(256):
        m = bytearray(b)
        m[pos] = v
        st, _, _ = verdict(bytes(m), 0xe00, raw)
        if st == "ok":
            acc.append(v)
    return acc


for n in (10, 20, 33, 50, 100, 257, 1000):
    e = encode(b'A' * n, 0xe00)
    p = parse_comp(e)
    if isinstance(p, str):
        print(f"n={n}: {p}")
        continue
    print(f"n={n} len={len(e)} ds={p['ds']} bo={p['bo']} fo={p['fo']} modes=0x{p['modes']:04x} "
          f"m={p['m1']}{p['m2']}{p['m3']}{p['m4']} tc={p['tc']} lc={p['lc']} litc={p['litc']} dc={p['dc']}")
    if not (p['bo'] == p['fo'] and p['m1'] == 1 and p['m2'] == 1 and p['m3'] == 1):
        print("  (not REPEAT-lane shape; skip)")
        continue
    r = list(e[9:p['bo']])
    print(f"  repbytes@9..{p['bo'] - 1}: {[hex(x) for x in r]}")
    for j, pos in enumerate(range(9, p['bo'])):
        acc = sweep(e, pos, n)
        if len(acc) == 256:
            print(f"  pos{pos} base=0x{e[pos]:02x}: ALL-accept (lit-value?)")
        elif len(acc) < 40:
            lo, hi = min(acc), max(acc)
            contig = acc == list(range(lo, hi + 1))
            print(f"  pos{pos} base=0x{e[pos]:02x}: n={len(acc)} range=[{lo},{hi}] contig={contig}")
        else:
            print(f"  pos{pos} base=0x{e[pos]:02x}: n={len(acc)} "
                  f"{' '.join('0x%02x' % v for v in acc[:30])}{'...' if len(acc) > 30 else ''}")
