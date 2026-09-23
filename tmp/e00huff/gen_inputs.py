#!/usr/bin/env python3
"""Own deterministic input generator. Writes under inputs/ (files we create)."""
import os
import random

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'inputs')

def w(name, b):
    p = os.path.join(D, name)
    open(p, 'wb').write(b)
    print(f'{name}: {len(b)}B')

random.seed(0xE00)
# anatomy trio
w('zeros64k.bin', bytes(65536))
p8 = b'ABCDEFGH'
w('period8_1m.bin', p8 * (1048576 // 8))
# mixed1m: 256K text + 256K seeded-random + 256K zeros + 256K period-64
sent = b'The quick brown fox jumps over the lazy dog. Pack my box with five dozen liquor jugs! '
text = (sent * (262144 // len(sent) + 1))[:262144]
rnd = bytes(random.getrandbits(8) for _ in range(262144))
zeros = bytes(262144)
pat64 = bytes((i * 7 + 3) & 0xFF for i in range(64))
per = (pat64 * (262144 // 64))
w('mixed1m.bin', text + rnd + zeros + per)
# overhead sweep (8): empty, 1B, 100B text, 4K random, 64K zeros, 64K text, 1M random, 1M zeros
w('ov_empty.bin', b'')
w('ov_1b.bin', b'A')
w('ov_text100.bin', (sent * 3)[:100])
w('ov_rand4k.bin', bytes(random.getrandbits(8) for _ in range(4096)))
w('ov_zeros64k.bin', bytes(65536))
w('ov_text64k.bin', (sent * (65536 // len(sent) + 1))[:65536])
w('ov_rand1m.bin', bytes(random.getrandbits(8) for _ in range(1048576)))
w('ov_zeros1m.bin', bytes(1048576))
# trigger helper: 100 AB (period-2), dup32k (rand32K x2)
w('trig_ab100.bin', b'AB' * 50)
r32 = bytes(random.getrandbits(8) for _ in range(32768))
w('trig_dup32k.bin', r32 + r32)
print('done')
