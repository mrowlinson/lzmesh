#!/usr/bin/env python3
"""Follow-up probes F1..F10 (spec-validation + note enrichment)."""
import struct
import subprocess
from battery import apple_enc, apple_dec, port_enc, port_dec, hx, WORK, CLI

print('== F1: A x 1000000 len esc == ff 36 42 0f 00?')
ar, ab = apple_enc(5, b'A' * 1000000, 'f1-1m')
pc, pb, _ = port_enc(5, b'A' * 1000000, 'f1-1m')
print('apple==port:', ab == pb, 'esc-present:', hx('ff 36 42 0f 00') in ab, 'len:', len(ab))

print('== F2: A-run len bytes N=38..70')
for n in range(38, 71):
    _, b = apple_enc(5, b'A' * n, f'f2-{n}')
    mid = b[9:-11]
    print(n, mid.hex())

print('== F3: short periods')
for p in (4, 5, 10):
    unit = bytes(0x30 + i for i in range(p))
    for cyc in (2, 3, 4):
        data = unit * cyc
        _, b = apple_enc(5, data, f'f3-p{p}-{cyc}')
        print(f'P{p}x{cyc} len={len(b)} mid={b[9:-11].hex() if b[0] == 1 else b.hex()}')

print('== F4: distinct-lit runs')
for n in (35, 36, 60):
    data = bytes(range(256))[:n] if n <= 256 else bytes((i % 251 for i in range(n)))
    data = bytes(i % 256 for i in range(n))
    _, b = apple_enc(5, data, f'f4-{n}')
    print(n, 'len', len(b), 'tag', b[0], 'mid', (b[9:-11].hex() if b[0] == 1 else b.hex())[:60])

print('== F5: A100+Bt f1 + tok lane')
for t in range(1, 10):
    _, b = apple_enc(5, b'A' * 100 + b'B' * t, f'f5-{t}')
    f = struct.unpack('<HHHHH', b[-11:-1])
    print(t, 'len', len(b), 'f1', f[1], 'f2', f[2], 'f3', f[3], 'f4', f[4], 'mid', b[9:-11].hex())

print('== F7: smallest AB-run with dist lane')
for n in range(2, 40):
    _, b = apple_enc(5, b'AB' * n, f'f7-{n}')
    if b[0] == 1:
        f = struct.unpack('<HHHHH', b[-11:-1])
        if f[4] >= 1:
            print('ABx%d len=%d f=%s mid=%s' % (n, len(b), f, b[9:-11].hex()))
            break
_, b = apple_enc(5, b'AB' * 11, 'f7-11')
print('ABx11:', b.hex())
f = struct.unpack('<HHHHH', b[-11:-1])
print('f=', f)
L = len(b)
for v, nm in ((0x00, 'd1'), (0x02, 'd3'), (0x07, 'd8')):
    m = bytearray(b)
    m[L - 12] = v
    open(f'{WORK}/seeds/f7-m{v:02x}.lz', 'wb').write(bytes(m))
    r = subprocess.run(['./apple_probe', 'dec', '0xE05', f'{WORK}/seeds/f7-m{v:02x}.lz',
                        f'{WORK}/seeds/f7-m{v:02x}.out'], capture_output=True, text=True)
    out = open(f'{WORK}/seeds/f7-m{v:02x}.out', 'rb').read()
    print(nm, r.stdout.strip(), 'head=', out[:8].hex())

print('== F8: len5b output dump')
s = open(f'{WORK}/seeds/dec-base-small.lz', 'rb').read()
m = bytearray(s)
m[11] = 0x5b
ar, ab = apple_dec(5, bytes(m), 'f8')
pc, pb, _ = port_dec(bytes(m), 'f8')
print('apple==port:', ab == pb, 'ret:', ar, 'len:', len(ab))
print('tail:', ab[-8:].hex(), 'allA:', ab == b'A' * 100, 'head:', ab[:8].hex())

print('== F9: f3==0 natural blocks census')
import glob
from battery import walk_blocks_port, footer_of_block
n0 = nt = 0
ex = []
for p in sorted(glob.glob(f'{WORK}/seeds/*.a.lz')):
    b = open(p, 'rb').read()
    try:
        blks = walk_blocks_port(b)
    except Exception:
        continue
    offs = [o for o, _, _, _, _ in blks]
    for i, (o, tg, raw, sA, sB) in enumerate(blks):
        if tg != 1:
            continue
        nxt = offs[i + 1] if i + 1 < len(offs) else None
        fo = footer_of_block(b, o, tg, raw, sA, sB, nxt)
        if fo is None:
            continue
        nt += 1
        if fo[1][3] == 0:
            n0 += 1
            ex.append((p.split('/')[-1], raw, fo[1]))
print(f'f3==0 blocks: {n0}/{nt}', ex[:8])

print('== F10: multi +1/+2 extra bytes; dsMAX cap=true')
s_multi = open(f'{WORK}/seeds/dec-base-multi.lz', 'rb').read()
from battery import set_ds, walk_blocks_port as wb
blks = wb(s_multi)
o1, _, raw1, _, _ = blks[0]
for dl in (1, 2):
    mm = set_ds(s_multi, o1, raw1 + dl)
    ar, ab = apple_dec(5, mm, f'f10-m{dl}')
    pc, pb, _ = port_dec(mm, f'f10-m{dl}')
    print(f'dl={dl}: apple==port:', ab == pb, 'ret:', ar, 'tail:', ab[-6:].hex())
s_small = open(f'{WORK}/seeds/dec-base-small.lz', 'rb').read()
for cap in (100, 101):
    ar, ab = apple_dec(5, set_ds(s_small, 0, 0x7FFFFFFF), f'f10-max{cap}', cap)
    print(f'dsMAX cap={cap}: ret={ar} ok={ab == b"A" * 100}')
