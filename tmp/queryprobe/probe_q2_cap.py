#!/usr/bin/env python3
"""probe_q2_cap — ALIGN32 cap predictions + byte10x11 joint + run-byte variants (oracle-only)."""
import sys
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe')
from oq import verdict, encode, parse_comp

def sweep(b, pos, raw):
    acc = []
    for v in range(256):
        m = bytearray(b); m[pos] = v
        st, _, _ = verdict(bytes(m), 0xe00, raw)
        if st == "ok":
            acc.append(v)
    return acc

def ALIGN32(n):
    return (n + 31) & ~31

print("== cap predictions: accept=[n-4, min(ALIGN32(n)-4, 0xFE)]?")
for n in (33, 50, 64, 65, 100, 200):
    e = encode(b'A' * n, 0xe00)
    p = parse_comp(e)
    if isinstance(p, str) or not (p['bo'] == p['fo']):
        print(f"n={n}: shape {p} SKIP"); continue
    base = e[11]
    acc = sweep(e, 11, n)
    lo, hi = (min(acc), max(acc)) if acc else (-1, -1)
    plo, phi = n - 4, min(ALIGN32(n) - 4, 0xFE)
    print(f"n={n} base=0x{base:02x}({base}) obs=[{lo},{hi}] n={len(acc)} "
          f"pred=[{plo},{phi}] n={phi - plo + 1} {'HIT' if (lo, hi, len(acc)) == (plo, phi, phi - plo + 1) and acc == list(range(plo, phi + 1)) else 'MISS'}")

print("\n== byte10 x byte11 joint (n=33 base)")
e33 = encode(b'A' * 33, 0xe00)
for b10 in (0xC0, 0xC6, 0xC8, 0xD0, 0xDE, 0xDF, 0xC7, 0x00, 0xFF):
    m0 = bytearray(e33); m0[10] = b10
    st0, _, _ = verdict(bytes(m0), 0xe00, 33)
    acc = sweep(bytes(m0), 11, 33)
    lo, hi = (min(acc), max(acc)) if acc else (-1, -1)
    print(f"b10=0x{b10:02x} base-b11-verdict={st0} b11-acc n={len(acc)} [{lo},{hi}]")

print("\n== run-byte variants (n=33)")
for rb in (0x42, 0x00, 0xFF):
    e = encode(bytes([rb]) * 33, 0xe00)
    p = parse_comp(e)
    if isinstance(p, str) or not (p['bo'] == p['fo']):
        print(f"run=0x{rb:02x}: shape {p} SKIP"); continue
    acc = sweep(e, 11, 33)
    print(f"run=0x{rb:02x} repbytes={[hex(x) for x in e[9:p['bo']]]} b11 n={len(acc)} [{min(acc)},{max(acc)}]")
acc10 = sweep(e33, 10, 33)
print("n=33 b10 full accept set:", ' '.join('0x%02x' % v for v in acc10))
