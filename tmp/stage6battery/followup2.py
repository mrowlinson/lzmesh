#!/usr/bin/env python3
"""Follow-up probes G2..G7."""
import struct
import subprocess
from battery import apple_enc, apple_dec, port_dec, WORK, set_ds
from battery import walk_blocks_port as wb, footer_of_block as fof

print('== G2a: A100 + N distinct + A100 (new-count esc hunt)')
for n in (35, 36, 60):
    data = b'A' * 100 + bytes(i % 256 for i in range(n)) + b'A' * 100
    ar, ab = apple_enc(5, data, f'g2-{n}')
    f = struct.unpack('<HHHHH', ab[-11:-1]) if ab[0] == 1 else None
    print(n, 'len', len(ab), 'f', f, 'mid', (ab[9:-11].hex() if ab[0] == 1 else ab.hex()))

print('== G2b: P4-400 full mid')
unit = bytes(0x30 + i for i in range(4))
ar, ab = apple_enc(5, (unit * 100)[:400], 'g2-p4')
f = struct.unpack('<HHHHH', ab[-11:-1])
print('len', len(ab), 'f', f, 'mid', ab[9:-11].hex())
print('== G2c: hunt token a3 in battery streams')
import glob
found = []
for p in sorted(glob.glob(f'{WORK}/seeds/*.a.lz')):
    b = open(p, 'rb').read()
    if len(b) > 20 and b[0] == 1 and b'\x00\xa3' in b[9:-11]:
        found.append(p.split('/')[-1])
print('00a3-mids:', found[:10])

print('== G3: ABx12 dist mutants')
ar, ab = apple_enc(5, b'AB' * 12, 'g3')
L = len(ab)
print('base:', ab.hex())
for v, nm in ((0x00, 'd1'), (0x02, 'd3'), (0x07, 'd8')):
    m = bytearray(ab)
    m[L - 12] = v
    r1, o1 = apple_dec(5, bytes(m), f'g3-{nm}')
    r2, o2, _ = port_dec(bytes(m), f'g3-{nm}')
    print(nm, 'apple', r1, o1[:10].hex(), 'port', r2, 'same:', o1 == o2)

print('== G4: len5b + ds101')
s = open(f'{WORK}/seeds/dec-base-small.lz', 'rb').read()
m = bytearray(s)
m[11] = 0x5b
m[1:5] = struct.pack('<I', 101)
r1, o1 = apple_dec(5, bytes(m), 'g4')
r2, o2, _ = port_dec(bytes(m), 'g4')
print('ret', r1, 'all101A:', o1 == b'A' * 101, 'port-same:', o1 == o2)

print('== G5: X+X litless block2 hunt')
X = open('/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/corpus/inputs/lorem_065536.txt', 'rb').read()
ar, ab = apple_enc(5, X + X, 'g5')
blks = wb(ab)
print('nblks', len(blks), [(o, t, r) for o, t, r, _, _ in blks])
offs = [o for o, _, _, _, _ in blks]
for i, (o, tg, raw, sA, sB) in enumerate(blks):
    if tg != 1:
        continue
    nxt = offs[i + 1] if i + 1 < len(offs) else None
    fo = fof(ab, o, tg, raw, sA, sB, nxt)
    print('blk', i, 'f', fo[1] if fo else None)

print('== G7: multi+1 extra byte locus')
s_multi = open(f'{WORK}/seeds/dec-base-multi.lz', 'rb').read()
blks = wb(s_multi)
o1, _, raw1, _, _ = blks[0]
r0, o0 = apple_dec(5, s_multi, 'g7-ctl')
r1, o1b = apple_dec(5, set_ds(s_multi, o1, raw1 + 1), 'g7-m1')
print('true', len(o0), 'forged', len(o1b))
n = min(len(o0), len(o1b))
fd = next((i for i in range(n) if o0[i] != o1b[i]), n)
print('first-diff at', fd, 'blk1raw was', raw1)
print('ctl[fd-4:fd+8]', o0[fd - 4:fd + 8].hex(), 'mut[fd-4:fd+8]', o1b[fd - 4:fd + 8].hex())
