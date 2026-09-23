#!/usr/bin/env python3
# walk.py — S2.8 block walk. Usage: walk.py <encfile> <origlen>
import struct, sys
p = sys.argv[1]
orig = int(sys.argv[2]) if len(sys.argv) > 2 else None
b = open(p, 'rb').read()
pos, blocks, total = 0, [], 0
n = len(b)
ok = True
why = ''
while True:
    if pos >= n:
        ok = False; why = 'ran-out-no-FF'; break
    tag = b[pos]
    if tag == 0xFF:
        blocks.append(('END', pos))
        pos += 1
        break
    elif tag == 0x00:
        if pos + 5 > n: ok = False; why = 'raw-trunc-hdr'; break
        ds = struct.unpack_from('<I', b, pos + 1)[0]
        blocks.append(('raw', pos, ds))
        total += ds
        pos += 5 + ds
    elif tag == 0x01:
        if pos + 9 > n: ok = False; why = 'comp-trunc-hdr'; break
        ds = struct.unpack_from('<I', b, pos + 1)[0]
        fo = struct.unpack_from('<H', b, pos + 7)[0]
        bo = struct.unpack_from('<H', b, pos + 5)[0]
        blocks.append(('comp', pos, ds, bo, fo))
        total += ds
        pos += fo + 10
    else:
        ok = False; why = f'badtag-{tag:#x}@{pos}'; break
trailing = n - pos
ff_final = (pos == n and blocks and blocks[-1][0] == 'END')
sumok = (orig is None) or (total == orig)
print(f'walk blocks={len(blocks)} total={total} orig={orig} sumok={sumok} fffinal={ff_final} trailing={trailing} ok={ok} {why}')
for blk in blocks[:40]:
    print(' ', blk)
if len(blocks) > 40:
    print(f'  ... +{len(blocks)-40} blocks')
sys.exit(0 if (ok and ff_final and trailing == 0 and sumok) else 1)
