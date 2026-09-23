#!/usr/bin/env python3
"""Own LZMESH container + E00 block parser. Source: docs/02 S2/S3 (allowed) + own logic.
Usage: blockparse.py <encoded> [--huff] [--trace N] [--offsets]
--huff: full Huffman substream decode (tables, Kraft, symbols). --trace N: bit trace first N lit syms.
"""
import struct
import sys

def u16(b, o): return b[o] | (b[o+1] << 8)
def u32(b, o): return b[o] | (b[o+1] << 8) | (b[o+2] << 16) | (b[o+3] << 24)
def hx(b): return ' '.join(f'{x:02x}' for x in b)

def reverse_bits(c, L):
    r = 0
    for _ in range(L):
        r = (r << 1) | (c & 1); c >>= 1
    return r

class LaneReader:
    def __init__(self, payload, start_bit, overread=b''):
        # overread: bytes following payload in source (mirrors S3.4.a 8B look-ahead
        # into whole remaining source; real decoder reads past payload end).
        self.p = payload + bytes(overread); self.bitpos = start_bit
        self.plen_bits = len(payload) * 8
        self.nbits = len(self.p) * 8
    def overread_consumed(self):
        return max(0, self.bitpos - self.plen_bits)
    def avail(self): return self.nbits - self.bitpos
    def peek(self, n):
        v = 0
        for i in range(n):
            bp = self.bitpos + i
            if bp >= self.nbits: raise IndexError(f'lane overrun at bit {bp}')
            v |= ((self.p[bp // 8] >> (bp % 8)) & 1) << i
        return v
    def take(self, n):
        v = self.peek(n); self.bitpos += n; return v

def build_table(lengths):
    """lengths[sym]=L or 0. Returns (table, max_len, kraft10). table[idx]=(sym,L)."""
    nz = [(s, L) for s, L in enumerate(lengths) if L]
    if not nz: raise ValueError('empty table: no nonzero lengths')
    max_len = max(L for _, L in nz)
    if max_len > 10: raise ValueError(f'max_len {max_len} > 10')
    kraft10 = sum(1 << (10 - L) for _, L in nz)
    count = [0] * (max_len + 1)
    for _, L in nz: count[L] += 1
    code = 0; first = [0] * (max_len + 1)
    for l in range(1, max_len + 1):
        code = (code + count[l - 1]) << 1
        first[l] = code
    nxt = first[:]
    n = 1 << max_len
    table = [None] * n
    codes = {}
    for s in sorted(s for s, _ in nz):
        L = lengths[s]
        c = nxt[L]; nxt[L] += 1
        codes[s] = (c, L)
        idx = reverse_bits(c, L)
        j = idx
        while j < n:
            table[j] = (s, L); j += 1 << L
    if any(e is None for e in table):
        raise ValueError('table incomplete (holes)')
    return table, max_len, kraft10, codes

def decode_sym(lane, table, max_len):
    p = lane.peek(max_len)
    e = table[p]
    if e is None: raise ValueError(f'no entry for peek {p:#x}')
    s, L = e
    raw = lane.take(L)
    return s, L, raw

def parse_huff_substream(name, count, lanes, trace=0):
    """Parse one HUFFMAN substream header + symbols. Mutates lanes. Returns dict."""
    info = {'name': name, 'count': count}
    meta = [lanes[0].take(3) for _ in range(11)]
    info['meta_lengths'] = meta
    gb = lanes[0].take(32)
    info['group_bitmap'] = gb
    info['groups'] = [g for g in range(32) if gb & (1 << g)]
    if gb == 0: raise ValueError('group_bitmap zero')
    mtab, mmax, mkraft, mcodes = build_table(meta)
    info['meta_maxlen'] = mmax; info['meta_kraft10'] = mkraft
    info['meta_kraft_ok'] = (mkraft == 1024)
    used = 8 * len(info['groups'])
    info['used'] = used
    vals = []
    for i in range(used):
        s, L, raw = decode_sym(lanes[i % 8], mtab, mmax)
        vals.append(s)
    info['length_vals'] = vals
    lengths = [0] * 256
    vi = 0
    for g in info['groups']:
        for k in range(8):
            lengths[8 * g + k] = vals[vi]; vi += 1
    info['lengths'] = lengths
    stab, smax, skraft, scodes = build_table(lengths)
    info['sym_maxlen'] = smax; info['sym_kraft10'] = skraft
    info['sym_kraft_ok'] = (skraft == 1024)
    info['codes'] = scodes
    info['alphabet'] = sorted(s for s in range(256) if lengths[s])
    syms = []; tr = []
    for i in range(count):
        ln = i % 8
        bp0 = lanes[ln].bitpos
        s, L, raw = decode_sym(lanes[ln], stab, smax)
        syms.append(s)
        if i < trace:
            c, _ = scodes[s]
            tr.append((i, ln, bp0, L, raw, c, s))
    info['symbols'] = syms
    info['trace'] = tr
    return info

def parse_file(path, do_huff, trace_n, show_offsets):
    data = open(path, 'rb').read()
    print(f'FILE {path} size={len(data)}')
    pos = 0; bi = 0
    out_off = 0
    recents = [1, 1, 1, 1]
    while True:
        if pos >= len(data):
            print('  ERROR: ran out before terminator'); break
        tag = data[pos]
        if tag == 0xFF:
            print(f'  END at {pos} (file size {len(data)}, trailing {len(data)-pos-1})')
            break
        if tag == 0x02:
            print('  BADTAG'); break
        if tag == 0x00:
            D = u32(data, pos + 1)
            print(f'  blk{bi} RAW @file{pos} D={D} total={5+D} bytes[{pos}:{pos+5+D}]')
            if D == 0: print('    INVALID D=0'); break
            out_off += D
            pos += 5 + D
            bi += 1
            continue
        if tag == 0x01:
            D = u32(data, pos + 1)
            bo = u16(data, pos + 5); fo = u16(data, pos + 7)
            print(f'  blk{bi} COMP @file{pos} D={D} bitstream_off={bo} footer_off={fo} total={fo+10}')
            fpos = pos + fo
            flags = u16(data, fpos); tok = u16(data, fpos+2)
            lenc = u16(data, fpos+4); litc = u16(data, fpos+6); distc = u16(data, fpos+8)
            modes = [(flags >> (3*m)) & 7 for m in range(4)]
            mn = {0:'RAW',1:'REPEAT',2:'HUFFMAN'}.get
            print(f'    footer@file{fpos}: flags=0x{flags:04x} tok={tok} len={lenc} lit={litc} dist={distc}')
            print(f'      modes lit={mn(modes[0],"?"+str(modes[0]))} tok={mn(modes[1],"?"+str(modes[1]))} len={mn(modes[2],"?"+str(modes[2]))} dist={mn(modes[3],"?"+str(modes[3]))} res_hi={(flags>>12)&15}')
            print(f'      header bytes: {hx(data[pos:pos+9])}')
            # byte region split
            cur = pos + 9; bend = pos + bo
            counts = [litc, tok, lenc, distc]
            names = ['lit','tok','len','dist']
            payloads = {}
            for m in range(4):
                md = modes[m]; c = counts[m]
                if md == 0:
                    payloads[m] = bytes(data[cur:cur+c]); start = cur; cur += c
                    if show_offsets and c: print(f'      {names[m]} RAW file[{start}:{cur}] ({c}B)')
                elif md == 1:
                    if c == 0:
                        payloads[m] = b''; print(f'      {names[m]} REPEAT count=0 (consumes 0)')
                    else:
                        payloads[m] = bytes([data[cur]]); start = cur; cur += 1
                        if show_offsets: print(f'      {names[m]} REPEAT file[{start}] val=0x{data[start]:02x} x{c}')
                else:
                    payloads[m] = None
            print(f'      byteregion file[{pos+9}:{bend}] ({bend-pos-9}B) cursor_end=file{cur} overrun={cur>bend}')
            if cur > bend: print('      INVALID: cursor passed bitstream_offset')
            if bend < pos+9: print('      INVALID bitstream region')
            # bitstream lanes
            region = bytes(data[pos+bo:pos+fo])
            rsz = len(region)
            if rsz:
                ib = region[-1] >> 3
                isz = max(4, (7*ib+12)//8)
                psz = rsz - isz
                print(f'      bitstream region {rsz}B: index_bits={ib} index_size={isz} payload={psz}B')
                idx = region[psz:]
                lens = []
                for i in range(7):
                    bit = i*ib; by = bit//8; sh = bit%8
                    v = 0
                    for k in range(4):
                        if psz+by+k < rsz: v |= idx[by+k] << (8*k)
                    lens.append((v >> sh) & ((1 << ib) - 1) if ib else 0)
                l7 = psz - sum(lens)
                lens.append(l7)
                starts = [0]*8
                for i in range(1, 8): starts[i] = starts[i-1] + lens[i-1]
                print(f'      lane lens(bytes)={lens} starts={starts} sum={sum(lens)} payload={psz} l7_implicit={l7}')
                print(f'      index bytes: {hx(idx)} (last byte 0x{region[-1]:02x})')
                if do_huff and any(m == 2 for m in modes):
                    payload = region[:psz]
                    ov = bytes(data[pos+bo+psz:pos+bo+psz+16])
                    lanes = [LaneReader(payload, s*8, ov) for s in starts]
                    order = [0, 1, 2, 3]
                    hnames = ['literals','tokens','length_bytes','distances']
                    for m in order:
                        if modes[m] != 2: continue
                        nm = hnames[m]
                        is_lit = (m == 0)
                        inf = parse_huff_substream(nm, counts[m], lanes, trace=trace_n if is_lit else 0)
                        print(f'      HUFF {nm}: count={counts[m]} meta={inf["meta_lengths"]} maxlen={inf["meta_maxlen"]} kraft={inf["meta_kraft10"]}{" OK" if inf["meta_kraft_ok"] else " FAIL"}')
                        print(f'        groups set={len(inf["groups"])} {inf["groups"][:8]}{"..." if len(inf["groups"])>8 else ""} used={inf["used"]}')
                        print(f'        sym maxlen={inf["sym_maxlen"]} kraft={inf["sym_kraft10"]}{" OK" if inf["sym_kraft_ok"] else " FAIL"} alphabet_sz={len(inf["alphabet"])}')
                        ab = inf['alphabet']
                        print(f'        alphabet[0:32]={["%02x"%s for s in ab[:32]]}{"..." if len(ab)>32 else ""}')
                        print(f'        codelens sample={[(f"{s:02x}",inf["lengths"][s]) for s in ab[:16]]}{"..." if len(ab)>16 else ""}')
                        for (i, ln, bp0, L, raw, c, s) in inf['trace']:
                            print(f'        lit[{i}] lane{ln} bit@ {bp0} L={L} rawbits={raw:0{L}b}(lsb-first val 0x{raw:x}) canon=0b{c:0{L}b} sym=0x{s:02x}')
                    print(f'      lane bitpos end={[l.bitpos for l in lanes]} (payload bits={psz*8})')
                    print(f'      lane overread bits consumed={[l.overread_consumed() for l in lanes]}')
            else:
                print('      bitstream EMPTY')
                if any(m == 2 for m in modes): print('      INVALID: HUFFMAN mode with empty bitstream')
            # token + length decode (needs token/len bytes; if HUFFMAN and not decoded, skip)
            # gather token bytes / length bytes when RAW/REPEAT
            tok_bytes = None; len_bytes = None
            if modes[1] == 0: tok_bytes = list(payloads[1])
            elif modes[1] == 1 and tok: tok_bytes = [payloads[1][0]] * tok
            if modes[2] == 0: len_bytes = list(payloads[2])
            elif modes[2] == 1 and lenc: len_bytes = [payloads[2][0]] * lenc
            if tok_bytes is not None and len_bytes is not None:
                cur2 = [0]
                def decode_len(short, esc):
                    if short != esc: return short
                    if cur2[0] >= len(len_bytes): return 'OVERRUN'
                    e = len_bytes[cur2[0]]; cur2[0] += 1
                    if e == 255:
                        if cur2[0] + 4 > len(len_bytes): return 'OVERRUN4'
                        v = struct.unpack_from('<I', bytes(len_bytes[cur2[0]:cur2[0]+4]))[0]
                        cur2[0] += 4
                        return esc + v
                    return esc + e
                print(f'      token decode ({len(tok_bytes)} toks, {len(len_bytes)} lenbytes):')
                for ti, t in enumerate(tok_bytes):
                    ls = t >> 6; nd = (t >> 5) & 1
                    if nd: lsh = t & 0x1F; lim = 31
                    else: rep = (t >> 3) & 3; lsh = t & 7; lim = 7
                    lr = decode_len(ls, 3)
                    mc = decode_len(lsh, lim)
                    ml = mc + 2 if isinstance(mc, int) else mc
                    if nd: print(f'        tok[{ti}]=0x{t:02x} lit_short={ls} NEW_DIST len_short={lsh} -> lit_run={lr} match_code={mc} match_len={ml}')
                    else: print(f'        tok[{ti}]=0x{t:02x} lit_short={ls} rep{rep} len_short={lsh} -> lit_run={lr} match_code={mc} match_len={ml}')
                print(f'      length cursor end={cur2[0]}/{len(len_bytes)} exact={cur2[0]==len(len_bytes)}')
                if show_offsets and modes[1] in (0,1) and tok:
                    # recompute token byte file offset
                    c0 = pos + 9
                    if modes[0]==0: c0 += litc
                    elif modes[0]==1 and litc: c0 += 1
                    print(f'      OFFSETS: tokbyte0=file{c0} lenbytes=file{c0 + (tok if modes[1]==0 else (1 if tok else 0))}..')
            out_off += D
            pos += fo + 10
            bi += 1
            continue
        print(f'  BADTAG 0x{tag:02x} at {pos}')
        break

if __name__ == '__main__':
    args = sys.argv[1:]
    if not args:
        print('usage: blockparse.py <file> [--huff] [--trace N] [--offsets]')
        sys.exit(2)
    do_huff = '--huff' in args
    show_offsets = '--offsets' in args
    trace_n = 0
    if '--trace' in args:
        trace_n = int(args[args.index('--trace') + 1])
    parse_file(args[0], do_huff, trace_n, show_offsets)
