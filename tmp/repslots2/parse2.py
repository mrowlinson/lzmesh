#!/usr/bin/env python3
"""parse2.py — LZMESH stream parser per 02 Part A (S2/S3/S4).
Built solely from allowed spec + black-box. Handles RAW/REPEAT/HUFFMAN,
8-lane bitstream, token replay with recent[].
Usage: python3 -B parse2.py <encfile> [--tokens] [--verify <origfile>]
"""
import struct
import sys

def u16(b, o): return b[o] | (b[o+1] << 8)
def u32(b, o): return b[o] | (b[o+1] << 8) | (b[o+2] << 16) | (b[o+3] << 24)

def revbits(v, L):
    r = 0
    for _ in range(L):
        r = (r << 1) | (v & 1)
        v >>= 1
    return r

class LaneReader:
    """LSB-first bit reader over payload bytes. bitpos absolute in payload."""
    def __init__(self, payload, start_bit):
        self.p = payload
        self.nbits = len(payload) * 8
        self.pos = start_bit
    def tell(self): return self.pos
    def avail(self): return self.nbits - self.pos
    def peek(self, n):
        if n == 0: return 0
        if self.pos + n > self.nbits:
            raise ValueError("lane overrun pos=%d n=%d total=%d" % (self.pos, n, self.nbits))
        v = 0
        for i in range(n):
            b = self.pos + i
            if (self.p[b >> 3] >> (b & 7)) & 1:
                v |= (1 << i)
        return v
    def read(self, n):
        v = self.peek(n)
        self.pos += n
        return v

class HUF:
    """Canonical Huffman decoder from code lengths. decode via reversed codes."""
    def __init__(self, lengths):
        self.lengths = list(lengths)
        self.n = len(lengths)
        self.maxlen = max(lengths) if any(lengths) else 0
        # count per len
        cnt = {}
        for L in lengths:
            if L: cnt[L] = cnt.get(L, 0) + 1
        code = 0
        first = {}
        for L in range(1, self.maxlen + 1):
            code = (code + cnt.get(L - 1, 0)) << 1
            first[L] = code
        # assign ascending symbol order
        self.code_of = {}
        nxt = dict(first)
        for s, L in enumerate(lengths):
            if L:
                self.code_of[s] = (nxt[L], L)
                nxt[L] += 1
        # map (L, code) -> sym
        self.map = {}
        for s, (c, L) in self.code_of.items():
            self.map[(L, c)] = s
    def kraft10(self):
        return sum(1 << (10 - L) for L in self.lengths if L)
    def decode(self, lane):
        v = lane.peek(self.maxlen)
        for L in range(1, self.maxlen + 1):
            cand = revbits(v & ((1 << L) - 1), L)
            s = self.map.get((L, cand))
            if s is not None:
                lane.read(L)
                return s
        raise ValueError("no huffman code found (maxlen=%d)" % self.maxlen)

def parse_index(region):
    rs = len(region)
    if rs < 1: raise ValueError("empty region")
    index_bits = region[-1] >> 3
    if not (1 <= index_bits <= 23):
        raise ValueError("index_bits %d out of range" % index_bits)
    index_size = max(4, (7 * index_bits + 12) // 8)
    if rs <= index_size:
        raise ValueError("region %d <= index %d" % (rs, index_size))
    payload_size = rs - index_size
    idx = region[payload_size:]
    fields = []
    for i in range(7):
        bit = i * index_bits
        by = bit // 8
        # u32le load must have 4 bytes available
        if by + 4 > len(idx):
            # fall back to available bytes (should not happen for valid)
            v = 0
            for k in range(4):
                if by + k < len(idx):
                    v |= idx[by + k] << (8 * k)
        else:
            v = idx[by] | (idx[by+1] << 8) | (idx[by+2] << 16) | (idx[by+3] << 24)
        v = (v >> (bit % 8)) & ((1 << index_bits) - 1)
        fields.append(v)
    return index_bits, index_size, payload_size, fields

def decode_huffman_substream(lanes, count):
    """Read header from lane0, packed lengths round-robin, build table, decode count syms round-robin.
    lanes: list of 8 LaneReader (shared state). Returns (symbols list, debug dict)."""
    dbg = {}
    l0 = lanes[0]
    meta = [l0.read(3) for _ in range(11)]
    dbg['meta'] = list(meta)
    gb = l0.read(32)
    dbg['group_bitmap'] = "%08x" % gb
    if gb == 0:
        raise ValueError("group_bitmap zero")
    mt = HUF(meta)
    ks = mt.kraft10()
    dbg['meta_kraft10'] = ks
    if ks != 1024:
        raise ValueError("meta kraft %d != 1024" % ks)
    used = 8 * bin(gb).count("1")
    dbg['used'] = used
    # packed lengths round-robin starting lane0, symbol i -> lane i%8
    lens = []
    for i in range(used):
        s = mt.decode(lanes[i % 8])
        lens.append(s)
    dbg['packed_lens'] = list(lens)
    full = [0] * 256
    p = 0
    for g in range(32):
        if (gb >> g) & 1:
            for k in range(8):
                full[8*g + k] = lens[p]; p += 1
    assert p == used
    t = HUF(full)
    ks2 = t.kraft10()
    dbg['main_kraft10'] = ks2
    dbg['main_maxlen'] = t.maxlen
    if ks2 != 1024:
        raise ValueError("main kraft %d != 1024" % ks2)
    syms = []
    for i in range(count):
        syms.append(t.decode(lanes[i % 8]))
    return syms, dbg

def parse_compressed_block(src, pos, end):
    """Parse one compressed block at pos. Returns dict with all fields."""
    if pos + 9 > end: raise ValueError("short header")
    tag = src[pos]
    assert tag == 0x01
    decoded_size = u32(src, pos+1)
    bit_off = u16(src, pos+5)
    foot_off = u16(src, pos+7)
    blk_end = pos + foot_off + 10
    if blk_end > end: raise ValueError("block overruns input")
    flags = u16(src, pos+foot_off)
    counts = {
        'tokens': u16(src, pos+foot_off+2),
        'lengths': u16(src, pos+foot_off+4),
        'literals': u16(src, pos+foot_off+6),
        'distances': u16(src, pos+foot_off+8),
    }
    modes = {
        'literals': flags & 7,
        'tokens': (flags >> 3) & 7,
        'lengths': (flags >> 6) & 7,
        'distances': (flags >> 9) & 7,
    }
    reserved = (flags >> 12) & 15
    byte_region = bytes(src[pos+9:pos+bit_off])
    bitstream_region = bytes(src[pos+bit_off:pos+foot_off])
    out = {
        'pos': pos, 'decoded_size': decoded_size, 'bit_off': bit_off,
        'foot_off': foot_off, 'end': blk_end, 'flags': flags, 'modes': modes,
        'counts': counts, 'reserved': reserved,
        'byte_region': byte_region, 'bitstream_region': bitstream_region,
        'huf_dbg': {},
    }
    # byte cursor
    cur = 0
    br = byte_region
    # lane setup if any HUFFMAN
    lanes = None
    if any(m == 2 for m in modes.values()):
        if len(bitstream_region) == 0:
            raise ValueError("HUFFMAN with empty bitstream")
        index_bits, index_size, payload_size, fields = parse_index(bitstream_region)
        out['index_bits'] = index_bits
        out['index_size'] = index_size
        out['payload_size'] = payload_size
        out['lane_lens'] = list(fields)
        payload = bitstream_region[:payload_size]
        starts = []
        s = 0
        for i in range(7):
            starts.append(s)
            s += fields[i]
        starts.append(s)
        lane7len = payload_size - s
        out['lane7len'] = lane7len
        out['lane_starts'] = list(starts)
        if s > payload_size or lane7len < 0:
            raise ValueError("lane starts exceed payload")
        lanes = [LaneReader(payload, st * 8) for st in starts]
    else:
        if len(bitstream_region) != 0:
            out['note'] = 'non-HUFFMAN with nonempty bitstream (%d)' % len(bitstream_region)
    # decode substreams in order 0,1,2,3 (literals,tokens,lengths,distances)
    subs = {}
    for name in ('literals', 'tokens', 'lengths', 'distances'):
        m = modes[name]
        c = counts[name]
        if m == 0:  # RAW
            subs[name] = list(br[cur:cur+c])
            if len(subs[name]) != c:
                raise ValueError("%s RAW overrun" % name)
            cur += c
        elif m == 1:  # REPEAT
            if c == 0:
                subs[name] = []
            else:
                if cur + 1 > len(br):
                    raise ValueError("%s REPEAT overrun" % name)
                subs[name] = [br[cur]] * c
                cur += 1
        elif m == 2:  # HUFFMAN
            syms, dbg = decode_huffman_substream(lanes, c)
            subs[name] = syms
            out['huf_dbg'][name] = dbg
        else:
            raise ValueError("reserved mode %d for %s" % (m, name))
    out['byte_used'] = cur
    out['byte_len'] = len(br)
    if cur > len(br):
        raise ValueError("byte cursor overrun")
    subs['lits'] = subs.pop('literals')
    subs['toks'] = subs.pop('tokens')
    subs['lens'] = subs.pop('lengths')
    subs['dists'] = subs.pop('distances')
    out['subs'] = subs
    # distance suffix pass
    dist_val = []
    if counts['distances'] > 0:
        for i, sym in enumerate(subs['dists']):
            sb = (sym >> 3) & 31
            low3 = sym & 7
            if sb == 0:
                suffix = 0
            else:
                if lanes is None:
                    raise ValueError("suffix bits but no lanes")
                # batched 16, lane i%8 — assignment only
                suffix = lanes[i % 8].read(sb)
            d = (8 << sb) + low3 + 8 * suffix - 7
            dist_val.append(d)
    out['dist_val'] = dist_val
    if lanes is not None:
        out['lane_pos_end'] = [l.tell() for l in lanes]
    return out

def replay_stream(blocks, verbose=False):
    """Replay tokens across blocks. Returns (outlen, events, errors).
    events: list of dicts per token with kind, D, match_len, lit_run, recent_before/after."""
    recent = [1, 1, 1, 1]
    outlen = 0
    events = []
    errors = []
    first_done = False
    for bi, b in enumerate(blocks):
        if b['type'] == 'end':
            continue
        if b['type'] == 'raw':
            if outlen == 0 and not first_done:
                # raw first block: no first-byte rule? rule is for compressed first block;
                # raw bytes just copy. Mark done.
                pass
            outlen += b['decoded_size']
            first_done = True
            continue
        subs = b['subs']
        lits = subs['lits']; toks = subs['toks']; lenb = subs['lens']
        dvals = b['dist_val']
        lit_cur = 0; len_cur = 0; dist_cur = 0
        start_out = outlen
        # first-byte rule
        if outlen == 0:
            if len(lits) == 0:
                errors.append("block%d first-byte rule: literal_count==0" % bi)
                return outlen, events, errors
            outlen += 1; lit_cur = 1
            first_done = True
        def decode_len(short, escape):
            nonlocal len_cur
            if short != escape:
                return short
            if len_cur >= len(lenb):
                raise ValueError("length cursor overrun")
            extra = lenb[len_cur]; len_cur += 1
            if extra == 255:
                if len_cur + 4 > len(lenb):
                    raise ValueError("u32 length overrun")
                extra = lenb[len_cur] | (lenb[len_cur+1] << 8) | (lenb[len_cur+2] << 16) | (lenb[len_cur+3] << 24)
                len_cur += 4
            return escape + extra
        for ti, tok in enumerate(toks):
            rb = list(recent)
            lit_short = (tok >> 6) & 3
            new_dist = (tok >> 5) & 1
            try:
                lit_run = decode_len(lit_short, 3)
            except ValueError as e:
                errors.append("block%d tok%d lit esc: %s" % (bi, ti, e))
                return outlen, events, errors
            if new_dist:
                len_short = tok & 31
                len_limit = 31
                sel = 4
            else:
                rep_index = (tok >> 3) & 3
                len_short = tok & 7
                len_limit = 7
                sel = rep_index
            try:
                mcode = decode_len(len_short, len_limit)
            except ValueError as e:
                errors.append("block%d tok%d len esc: %s" % (bi, ti, e))
                return outlen, events, errors
            mlen = mcode + 2
            if lit_cur + lit_run > len(lits):
                errors.append("block%d tok%d lit overrun %d+%d>%d" % (bi, ti, lit_cur, lit_run, len(lits)))
                return outlen, events, errors
            lit_cur += lit_run
            outlen += lit_run
            if new_dist:
                if dist_cur >= len(dvals):
                    errors.append("block%d tok%d dist exhausted" % (bi, ti))
                    return outlen, events, errors
                d = dvals[dist_cur]; dist_cur += 1
                kind = "NEW"
            else:
                d = recent[sel]
                kind = "REP%d" % sel
            # update recent
            if new_dist:
                d_ins = d
                for j in range(3, 0, -1):
                    recent[j] = recent[j-1]
                recent[0] = d_ins
            else:
                dd = recent[sel]
                for j in range(min(sel, 3), 0, -1):
                    recent[j] = recent[j-1]
                recent[0] = dd
            # C13 check (informational)
            c13 = ""
            if d == 0 or d > (outlen - start_out + start_out):
                # total_bytes_written_so_far = outlen (before match copy)
                if d == 0 or d > outlen:
                    c13 = " C13-FAIL"
            outlen += mlen
            events.append({
                'block': bi, 'tok_idx': ti, 'tok': tok,
                'lit_run': lit_run, 'match_len': mlen, 'D': d,
                'kind': kind, 'recent_before': rb, 'recent_after': list(recent),
                'new_dist': new_dist, 'c13': c13,
            })
        # end-of-block checks
        if outlen != start_out + b['decoded_size']:
            errors.append("block%d C17: wrote %d expect %d" % (bi, outlen - start_out, b['decoded_size']))
        if lit_cur != len(lits):
            errors.append("block%d C18 lit %d/%d" % (bi, lit_cur, len(lits)))
        if dist_cur != len(dvals):
            errors.append("block%d C19 dist %d/%d" % (bi, dist_cur, len(dvals)))
        if len_cur != len(lenb):
            errors.append("block%d C20 lencur %d/%d" % (bi, len_cur, len(lenb)))
    return outlen, events, errors

def parse_stream(src):
    blocks = []
    pos = 0
    n = len(src)
    while True:
        if pos >= n:
            return blocks, ["truncated: no END"]
        tag = src[pos]
        if tag == 0xFF:
            if pos != n - 1:
                return blocks, ["END at %d but len %d (trailing)" % (pos, n)]
            blocks.append({'type': 'end', 'pos': pos})
            return blocks, []
        elif tag == 0x00:
            if pos + 5 > n: return blocks, ["short raw header"]
            ds = u32(src, pos+1)
            blocks.append({'type': 'raw', 'pos': pos, 'decoded_size': ds,
                           'end': pos+5+ds})
            pos += 5 + ds
        elif tag == 0x01:
            b = parse_compressed_block(src, pos, n)
            b['type'] = 'comp'
            blocks.append(b)
            pos = b['end']
        else:
            return blocks, ["bad tag 0x%02x at %d" % (tag, pos)]

def main():
    if len(sys.argv) < 2:
        print("usage: parse2.py <encfile> [--tokens] [--verify <orig>]"); return 2
    fn = sys.argv[1]
    show_tokens = '--tokens' in sys.argv
    verify = None
    if '--verify' in sys.argv:
        i = sys.argv.index('--verify')
        verify = sys.argv[i+1]
    src = open(fn, 'rb').read()
    print("file=%s len=%d" % (fn, len(src)))
    print("hex(head64)=%s" % src[:64].hex(' '))
    blocks, errs = parse_stream(src)
    for e in errs:
        print("STREAM-ERR %s" % e)
    for bi, b in enumerate(blocks):
        if b['type'] == 'end':
            print("block%d END at %d" % (bi, b['pos']))
        elif b['type'] == 'raw':
            print("block%d RAW pos=%d decoded=%d end=%d" % (bi, b['pos'], b['decoded_size'], b['end']))
        else:
            c = b['counts']; m = b['modes']
            print("block%d COMP pos=%d decoded=%d bit_off=%d foot_off=%d end=%d flags=0x%04x res=%d" % (
                bi, b['pos'], b['decoded_size'], b['bit_off'], b['foot_off'], b['end'], b['flags'], b['reserved']))
            print("  counts tok=%d len=%d lit=%d dist=%d modes lit=%d tok=%d len=%d dist=%d byte_used=%d/%d bitregion=%d" % (
                c['tokens'], c['lengths'], c['literals'], c['distances'],
                m['literals'], m['tokens'], m['lengths'], m['distances'],
                b['byte_used'], b['byte_len'], len(b['bitstream_region'])))
            print("  toks=%s" % ' '.join('%02x' % t for t in b['subs']['toks'][:24]))
            print("  lits=%d lens=%d distsym=%s distval=%s" % (
                len(b['subs']['lits']), len(b['subs']['lens']),
                ' '.join('%02x' % t for t in b['subs']['dists'][:24]),
                b['dist_val'][:24]))
            if 'index_bits' in b:
                print("  index_bits=%d index_size=%d payload=%d lanelens=%s lane7=%d starts=%s" % (
                    b['index_bits'], b['index_size'], b['payload_size'],
                    b['lane_lens'], b['lane7len'], b['lane_starts']))
                for sn, dbg in b['huf_dbg'].items():
                    print("  huf[%s] meta=%s gb=%s used=%d mk=%s K10=%s maxlen=%s" % (
                        sn, dbg.get('meta'), dbg.get('group_bitmap'), dbg.get('used'),
                        dbg.get('meta_kraft10'), dbg.get('main_kraft10'), dbg.get('main_maxlen')))
    outlen, events, errs2 = replay_stream(blocks)
    for e in errs2:
        print("REPLAY-ERR %s" % e)
    if show_tokens:
        for ev in events:
            print("tok b%d#%d %02x lit=%d mlen=%d kind=%s D=%d rb=%s ra=%s%s" % (
                ev['block'], ev['tok_idx'], ev['tok'], ev['lit_run'], ev['match_len'],
                ev['kind'], ev['D'], ev['recent_before'], ev['recent_after'], ev['c13']))
    print("replay outlen=%d events=%d" % (outlen, len(events)))
    if verify:
        orig = open(verify, 'rb').read()
        print("verify orig=%d match=%s" % (len(orig), outlen == len(orig)))

if __name__ == '__main__':
    sys.exit(main())
