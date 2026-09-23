#!/usr/bin/env python3
"""huff_peek.py — own minimal S3.8 header peek (lane0 only, no symbol decode).
reads one COMP block: lane0 11x3b meta lengths, Kraft(meta), 32b group bitmap, used count.
spec basis: 02/S3.3-S3.8 (allowed). usage: python3 huff_peek.py <stream.bin> <block_idx> <nheaders>
peeks first <nheaders> HUFFMAN substream headers in decode order (lit,tok,len,dist-sym among H modes).
"""
import struct, sys
from fractions import Fraction

def u16(b, o): return struct.unpack_from("<H", b, o)[0]
def u32(b, o): return struct.unpack_from("<I", b, o)[0]

class Lane:
    def __init__(self, region, start_bit):
        self.r = region; self.bitpos = start_bit
        self.win = 0; self.have = 0
    def refill(self):
        # S3.4: load 8B at byte bitpos, shr intra-bit, sentinel bit63
        byte = self.bitpos // 8
        intra = self.bitpos % 8
        # need 8 bytes in region+pad; pad with zeros if short (peek only)
        buf = self.r[byte:byte+8]
        buf = buf + b"\x00" * (8 - len(buf))
        w = struct.unpack_from("<Q", buf, 0)[0]
        w >>= intra
        w |= (1 << 63)
        self.win = w
        # usable bits: 64-intra-1(sentinel)? track consumed=0
        self.consumed = 0
    def read(self, n):
        v = self.win & ((1 << n) - 1)
        self.win >>= n
        self.consumed += n
        self.bitpos += n
        return v

def peek(path, blk_idx, nhdr):
    b = open(path, "rb").read()
    # walk to block
    pos = 0; idx = 0
    while True:
        tag = b[pos]
        if tag == 0xFF:
            print("END before block"); return
        if tag == 0x00:
            pos += 5 + u32(b, pos+1); idx += 1; continue
        if idx == blk_idx:
            break
        pos += u16(b, pos+7) + 10; idx += 1
    D = u32(b, pos+1); bo = u16(b, pos+5); fo = u16(b, pos+7)
    fpos = pos + fo
    flags = u16(b, fpos)
    ml = [(flags >> s) & 7 for s in (0, 3, 6, 9)]
    names = ["lit", "tok", "len", "dist"]
    hsub = [names[i] for i in range(4) if ml[i] == 2]
    print(f"{path} blk{blk_idx} D={D} bo={bo} fo={fo} flags=0x{flags:04x} H-subs={hsub}")
    region = b[pos+bo:pos+fo]
    # lane starts: parse index
    last = region[-1]; ib = last >> 3
    isize = max(4, (7*ib+12)//8); payload = len(region)-isize
    lens = []
    for i in range(7):
        bp = i*ib; by = payload + bp//8
        w32 = struct.unpack_from("<I", region[by:by+4].ljust(4, b"\x00"))[0]
        lens.append((w32 >> (bp % 8)) & ((1 << ib)-1))
    starts = [0]
    for v in lens: starts.append(starts[-1]+v)
    print(f"  ib={ib} payload={payload} lane_bytes={lens}+{payload-starts[7]}")
    # 8 lanes, shared state across substreams; headers read from lane0 with refills
    lanes = [Lane(region, s*8) for s in starts[:8]]
    for h in range(min(nhdr, len(hsub))):
        lanes[0].refill()
        meta = [lanes[0].read(3) for _ in range(11)]
        lanes[0].refill()
        gbits = lanes[0].read(32)
        # Kraft(meta)
        ks = sum(Fraction(1, 1 << L) for L in meta if L)
        import math
        groups = [(gbits >> g) & 1 for g in range(32)]
        used = 8 * sum(groups)
        print(f"  H#{h} ({hsub[h]}): meta={meta} kraft={ks} {'OK' if ks == 1 else 'FAIL'} maxlen={max(meta)} groups_set={sum(groups)} used={used} bitmap=0x{gbits:08x}")
        # NOTE: symbol lengths decoded round-robin across lanes (not done here); lane state NOT advanced past header except lane0. subsequent H# positions approximate (lane0 only). For single-H blocks exact.
        if h == 0 and len(hsub) > 1:
            print("  (multi-H: only first header positionally exact; rest need symbol decode to advance lanes)")

if __name__ == "__main__":
    peek(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]))
