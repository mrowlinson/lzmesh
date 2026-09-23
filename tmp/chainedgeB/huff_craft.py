#!/usr/bin/env python3
"""huff_craft — minimal HUFFMAN tokens encoder + naive decoder.
2-symbol 1-bit codes only (encoder). Decoder general (any lens<=10).
Spec: S3.3-S3.8, S5.6. LSB-first throughout.
"""
import struct

def reverse_bits(v, n):
    r = 0
    for i in range(n):
        if (v >> i) & 1:
            r |= 1 << (n - 1 - i)
    return r

def build_canonical(lengths):
    """lengths[0..n-1], 0=unused. Return (table, max_len) per S3.7, or raise on Kraft fail.
    table size 2^max_len, entries (sym<<8)|len. Kraft: sum 2^(10-len)==1024.
    """
    nz = [(s, l) for s, l in enumerate(lengths) if l]
    if not nz:
        raise ValueError("empty table")
    max_len = max(l for _, l in nz)
    if max_len > 10:
        raise ValueError(f"max_len {max_len}>10")
    s = sum(1 << (10 - l) for _, l in nz)
    if s != 1024:
        raise ValueError(f"Kraft {s}!=1024 lens={sorted(set(l for _,l in nz))}")
    # canonical codes ascending symbol order
    count = [0]*11
    for _, l in nz:
        count[l] += 1
    code = 0
    first = [0]*11
    for ln in range(1, 11):
        code = (code + count[ln-1]) << 1
        first[ln] = code
    next_code = first[:]
    table = [None]*(1<<max_len)
    # ascending symbol order
    for sym in sorted(s for s,_ in nz):
        L = lengths[sym]
        C = next_code[L]
        next_code[L] += 1
        idx = reverse_bits(C, L)
        step = 1<<L
        for j in range(idx, 1<<max_len, step):
            table[j] = (sym<<8)|L
    if any(e is None for e in table):
        raise ValueError("incomplete table fill")
    return table, max_len

class BitWriter:
    def __init__(self):
        self.bits = []  # list of 0/1, first written = bit0
    def write(self, val, n):
        for i in range(n):
            self.bits.append((val>>i)&1)
    def nbits(self):
        return len(self.bits)
    def flush(self):
        nbytes = (len(self.bits)+7)//8
        out = bytearray(nbytes)
        for i, b in enumerate(self.bits):
            if b:
                out[i//8] |= 1<<(i%8)
        return bytes(out)  # zero pad

class LaneReader:
    def __init__(self, data, start, nbytes):
        self.data = data  # payload bytes
        self.start = start
        self.nbytes = nbytes
        self.pos = 0  # bit pos
    def nbits_total(self):
        return self.nbytes*8
    def read(self, n):
        v = 0
        for i in range(n):
            if self.pos >= self.nbytes*8:
                raise ValueError("lane overrun")
            byte = self.data[self.start + self.pos//8]
            bit = (byte>>(self.pos%8))&1
            if bit:
                v |= 1<<i
            self.pos += 1
        return v
    def peek(self, n):
        v = 0
        for i in range(n):
            p = self.pos+i
            if p >= self.nbytes*8:
                raise ValueError("lane peek overrun")
            byte = self.data[self.start + p//8]
            bit = (byte>>(p%8))&1
            if bit:
                v |= 1<<i
        return v
    def skip(self, n):
        self.pos += n
        if self.pos > self.nbytes*8:
            raise ValueError("lane skip overrun")

def encode_tokens_huffman(tok_list):
    """tok_list: list of token bytes, exactly 2 distinct values.
    Returns (payload_bytes, index_bytes, meta_info).
    Lanes: 0..7 BitWriters. Header to lane0, lengths+tokens round-robin.
    """
    distinct = sorted(set(tok_list))
    if len(distinct) != 2:
        raise ValueError(f"need 2 distinct, got {distinct}")
    sym_small, sym_large = distinct
    # groups
    groups = sorted(set(s//8 for s in distinct))
    group_bitmap = sum(1<<g for g in groups)
    used = 8*len(groups)
    # 256 lengths: 1 for distinct, 0 else
    lengths256 = [0]*256
    lengths256[sym_small] = 1
    lengths256[sym_large] = 1
    # validate Kraft (should pass)
    build_canonical(lengths256)
    # meta lengths: values 0 and 1 present in transmitted lengths?
    # transmitted lengths = for each group in ascending, 8 values lengths256[8g..8g+7]
    trans = []
    for g in groups:
        for k in range(8):
            trans.append(lengths256[8*g+k])
    vals = set(trans)
    assert vals == {0,1}, f"unexpected length values {vals}"
    meta_lens = [0]*11
    meta_lens[0] = 1
    meta_lens[1] = 1
    build_canonical(meta_lens)  # validate (11-sym table, but Kraft same? 11 entries, 2 with len1 -> 1024 OK)
    # lanes
    lanes = [BitWriter() for _ in range(8)]
    # header to lane0: 11x3 meta, 32 bitmap
    for ml in meta_lens:
        lanes[0].write(ml, 3)
    lanes[0].write(group_bitmap, 32)
    # lengths round-robin: each 1 bit (0->0,1->1). Meta codes: sym0->0, sym1->1 (ascending).
    for j, lv in enumerate(trans):
        bit = 1 if lv == 1 else 0
        lanes[j % 8].write(bit, 1)
    # tokens round-robin: small->0, large->1
    for i, sym in enumerate(tok_list):
        bit = 0 if sym == sym_small else 1
        lanes[i % 8].write(bit, 1)
    # flush
    lane_bytes = [lw.flush() for lw in lanes]
    maxb = max(len(b) for b in lane_bytes)
    if maxb == 0:
        raise ValueError("empty lanes")
    import math
    index_bits = math.floor(math.log2(maxb)) + 1
    if not (1 <= index_bits <= 23):
        raise ValueError(f"index_bits {index_bits}")
    index_size = max(4, (7*index_bits+12)//8)
    payload = b''.join(lane_bytes)
    payload_size = len(payload)
    # pack index: 7 fields LSB-first contiguous
    # total bits 7*index_bits, packed into index_size bytes (last byte top5 = index_bits)
    total_bits = 7*index_bits
    # build bit array for index fields
    idx_bits = []
    for i in range(7):
        v = len(lane_bytes[i])
        for k in range(index_bits):
            idx_bits.append((v>>k)&1)
    # pack into bytes LSB-first
    idx_bytes = bytearray(index_size)
    for bit_i, b in enumerate(idx_bits):
        if b:
            idx_bytes[bit_i//8] |= 1<<(bit_i%8)
    # OR index_bits into top5 final byte
    idx_bytes[-1] |= (index_bits<<3) & 0xFF
    # verify: top5 of final byte should be index_bits, and spare bits guarantee? S3.3.e says at least 5 spare.
    # Check that field bits don't collide with top5? Top5 are bits 3..7 of final byte? Actually >>3 = top5, so bits 3-7.
    # Our packing may have used those bits for fields. Encoder must ensure fields don't use them? S3.3.e says arithmetic guarantees at least 5 spare bits in final index byte.
    # Let's verify: total_bits =7*index_bits, index_size*8 -5 >= total_bits? (since top5 reserved)
    # index_size = max(4,(7*ib+12)//8). Check: (7*ib+12)//8*8 >=7*ib+12-7 =7*ib+5. Minus5 for top5 => >=7*ib. Good, fields fit in low bits, top5 free.
    # But our packing placed fields starting at bit0 contiguous, which will use low bits first, leaving top5 of final byte free if size correct. However our OR may collide if fields already set those bits? Should be zero there if size correct. Verify.
    # Compute bit pos of top5: final byte bits 3..7 => overall bit indices index_size*8-5 .. index_size*8-1? No, final byte is last byte, bits 3-7 within it => overall bits (index_size-1)*8+3 .. +7.
    # Fields occupy bits 0..total_bits-1. Need total_bits <= (index_size-1)*8+3 (start of top5). Check.
    top_start = (index_size-1)*8+3
    if total_bits > top_start:
        raise ValueError(f"index overflow total{total_bits} top{top_start}")
    # Also need to ensure those top5 bits were zero before OR (they should be, since fields don't reach)
    # Good.
    return payload + bytes(idx_bytes), {'lane_bytes': [len(b) for b in lane_bytes], 'index_bits': index_bits, 'index_size': index_size, 'payload_size': payload_size, 'groups': groups, 'bitmap': group_bitmap}

def parse_bitstream(region):
    """region = bitstream bytes (payload+index). Return (lane_readers, info)."""
    if len(region) < 1:
        raise ValueError("empty region")
    index_bits = region[-1] >> 3
    if not (1 <= index_bits <= 23):
        raise ValueError(f"bad index_bits {index_bits}")
    index_size = max(4, (7*index_bits+12)//8)
    if len(region) <= index_size:
        raise ValueError("region<=index")
    payload_size = len(region) - index_size
    payload = region[:payload_size]
    index_part = region[payload_size:]
    # extract 7 fields
    lens = []
    for i in range(7):
        bit_off = i*index_bits
        byte_off = bit_off//8
        bit_in = bit_off%8
        # load u32le at payload_size+byte_off? Actually index starts at payload_size. Need 4 bytes available? S3.3.f.
        # For naive, just read bits LSB-first from index_part.
        v = 0
        for k in range(index_bits):
            gb = bit_off+k
            byte = index_part[gb//8]
            bit = (byte>>(gb%8))&1
            if bit:
                v |= 1<<k
        lens.append(v)
    # lane7 implicit
    s = sum(lens)
    if s > payload_size:
        raise ValueError(f"lane sum {s}>payload {payload_size}")
    lens.append(payload_size - s)
    # starts
    starts = []
    acc = 0
    for i in range(8):
        starts.append(acc)
        acc += lens[i]
    readers = [LaneReader(payload, starts[i], lens[i]) for i in range(8)]
    return readers, {'index_bits': index_bits, 'index_size': index_size, 'payload_size': payload_size, 'lane_lens': lens}

def decode_huffman_substream(readers, count):
    """Decode one HUFFMAN substream from lane readers (stateful). Return list of symbols.
    Implements S3.8 steps 2-10 (assumes refills implicit).
    """
    # header from lane0: 11x3, 32 bitmap. No batching for header? Plain reads.
    meta_lens = [readers[0].read(3) for _ in range(11)]
    group_bitmap = readers[0].read(32)
    if group_bitmap == 0:
        raise ValueError("group_bitmap zero")
    meta_table, meta_max = build_canonical(meta_lens)
    # used
    pop = bin(group_bitmap).count('1')
    used = 8*pop
    # decode used lengths round-robin (batched 40? For used<=40, single batch. Assignment i%8.)
    # Batching: before each batch of 40, refill all lanes (ignored). Assignment i%8.
    trans = []
    for j in range(used):
        lane = readers[j % 8]
        # decode one symbol with meta table
        v = lane.peek(meta_max)
        ent = meta_table[v]
        L = ent & 0xFF
        lane.skip(L)
        sym = ent >> 8
        trans.append(sym)
    # scatter
    lengths256 = [0]*256
    idx = 0
    for g in range(32):
        if (group_bitmap>>g) & 1:
            for k in range(8):
                lengths256[8*g+k] = trans[idx]
                idx += 1
    assert idx == used
    table, mx = build_canonical(lengths256)
    # decode count symbols round-robin
    out = []
    for i in range(count):
        lane = readers[i % 8]
        v = lane.peek(mx)
        ent = table[v]
        L = ent & 0xFF
        lane.skip(L)
        out.append(ent>>8)
    return out

def build_block_huff_tokens(tok_list, lit_count, lit_mode, lit_payload, len_bytes, dist_symbols, dist_mode, decoded_size):
    """Assemble compressed block with tokens HUFFMAN, others RAW/REPEAT, lengths RAW.
    len_bytes: bytes for length substream (RAW). dist_symbols: bytes (RAW).
    Returns (block_bytes, meta).
    """
    import struct
    assert len(tok_list) >= 1
    bitstream, hinfo = encode_tokens_huffman(tok_list)
    tok_count = len(tok_list)
    len_count = len(len_bytes)
    dist_count = len(dist_symbols) if dist_mode == 0 else None
    if dist_mode != 0:
        raise ValueError("only RAW dist supported here")
    # byte_region in substream order 0,1,2,3: literals, tokens(HUFFMAN->0 bytes), lengths, distances
    # Tokens HUFFMAN consumes 0 byte_region. Lengths RAW, distances RAW.
    byte_region = lit_payload + len_bytes + dist_symbols
    # Note: tokens HUFFMAN -> no payload. Order still 0,1,2,3 but 1 empty.
    bitstream_offset = 9 + len(byte_region)
    footer_offset = bitstream_offset + len(bitstream)
    flags = (lit_mode & 7) | ((2 & 7) << 3) | ((0 & 7) << 6) | ((dist_mode & 7) << 9)
    hdr = struct.pack('<B', 0x01) + struct.pack('<I', decoded_size) + struct.pack('<H', bitstream_offset) + struct.pack('<H', footer_offset)
    ftr = struct.pack('<H', flags) + struct.pack('<H', tok_count) + struct.pack('<H', len_count) + struct.pack('<H', lit_count) + struct.pack('<H', dist_count)
    # checks
    assert decoded_size != 0
    assert decoded_size <= 0x7fffffff
    assert bitstream_offset >= 9
    assert bitstream_offset <= footer_offset
    assert footer_offset < decoded_size, f"C6 {footer_offset}<{decoded_size}"
    assert tok_count != 0 and tok_count <= decoded_size
    assert len_count <= decoded_size
    assert lit_count <= decoded_size
    assert dist_count <= tok_count
    # S3.3.b region>index? bitstream len > index_size? Should hold (payload>0)
    assert len(bitstream) > hinfo['index_size']
    return hdr + byte_region + bitstream + ftr, {'flags': flags, 'tok_count': tok_count, 'len_count': len_count, 'lit_count': lit_count, 'dist_count': dist_count, 'bitstream_offset': bitstream_offset, 'footer_offset': footer_offset, 'hinfo': hinfo}
