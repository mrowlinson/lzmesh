#!/usr/bin/env python3
"""walk.py — framing walk + footer/substream parse for LZMESH streams.
Container (from 02 Part A S2, allowed window):
  tag 0x00 raw: 1 + u32le decoded_size + data  => advance 5+size
  tag 0x01 compressed: u32le decoded_size, u16le bitstream_off, u16le footer_off
     => advance footer_off+10
  tag 0xFF end.
Footer (10B at footer_off): u16le flags, token_count, length_count, literal_count, distance_count.
flags: bits2:0 mode_lit, 5:3 mode_tok, 8:6 mode_len, 11:9 mode_dist, 15:12 reserved.
modes: 0 RAW, 1 REPEAT, 2 HUFFMAN.
Byte region [9, bitstream_off): cursor in substream order lit,tok,len,dist.
  RAW consumes count bytes; REPEAT consumes 1 byte (if count>0); HUFFMAN consumes 0.
Token grammar (S3.9): bits7:6 lit_short (3=esc), bit5 new_dist,
  new_dist==0: bits4:3 rep_index, bits2:0 len_short (7=esc)
  new_dist==1: bits4:0 len_short (31=esc). match_length = match_code+2.
Usage: walk.py <encfile> [--dump-tokens] [--dump-all]
Exit 0 if walk exact (sum decoded_size==input len given via --inlen N, terminator on final byte).
"""
import struct, sys

def u16(b, o): return struct.unpack_from('<H', b, o)[0]
def u32(b, o): return struct.unpack_from('<I', b, o)[0]

MODES = {0: 'RAW', 1: 'REPEAT', 2: 'HUFFMAN'}

def parse_token(tok):
    lit_short = (tok >> 6) & 3
    new_dist = (tok >> 5) & 1
    if new_dist:
        len_short = tok & 0x1F
        return {'tok': tok, 'lit_short': lit_short, 'new_dist': 1,
                'len_short': len_short, 'len_limit': 31, 'rep_index': None}
    else:
        rep_index = (tok >> 3) & 3
        len_short = tok & 7
        return {'tok': tok, 'lit_short': lit_short, 'new_dist': 0,
                'len_short': len_short, 'len_limit': 7, 'rep_index': rep_index}

def walk(enc, inlen=None, dump_tokens=False, dump_all=False):
    pos = 0
    blocks = []
    total_raw = 0
    n = len(enc)
    while True:
        if pos >= n:
            return blocks, total_raw, 'OVERFLOW: no terminator'
        tag = enc[pos]
        if tag == 0xFF:
            end = 'OK' if pos == n - 1 else f'TRAILING: term at {pos}, len {n}'
            return blocks, total_raw, end
        elif tag == 0x00:
            if pos + 5 > n: return blocks, total_raw, 'TRUNC raw hdr'
            ds = u32(enc, pos + 1)
            blocks.append({'type': 'raw', 'off': pos, 'decoded_size': ds, 'len': 5 + ds})
            total_raw += ds
            pos += 5 + ds
        elif tag == 0x01:
            if pos + 9 > n: return blocks, total_raw, 'TRUNC comp hdr'
            ds = u32(enc, pos + 1)
            bs = u16(enc, pos + 5)
            fo = u16(enc, pos + 7)
            blen = fo + 10
            b = {'type': 'comp', 'off': pos, 'decoded_size': ds,
                 'bitstream_off': bs, 'footer_off': fo, 'len': blen}
            if pos + fo + 10 > n:
                b['err'] = 'TRUNC footer'
                blocks.append(b); return blocks, total_raw, 'TRUNC footer'
            fp = pos + fo
            flags, tc, lc, lic, dc = struct.unpack_from('<HHHHH', enc, fp)
            b.update({'flags': flags, 'token_count': tc, 'length_count': lc,
                      'literal_count': lic, 'distance_count': dc,
                      'mode_lit': (flags >> 0) & 7, 'mode_tok': (flags >> 3) & 7,
                      'mode_len': (flags >> 6) & 7, 'mode_dist': (flags >> 9) & 7,
                      'reserved': (flags >> 12) & 15})
            # byte region cursor
            cur = pos + 9
            bs_end = pos + bs
            subs = {}
            for name, mode, cnt in (('lit', b['mode_lit'], lic), ('tok', b['mode_tok'], tc),
                                    ('len', b['mode_len'], lc), ('dist', b['mode_dist'], dc)):
                if mode == 0:
                    subs[name] = {'mode': 'RAW', 'off': cur, 'bytes': bytes(enc[cur:cur + cnt])}
                    cur += cnt
                elif mode == 1:
                    nb = 1 if cnt > 0 else 0
                    subs[name] = {'mode': 'REPEAT', 'off': cur, 'bytes': bytes(enc[cur:cur + nb]), 'count': cnt}
                    cur += nb
                elif mode == 2:
                    subs[name] = {'mode': 'HUFFMAN', 'off': None, 'bytes': None}
                else:
                    subs[name] = {'mode': f'RES{mode}', 'off': cur, 'bytes': None}
            b['subs'] = subs
            b['byte_cur_end'] = cur
            b['byte_region_end'] = bs_end
            b['cursor_ok'] = (cur <= bs_end)
            b['bitstream_len'] = fo - bs
            blocks.append(b)
            total_raw += ds
            pos += blen
        else:
            return blocks, total_raw, f'BADTAG 0x{tag:02x} at {pos}'

def main():
    args = sys.argv[1:]
    if not args:
        print('usage: walk.py <encfile> [--inlen N] [--dump-tokens] [--dump-all]'); sys.exit(2)
    fn = args[0]
    inlen = None
    dump_tokens = '--dump-tokens' in args or '--dump-all' in args
    dump_all = '--dump-all' in args
    if '--inlen' in args:
        inlen = int(args[args.index('--inlen') + 1])
    enc = open(fn, 'rb').read()
    blocks, total, end = walk(enc, inlen, dump_tokens, dump_all)
    print(f'file={fn} enclen={len(enc)} nblocks={len(blocks)} sum_raw={total} end={end}'
          + (f' inlen={inlen} match={total == inlen}' if inlen is not None else ''))
    for i, b in enumerate(blocks):
        if b['type'] == 'raw':
            print(f'  b{i}: RAW off={b["off"]} decoded={b["decoded_size"]} len={b["len"]}')
        else:
            print(f'  b{i}: COMP off={b["off"]} decoded={b["decoded_size"]} len={b["len"]} '
                  f'bs_off={b["bitstream_off"]} fo_off={b["footer_off"]} bs_len={b["bitstream_len"]} '
                  f'flags=0x{b["flags"]:04x} res={b["reserved"]} '
                  f'tok={b["token_count"]}/{MODES.get(b["mode_tok"], "?")} '
                  f'len={b["length_count"]}/{MODES.get(b["mode_len"], "?")} '
                  f'lit={b["literal_count"]}/{MODES.get(b["mode_lit"], "?")} '
                  f'dist={b["distance_count"]}/{MODES.get(b["mode_dist"], "?")} '
                  f'cursor_ok={b["cursor_ok"]}')
            if dump_all:
                for name in ('lit', 'tok', 'len', 'dist'):
                    s = b['subs'][name]
                    if s['bytes'] is not None:
                        hx = s['bytes'][:64].hex(' ')
                        more = '' if len(s['bytes']) <= 64 else f' ...({len(s["bytes"])}B)'
                        print(f'      {name} {s["mode"]} off={s["off"]}: {hx}{more}')
                    else:
                        print(f'      {name} {s["mode"]}')
            if dump_tokens and b['subs']['tok']['bytes'] is not None:
                tb = b['subs']['tok']['bytes']
                if b['subs']['tok']['mode'] == 'REPEAT':
                    print(f'      tokens: REPEAT 0x{tb[0]:02x} x{b["token_count"]}' if tb else '      tokens: REPEAT empty')
                    tbs = bytes([tb[0]]) * min(b['token_count'], 64) if tb else b''
                else:
                    tbs = tb[:64]
                    print(f'      tokens: RAW {len(tb)}B: {tb[:64].hex(" ")}' + (f' ...' if len(tb) > 64 else ''))
                for j, t in enumerate(tbs[:32]):
                    p = parse_token(t)
                    if p['new_dist']:
                        print(f'        t{j}: 0x{t:02x} lit={p["lit_short"]} NEW len={p["len_short"]}(/31)')
                    else:
                        print(f'        t{j}: 0x{t:02x} lit={p["lit_short"]} rep{p["rep_index"]} len={p["len_short"]}(/7)')

if __name__ == '__main__':
    main()
