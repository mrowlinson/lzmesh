#!/usr/bin/env python3
"""Own framing walk + block parser. Verifies S2.8 walk independently."""
import struct, sys

def walk(enc):
    """Returns (blocks, terminator_pos, ok). blocks: list of dicts."""
    blocks = []
    pos = 0
    n = len(enc)
    while True:
        if pos >= n:
            return blocks, -1, False, "ran-out-no-terminator"
        tag = enc[pos]
        if tag == 0xFF:
            ok = (pos == n - 1)
            return blocks, pos, ok, "ok" if ok else f"trailing-{n-1-pos}"
        elif tag == 0x00:
            if pos + 5 > n:
                return blocks, -1, False, "trunc-raw-header"
            (ds,) = struct.unpack_from('<I', enc, pos+1)
            blen = 5 + ds
            blocks.append(dict(tag=0, pos=pos, decoded_size=ds, blen=blen))
            pos += blen
        elif tag == 0x01:
            if pos + 9 > n:
                return blocks, -1, False, "trunc-comp-header"
            (ds,) = struct.unpack_from('<I', enc, pos+1)
            (bo,) = struct.unpack_from('<H', enc, pos+5)
            (fo,) = struct.unpack_from('<H', enc, pos+7)
            blen = fo + 10
            blocks.append(dict(tag=1, pos=pos, decoded_size=ds, bo=bo, fo=fo, blen=blen))
            pos += blen
        else:
            return blocks, -1, False, f"badtag-0x{tag:02x}-at-{pos}"

def parse_footer(enc, b):
    p = b['pos'] + b['fo']
    flags, tc, lc, litc, dc = struct.unpack_from('<HHHHH', enc, p)
    modes = [(flags >> (3*i)) & 7 for i in range(4)]
    return dict(flags=flags, token_count=tc, length_count=lc,
                literal_count=litc, distance_count=dc, modes=modes)

def check_constraints(enc, dec_len, blocks):
    errs = []
    for b in blocks:
        if b['tag'] == 1:
            rem = len(enc) - b['pos']
            if rem < 9: errs.append(f"C1@{b['pos']}")
            if b['decoded_size'] == 0: errs.append(f"C2@{b['pos']}")
            if b['decoded_size'] > 0x7fffffff: errs.append(f"C3@{b['pos']}")
            if b['bo'] < 9: errs.append(f"C4@{b['pos']}")
            if b['bo'] > b['fo']: errs.append(f"C5@{b['pos']}")
            if not (b['fo'] < b['decoded_size']): errs.append(f"C6@{b['pos']}")
            if not (b['fo'] + 10 < rem): errs.append(f"C7@{b['pos']}")
            f = parse_footer(enc, b)
            if f['token_count'] == 0: errs.append(f"C8@{b['pos']}")
            if f['token_count'] > b['decoded_size']: errs.append(f"C9@{b['pos']}")
            if f['length_count'] > b['decoded_size']: errs.append(f"C10@{b['pos']}")
            if f['literal_count'] > b['decoded_size']: errs.append(f"C11@{b['pos']}")
            if f['distance_count'] > f['token_count']: errs.append(f"C12@{b['pos']}")
    s = sum(b['decoded_size'] for b in blocks)
    if s != dec_len:
        errs.append(f"SUM-{s}-vs-{dec_len}")
    return errs

if __name__ == "__main__":
    enc = open(sys.argv[1], 'rb').read()
    dec_len = int(sys.argv[2]) if len(sys.argv) > 2 else None
    blocks, tpos, ok, msg = walk(enc)
    print(f"walk ok={ok} msg={msg} nblocks={len(blocks)} enclen={len(enc)} termpos={tpos}")
    for b in blocks:
        if b['tag'] == 0:
            print(f"  raw pos={b['pos']} ds={b['decoded_size']} blen={b['blen']}")
        else:
            f = parse_footer(enc, b)
            print(f"  comp pos={b['pos']} ds={b['decoded_size']} bo={b['bo']} fo={b['fo']} blen={b['blen']} flags=0x{f['flags']:04x} modes={f['modes']} tc={f['token_count']} lc={f['length_count']} litc={f['literal_count']} dc={f['distance_count']}")
    if dec_len is not None:
        print("sumcheck:", "OK" if sum(b['decoded_size'] for b in blocks) == dec_len else "MISMATCH",
              sum(b['decoded_size'] for b in blocks), "vs", dec_len)
        print("constraints:", check_constraints(enc, dec_len, blocks) or "ALL-PASS")
