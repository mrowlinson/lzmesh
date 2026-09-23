#!/usr/bin/env python3
"""walk.py — own S2.8 block walk. usage: walk.py <encfile> <orig_len>
prints key=value lines: nblocks, tags, decoded_sizes, sum_ds, ff_final, trailing, ok.
exit 0 always (verdict in fields); exit 2 on io error."""
import struct, sys
def main():
    p, want = sys.argv[1], int(sys.argv[2])
    b = open(p, 'rb').read()
    n = len(b); pos = 0; tags = []; dss = []; ok = True; why = 'ok'
    while True:
        if pos >= n: ok = False; why = 'ran-out-no-FF'; break
        t = b[pos]
        if t == 0xFF:
            pos += 1; break
        if t == 0x00:
            if pos + 5 > n: ok = False; why = 'trunc-raw-hdr'; break
            ds = struct.unpack_from('<I', b, pos + 1)[0]
            tags.append('raw'); dss.append(ds); pos += 5 + ds
        elif t == 0x01:
            if pos + 9 > n: ok = False; why = 'trunc-comp-hdr'; break
            ds = struct.unpack_from('<I', b, pos + 1)[0]
            fo = struct.unpack_from('<H', b, pos + 7)[0]
            tags.append('comp'); dss.append(ds); pos += fo + 10
        else:
            ok = False; why = f'bad-tag-0x{t:02x}-at-{pos}'; break
        if pos > n: ok = False; why = 'block-overrun'; break
    trailing = n - pos if ok else -1
    ff_final = (pos == n) if ok else False
    s = sum(dss)
    print(f'nblocks={len(tags)} tags={",".join(tags)} decoded_sizes={",".join(map(str,dss))} sum_ds={s} want={want} sum_ok={s==want} ff_final={ff_final} trailing={trailing} walk_ok={ok} why={why} enc_len={n}')
sys.exit(main())
