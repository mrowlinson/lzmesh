"""walk.py — own framing walk + compressed-block framing parser (own work).
Framing per allowed spec Part A S2: tag 0x00 raw (5+u32le), 0x01 compressed
(footer_offset+10), 0xFF end. Footer: flags,tok,len,lit,dist u16le.
"""
import struct
import sys

def u16(b, o): return struct.unpack_from('<H', b, o)[0]
def u32(b, o): return struct.unpack_from('<I', b, o)[0]

def walk(enc):
    """Returns (blocks, end_pos). Each block: dict(kind, pos, total, decoded_size, ...).
    Raises ValueError on invalid tag or overrun."""
    pos, blocks = 0, []
    n = len(enc)
    while True:
        if pos >= n:
            raise ValueError(f"no terminator, ran off end at {pos}")
        tag = enc[pos]
        if tag == 0xFF:
            return blocks, pos
        elif tag == 0x00:
            if pos + 5 > n: raise ValueError("raw header overrun")
            ds = u32(enc, pos + 1)
            blocks.append(dict(kind='raw', pos=pos, total=5 + ds, decoded_size=ds))
            pos += 5 + ds
        elif tag == 0x01:
            if pos + 9 > n: raise ValueError("comp header overrun")
            ds = u32(enc, pos + 1)
            bso = u16(enc, pos + 5)
            ffo = u16(enc, pos + 7)
            blocks.append(dict(kind='comp', pos=pos, total=ffo + 10,
                               decoded_size=ds, bso=bso, ffo=ffo))
            pos += ffo + 10
        else:
            raise ValueError(f"bad tag 0x{tag:02x} at {pos}")

def parse_comp_footer(enc, blk):
    """Parse footer + modes of a compressed block. Returns dict."""
    p = blk['pos']
    fo = p + blk['ffo']
    flags = u16(enc, fo)
    tok, lenc, litc, distc = u16(enc, fo+2), u16(enc, fo+4), u16(enc, fo+6), u16(enc, fo+8)
    modes = [(flags >> (3*i)) & 7 for i in range(4)]
    return dict(flags=flags, tok=tok, lenc=lenc, litc=litc, distc=distc,
                modes=modes, fo_off=fo)

def byte_region_slices(enc, blk, f):
    """Compute byte-region payload slices per substream in decode order
    (lit, tok, len, dist). Only valid for RAW/REPEAT modes (HUFFMAN consumes
    from bitstream). Returns dict or None if any HUFFMAN."""
    if any(m == 2 for m in f['modes']):
        return None
    counts = [f['litc'], f['tok'], f['lenc'], f['distc']]
    cur = blk['pos'] + 9
    end = blk['pos'] + blk['bso']
    out = {}
    for name, m, c in zip(['lit', 'tok', 'len', 'dist'], f['modes'], counts):
        if m == 0:  # RAW
            out[name] = (cur, cur + c)
            cur += c
        elif m == 1:  # REPEAT
            out[name] = (cur, cur + (1 if c else 0))
            cur += (1 if c else 0)
        else:
            return None
        if cur > end:
            raise ValueError(f"byte cursor overrun at {name}")
    out['cursor_end'] = cur
    out['region_end'] = end
    return out

def main():
    for path in sys.argv[1:]:
        enc = open(path, 'rb').read()
        try:
            blocks, end = walk(enc)
        except ValueError as e:
            print(f"{path}: WALK-FAIL {e}")
            continue
        tot = sum(b['decoded_size'] for b in blocks)
        trail = len(enc) - end - 1
        print(f"{path}: srclen={len(enc)} blocks={len(blocks)} sum_decoded={tot} "
              f"end_at={end} trailing={trail}")
        for b in blocks:
            if b['kind'] == 'raw':
                print(f"  @{b['pos']} raw total={b['total']} decoded={b['decoded_size']}")
            else:
                f = parse_comp_footer(enc, b)
                print(f"  @{b['pos']} comp total={b['total']} decoded={b['decoded_size']} "
                      f"bso={b['bso']} ffo={b['ffo']} flags=0x{f['flags']:04x} "
                      f"tok={f['tok']} len={f['lenc']} lit={f['litc']} dist={f['distc']} "
                      f"modes={f['modes']}")

if __name__ == '__main__':
    main()
