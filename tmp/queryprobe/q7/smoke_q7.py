#!/usr/bin/env python3
# smoke_q7.py — harness validation vs spec vectors + Q6 parity cells.
import sys
sys.path.insert(0, '.')
from o7 import *

fails = []
def ck(name, cond, extra=''):
    print(('PASS' if cond else 'FAIL'), name, extra)
    if not cond:
        fails.append(name)

# S1.7/S2.7 edge vectors
b = enc(b'', SEL['e00'])
ck('enc0', b == b'\xff', repr(b))
b = enc(b'A', SEL['e00'])
ck('enc1', b == bytes.fromhex('000100000041ff'), b.hex())

# Q6a e00 parity: u8 n65 RAW71 / n66 HUF67 m004a
for (n, want) in ((65, 'RAW'), (66, 'COMP')):
    blob = enc(ucycle(8, n), SEL['e00'])
    s = shape1(blob)
    ok, _ = rt(blob, ucycle(8, n), SEL['e00'])
    ck('parity-u8-n%d' % n, s.startswith(want) and ok, '%s len=%d' % (s, len(blob)))
blob66 = enc(ucycle(8, 66), SEL['e00'])
blocks, _, _ = walk(blob66)
ck('parity-u8-n66-len67', len(blob66) == 67 and blocks[0].get('modes') == 0x4a,
   shape1(blob66))

# Q4a spot: u2 n41 RAW47 / n42 HUF43
b41 = enc(ucycle(2, 41), SEL['e00'])
b42 = enc(ucycle(2, 42), SEL['e00'])
ok41, _ = rt(b41, ucycle(2, 41), SEL['e00'])
ok42, _ = rt(b42, ucycle(2, 42), SEL['e00'])
ck('q4a-u2-n41', shape1(b41).startswith('RAW') and len(b41) == 47 and ok41, shape1(b41))
ck('q4a-u2-n42', shape1(b42).startswith('COMP') and len(b42) == 43 and ok42, shape1(b42))

# win63-e05 golden reproduction (Q6 L125-131, wall-legible hex)
src62 = bytes.fromhex(
    '0406040203050206010105030602050201060604040307020500'
    '0701020605060202040303000004070604050606060002010107050301060203'
    '04060506')
win63 = bytes.fromhex(
    '013e0000000c003400c0290c8022000002000000ae34bf0a10671e3abedd009'
    'c2a0b421d04e6700779bfb3016353053c343304200a00020002003c000000ff')
ck('win63-srclen', len(src62) == 62, str(len(src62)))
ck('win63-bloblen', len(win63) == 63, str(len(win63)))
mine = enc(src62, SEL['e05'])
ck('win63-repro', mine == win63, shape1(mine))
okw, _ = rt(win63, src62, SEL['e05'])
ck('win63-rt', okw)

# determinism: re-encode identical
ck('determ', enc(src62, SEL['e05']) == mine and enc(ucycle(8, 66), SEL['e00']) == blob66)

print('FAILURES:', fails if fails else 'none')
sys.exit(1 if fails else 0)
