#!/usr/bin/env python3
"""blockparse.py — own LZMESH container walk + footer + lane-index parse.
spec basis: 02/S2-S3 (allowed lines 1-1001) + E00HUFF.md shape. no other reads.
usage: python3 blockparse.py <stream.bin> [--hex]
prints per-block: idx tag D bo fo total flags modes tok/len/lit/dist + bitstream index info.
exit 0. errors print REJECT lines, exit 0 still (caller decides).
"""
import struct, sys

def u16(b, o): return struct.unpack_from("<H", b, o)[0]
def u32(b, o): return struct.unpack_from("<I", b, o)[0]

MODEN = {0: "RAW", 1: "REPEAT", 2: "HUFFMAN"}

def parse(path, do_hex=False):
    b = open(path, "rb").read()
    n = len(b)
    pos = 0
    idx = 0
    sumD = 0
    print(f"file={path} size={n}")
    if n == 0:
        print("REJECT empty file (0 bytes, no FF)")
        return
    while True:
        if pos >= n:
            print(f"REJECT pos {pos} >= size {n} (no terminator)")
            return
        tag = b[pos]
        if tag == 0xFF:
            if pos != n - 1:
                print(f"REJECT FF at {pos} but size {n} (trailing {n-1-pos}B)")
            else:
                print(f"END pos={pos} blocks={idx} sumD={sumD}")
            return
        elif tag == 0x00:
            if pos + 5 > n:
                print(f"REJECT raw blk{idx} hdr overrun"); return
            D = u32(b, pos + 1)
            total = 5 + D
            print(f"blk{idx} RAW pos={pos} D={D} total={total}")
            if D == 0:
                print(f"REJECT blk{idx} raw D==0"); return
            if pos + total > n:
                print(f"REJECT blk{idx} raw overrun"); return
            sumD += D
            pos += total
            idx += 1
        elif tag == 0x01:
            if pos + 9 > n:
                print(f"REJECT comp blk{idx} hdr overrun"); return
            D = u32(b, pos + 1)
            bo = u16(b, pos + 5)
            fo = u16(b, pos + 7)
            total = fo + 10
            print(f"blk{idx} COMP pos={pos} D={D} bo={bo} fo={fo} total={total}")
            if D == 0:
                print(f"REJECT blk{idx} D==0"); return
            if bo < 9:
                print(f"REJECT blk{idx} bo<9"); return
            if bo > fo:
                print(f"REJECT blk{idx} bo>fo"); return
            if fo >= D:
                print(f"REJECT blk{idx} fo>=D (C6) fo={fo} D={D}"); return
            if pos + fo + 10 >= n and True:
                # C7: fo+10 < remaining (strict). remaining = n-pos. need pos+fo+10 < n
                if not (pos + fo + 10 < n + 0):  # n includes FF, so < n means >=1 byte follows
                    print(f"REJECT blk{idx} C7 fo+10 !< remaining"); return
            if pos + total > n:
                print(f"REJECT blk{idx} overrun"); return
            fpos = pos + fo
            flags = u16(b, fpos + 0)
            tok = u16(b, fpos + 2)
            lenc = u16(b, fpos + 4)
            litc = u16(b, fpos + 6)
            distc = u16(b, fpos + 8)
            ml = (flags >> 0) & 7; mt = (flags >> 3) & 7
            mlen = (flags >> 6) & 7; md = (flags >> 9) & 7
            resv = (flags >> 12) & 15
            print(f"  footer flags=0x{flags:04x} resv={resv} modes lit={MODEN.get(ml, 'R'+str(ml))} tok={MODEN.get(mt, 'R'+str(mt))} len={MODEN.get(mlen, 'R'+str(mlen))} dist={MODEN.get(md, 'R'+str(md))} tok={tok} len={lenc} lit={litc} dist={distc}")
            if tok == 0:
                print(f"  REJECT C8 tok==0")
            # byte region
            by_start = pos + 9
            by_end = pos + bo
            by_len = by_end - by_start
            # expected byte-region consumption for RAW/REPEAT modes
            exp = 0
            parts = []
            # order lit,tok,len,dist
            for name, mode, cnt in (("lit", ml, litc), ("tok", mt, tok), ("len", mlen, lenc), ("dist-sym", md, distc)):
                if mode == 0:
                    exp += cnt; parts.append(f"{name}:RAW{cnt}")
                elif mode == 1:
                    exp += (1 if cnt > 0 else 0); parts.append(f"{name}:RP{cnt}->1B" if cnt else f"{name}:RP0->0B")
                elif mode == 2:
                    parts.append(f"{name}:H{cnt}")
                else:
                    parts.append(f"{name}:RESV{mode}x{cnt}")
            print(f"  byteregion len={by_len} expect(RAW+RP)={exp} [{'; '.join(parts)}]")
            # dump byteregion hex if small
            if by_len <= 32:
                print(f"  byteregion hex: {b[by_start:by_end].hex(' ')}")
            # bitstream region
            bs_start = pos + bo
            bs_end = pos + fo
            rs = bs_end - bs_start
            if rs == 0:
                print(f"  bitstream EMPTY")
                if 2 in (ml, mt, mlen, md):
                    print(f"  REJECT S3.2.c HUFF with empty bitstream")
            else:
                last = b[bs_end - 1]
                ib = last >> 3
                print(f"  bitstream region={rs}B last=0x{last:02x} index_bits={ib}", end="")
                if ib < 1 or ib > 23:
                    print(f" REJECT index_bits range")
                else:
                    isize = max(4, (7 * ib + 12) // 8)
                    payload = rs - isize
                    print(f" index_size={isize} payload={payload}")
                    if payload < 0:
                        print(f"  REJECT payload<0")
                    else:
                        # lane lens field i: u32le at payload+(i*ib)//8 >> ((i*ib)%8) & mask
                        lens = []
                        ok = True
                        for i in range(7):
                            bitpos = i * ib
                            bytepos = payload + (bitpos // 8)
                            # S3.3.f: u32le load needs 4 bytes in whole remaining source
                            # (like S3.4.a look-ahead), not just region — index sits at
                            # region end, footer+FF follow.
                            if bs_start + bytepos + 4 > len(b):
                                ok = False
                                lens.append(-1)
                                continue
                            w32 = struct.unpack_from("<I", b, bs_start + bytepos)[0]
                            v = (w32 >> (bitpos % 8)) & ((1 << ib) - 1)
                            lens.append(v)
                        lane7 = payload - sum(x for x in lens if x >= 0) if ok else -1
                        print(f"  lane lens0-6={lens} lane7={lane7} sum7={sum(lens) if ok else '?'} payload={payload}")
                        if ok and lane7 < 0:
                            print(f"  REJECT lane7<0")
            if do_hex:
                print(f"  blk hex: {b[pos:pos+total].hex(' ')}")
            sumD += D
            pos += total
            idx += 1
        else:
            print(f"REJECT tag 0x{tag:02x} at {pos}")
            return

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("usage: blockparse.py <stream.bin> [--hex]")
        sys.exit(2)
    parse(sys.argv[1], do_hex=(len(sys.argv) > 2 and sys.argv[2] == "--hex"))
