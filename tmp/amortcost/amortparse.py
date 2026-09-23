#!/usr/bin/env python3
"""amortparse — LZMESH block/footer parser per 02 PartA S2-S3 (lines1-1001).
No Huffman decode yet; reports RAW/REPEAT payloads + lane index + suffix bits for suffix-only blocks.
Usage: ./amortparse.py <lzfile>
"""
import struct, sys

def u16(b, o): return b[o] | (b[o+1] << 8)
def u32(b, o): return b[o] | (b[o+1] << 8) | (b[o+2] << 16) | (b[o+3] << 24)

def parse(path):
    b = open(path, 'rb').read()
    n = len(b)
    pos = 0
    blocks = []
    while True:
        if pos >= n:
            return {'err': 'ran out, no END', 'blocks': blocks, 'size': n}
        tag = b[pos]
        if tag == 0xFF:
            if pos != n - 1:
                return {'err': f'END at {pos} but size {n} (trailing)', 'blocks': blocks, 'size': n}
            blocks.append({'type': 'END', 'off': pos})
            break
        elif tag == 0x00:
            if pos + 5 > n: return {'err': 'trunc raw hdr', 'blocks': blocks, 'size': n}
            ds = u32(b, pos+1)
            blocks.append({'type': 'RAW', 'off': pos, 'decoded': ds, 'total': 5+ds})
            pos += 5 + ds
        elif tag == 0x01:
            if pos + 9 > n: return {'err': 'trunc comp hdr', 'blocks': blocks, 'size': n}
            ds = u32(b, pos+1); bo = u16(b, pos+5); fo = u16(b, pos+7)
            tot = fo + 10
            blk = {'type': 'COMP', 'off': pos, 'decoded': ds, 'bit_off': bo, 'foot_off': fo, 'total': tot}
            # footer
            fbase = pos + fo
            if fbase + 10 > n:
                blk['err'] = 'trunc footer'; blocks.append(blk); break
            flags = u16(b, fbase+0); tc = u16(b, fbase+2); lc = u16(b, fbase+4)
            litc = u16(b, fbase+6); dc = u16(b, fbase+8)
            modes = [(flags >> 0) & 7, (flags >> 3) & 7, (flags >> 6) & 7, (flags >> 9) & 7]
            res = (flags >> 12) & 15
            blk.update({'flags': flags, 'tok_c': tc, 'len_c': lc, 'lit_c': litc, 'dist_c': dc,
                        'modes': modes, 'res': res})
            # byte region cursor substream order 0,1,2,3 (lit,tok,len,dist)
            cur = pos + 9
            bend = pos + bo
            counts = [litc, tc, lc, dc]
            names = ['lit', 'tok', 'len', 'dist']
            payloads = {}
            ok = True
            for si in range(4):
                m = modes[si]; c = counts[si]
                if m == 0:  # RAW
                    if cur + c > bend: blk['err'] = f'byteregion overrun {names[si]}'; ok = False; break
                    payloads[names[si]] = bytes(b[cur:cur+c]); cur += c
                elif m == 1:  # REPEAT
                    if c == 0:
                        payloads[names[si]] = b''
                    else:
                        if cur + 1 > bend: blk['err'] = f'byteregion overrun {names[si]}-rep'; ok = False; break
                        payloads[names[si]] = bytes([b[cur]]) * 1  # single stored byte; repeat c times logically
                        blk[names[si]+'_rep_byte'] = b[cur]
                        cur += 1
                elif m == 2:  # HUFFMAN
                    payloads[names[si]] = None
                else:
                    blk['err'] = f'reserved mode {m} {names[si]}'; ok = False; break
            blk['byte_cur_end'] = cur - pos
            blk['payloads'] = {k: (v.hex() if v is not None else 'HUFFMAN') for k, v in payloads.items()}
            # keep raw for token decode
            blk['_raw_payloads'] = payloads
            # bitstream region
            rsize = fo - bo
            blk['region'] = rsize
            if rsize < 0:
                blk['err'] = 'neg region'
            elif rsize == 0:
                blk['lanes'] = 'EMPTY'
            else:
                last = b[pos+fo-1]
                ib = last >> 3
                isize = max(4, (7*ib+12)//8)
                psize = rsize - isize
                blk['index_bits'] = ib; blk['index_size'] = isize; blk['payload_size'] = psize
                if ib < 1 or ib > 23: blk['lane_err'] = f'ib {ib} out of range'
                if psize < 0: blk['lane_err'] = 'neg payload'
                else:
                    # extract 7 lane lens, LSB-first contiguous
                    idx_off = pos+bo+psize
                    # load index bytes
                    idx_bytes = b[idx_off:pos+fo]
                    # bit-extract
                    lens = []
                    for i in range(7):
                        bitpos = i*ib
                        bytepos = bitpos//8; shift = bitpos%8
                        # load u32le at payload+bytepos (need 4 bytes avail)
                        lo = pos+bo+psize+bytepos
                        if lo+4 > n+8:  # loose; index within block so ok if within region
                            pass
                        # read up to 4 bytes from block (may include footer? no, index within region)
                        v = 0
                        for k in range(4):
                            ai = lo+k
                            bv = b[ai] if 0 <= ai < n else 0
                            v |= bv << (8*k)
                        v >>= shift
                        v &= (1<<ib)-1 if ib < 32 else 0xFFFFFFFF
                        lens.append(v)
                    blk['lane_lens'] = lens
                    # lane7 implicit
                    s7 = sum(lens)
                    blk['lane7'] = psize - s7
                    # lane payload hex (first 64B)
                    blk['lane_payload_hex'] = bytes(b[pos+bo:pos+bo+psize]).hex()[:256]
                    blk['index_hex'] = bytes(idx_bytes).hex()
                    # suffix-bit extraction if no HUFFMAN substreams (suffix-only lanes)
                    if all(m != 2 for m in modes):
                        # suffixes: dc suffixes, suffix i from lane i%8, each sb bits LSB-first
                        # need dist symbols to know sb per suffix
                        dsyms = None
                        if modes[3] == 0:
                            dsyms = list(payloads['dist']) if payloads['dist'] is not None else []
                        elif modes[3] == 1:
                            if dc == 0: dsyms = []
                            else: dsyms = [blk.get('dist_rep_byte', 0)] * dc
                        else:
                            dsyms = None
                        if dsyms is not None:
                            sbs = [(s >> 3) & 31 for s in dsyms]
                            # lane bit cursors: lane i starts at sum(lens[:i]), bitpos 0
                            starts = [0]*8
                            acc = 0
                            for i in range(7):
                                starts[i] = acc; acc += lens[i]
                            starts[7] = acc
                            # payload bytes
                            pay = bytes(b[pos+bo:pos+bo+psize])
                            def read_lane(lane, bitpos, nbits):
                                # bitpos = bit offset within lane's stream (from lane start)
                                # byte = lane_start + (bitpos//8), shift = bitpos%8, LSB-first across bytes
                                val = 0
                                for k in range(nbits):
                                    aby = starts[lane] + (bitpos+k)//8
                                    abit = (bitpos+k)%8
                                    if aby < len(pay):
                                        bit = (pay[aby] >> abit) & 1
                                    else:
                                        bit = 0
                                    val |= bit << k
                                return val
                            curs = [0]*8
                            sufs = []
                            for i, sb in enumerate(sbs):
                                lane = i % 8
                                v = read_lane(lane, curs[lane], sb) if sb else 0
                                curs[lane] += sb
                                sufs.append(v)
                            blk['dsym_sb'] = sbs
                            blk['suffix_vals'] = sufs
                            # reconstruct distances
                            dists = []
                            for s, sb, sv in zip(dsyms, sbs, sufs):
                                low3 = s & 7
                                d = (8 << sb) + low3 + 8*sv - 7 if sb < 31 else -1
                                dists.append(d)
                            blk['distances'] = dists
            blocks.append(blk)
            pos += tot
        else:
            return {'err': f'bad tag {tag:#x} at {pos}', 'blocks': blocks, 'size': n}
    return {'blocks': blocks, 'size': n, 'err': None}

def tok_decode(t):
    lit = (t >> 6) & 3; nd = (t >> 5) & 1
    if nd: ls = t & 31; return f'lit{lit} new len{ls}'
    else: ri = (t >> 3) & 3; ls = t & 7; return f'lit{lit} rep{ri} len{ls}'

if __name__ == '__main__':
    r = parse(sys.argv[1])
    print(f"file={sys.argv[1]} size={r['size']} err={r['err']}")
    for i, bl in enumerate(r['blocks']):
        if bl['type'] != 'COMP':
            print(f"  [{i}] {bl}")
            continue
        print(f"  [{i}] COMP off={bl['off']} dec={bl['decoded']} bit={bl['bit_off']} foot={bl['foot_off']} tot={bl['total']}")
        print(f"      flags={bl['flags']:04x} modes={bl['modes']} res={bl['res']} tok={bl['tok_c']} len={bl['len_c']} lit={bl['lit_c']} dist={bl['dist_c']}")
        print(f"      payloads={bl.get('payloads')}")
        if bl.get('tok_c') is not None and bl.get('_raw_payloads', {}).get('tok') is not None:
            tp = bl['_raw_payloads']['tok']
            if bl['modes'][1] == 1:
                print(f"      tok REPEAT byte={tp.hex()} x{bl['tok_c']} ({tok_decode(tp[0]) if len(tp) else ''})")
            else:
                ds = ' '.join(f'{x:02x}({tok_decode(x)})' for x in tp[:32])
                print(f"      tok RAW[{len(tp)}]={ds}{' ...' if len(tp)>32 else ''}")
        print(f"      region={bl.get('region')} ib={bl.get('index_bits')} isz={bl.get('index_size')} psz={bl.get('payload_size')} lanes={bl.get('lane_lens')} l7={bl.get('lane7')}")
        if bl.get('lane_payload_hex') is not None:
            print(f"      payhex={bl.get('lane_payload_hex')} idxhex={bl.get('index_hex')}")
        if bl.get('distances') is not None:
            print(f"      dsym_sb={bl.get('dsym_sb')} suf={bl.get('suffix_vals')} dist={bl.get('distances')}")
        if bl.get('err'): print(f"      ERR {bl.get('err')}")
        if bl.get('lane_err'): print(f"      LANE_ERR {bl.get('lane_err')}")
