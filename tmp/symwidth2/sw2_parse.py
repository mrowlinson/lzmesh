#!/usr/bin/env python3
"""sw2_parse.py — minimal LZMESH walk/footer/byteregion/lane-suffix. REPEAT/RAW focus."""
import sys, struct

def u16(b, o): return b[o] | (b[o+1] << 8)
def u32(b, o): return b[o] | (b[o+1] << 8) | (b[o+2] << 16) | (b[o+3] << 24)

def walk(path):
    b = open(path, 'rb').read()
    pos = 0; blks = []
    while True:
        if pos >= len(b): return None, "walk-off-end"
        tag = b[pos]
        if tag == 0xFF:
            if pos != len(b) - 1: return None, f"trailing {len(b)-1-pos}"
            break
        if tag == 0x00:
            if pos + 5 > len(b): return None, "raw-trunc"
            ds = u32(b, pos+1); blks.append(('raw', pos, ds)); pos += 5 + ds
        elif tag == 0x01:
            if pos + 9 > len(b): return None, "comp-trunc"
            ds = u32(b, pos+1); bo = u16(b, pos+5); fo = u16(b, pos+7)
            blks.append(('comp', pos, ds, bo, fo)); pos += fo + 10
        else:
            return None, f"badtag {tag:#x} @{pos}"
    return (b, blks), None

def parse_comp(b, base, ds, bo, fo):
    fbase = base + fo
    flags = u16(b, fbase); tc = u16(b, fbase+2); lc = u16(b, fbase+4)
    litc = u16(b, fbase+6); dc = u16(b, fbase+8)
    ml = flags & 7; mt = (flags >> 3) & 7; mlen = (flags >> 6) & 7; md = (flags >> 9) & 7
    # byte region cursor
    cur = base + 9; bend = base + bo
    regs = {}
    for name, cnt, mode in (('lit', litc, ml), ('tok', tc, mt), ('len', lc, mlen), ('dist', dc, md)):
        if mode == 0: n = cnt; regs[name] = bytes(b[cur:cur+n]) if n else b''
        elif mode == 1: n = 1 if cnt else 0; regs[name] = bytes(b[cur:cur+n]) if n else b''
        else: regs[name] = None; n = 0
        cur += n
        if cur > bend: return None, f"byteregion-over {name}"
    # bitstream region
    rbase = base + bo; rsize = fo - bo
    region = bytes(b[rbase:rbase+rsize]) if rsize else b''
    lanes = [0]*8; ib = None; idxsize = 0; payload = 0
    if rsize:
        ib = region[-1] >> 3
        idxsize = max(4, (7*ib + 12)//8)
        payload = rsize - idxsize
        # lane lens field0..6 (u32 load may overlap footer; read from full buffer)
        lens = []
        for i in range(7):
            bit = i*ib; byte = payload + bit//8; sh = bit % 8
            ab = rbase + byte
            if ab + 4 > len(b): return None, "index-oob"
            w = struct.unpack_from('<I', b, ab)[0]
            lens.append((w >> sh) & ((1 << ib)-1) if ib else 0)
        lanes[:7] = lens
        lanes[7] = payload - sum(lens)
    # distance suffixes: need sb per dist symbol
    out = {'flags': flags, 'tc': tc, 'lc': lc, 'litc': litc, 'dc': dc,
           'ml': ml, 'mt': mt, 'mlen': mlen, 'md': md, 'regs': regs,
           'rsize': rsize, 'ib': ib, 'idxsize': idxsize, 'payload': payload,
           'lanes': lanes, 'region': region}
    return out, None

def lane_bit_reader(region, payload, lanes, lane):
    start = sum(lanes[:lane])
    nbytes = lanes[lane]
    data = region[start:start+nbytes]
    return data

def read_suffixes(p):
    """Read distance suffix bits per S3.5b/S3.6b: batches of 16, i%8 lane, LSB-first."""
    regs = p['regs']
    # dist symbols
    if p['md'] == 0: dsyms = list(regs['dist'])
    elif p['md'] == 1:
        dsyms = [regs['dist'][0]] * p['dc'] if p['dc'] else []
    else: return None, "HUFF-dist-unsupported"
    if len(dsyms) != p['dc']: return None, "dsym-count"
    sbs = [(s >> 3) & 31 for s in dsyms]
    low3 = [s & 7 for s in dsyms]
    # lane bit positions (continue after symbol decode; for RAW/REPEAT-only, start 0)
    # U1 REPEAT cells: no Huffman symbols, so suffix pass starts at bit 0 each lane.
    region = p['region']; payload = p['payload']; lanes = p['lanes']
    # build per-lane byte arrays
    lanebytes = []
    off = 0
    for i in range(8):
        lanebytes.append(region[off:off+lanes[i]]); off += lanes[i]
    bitpos = [0]*8
    sufs = []
    for i, sb in enumerate(sbs):
        ln = i % 8
        data = lanebytes[ln]
        bp = bitpos[ln]
        val = 0
        for k in range(sb):
            by = bp // 8; bi = bp % 8
            if by >= len(data): return None, f"lane{ln}-oob sb={sb} i={i}"
            bit = (data[by] >> bi) & 1
            val |= bit << k
            bp += 1
        bitpos[ln] = bp
        sufs.append(val)
    dists = [(8 << sb) + l3 + 8*s - 7 for sb, l3, s in zip(sbs, low3, sufs)]
    return {'dsyms': dsyms, 'sbs': sbs, 'low3': low3, 'sufs': sufs, 'dists': dists}, None

def main():
    path = sys.argv[1]
    (res, err) = walk(path)
    if err: print(f"WALK-FAIL {err}"); sys.exit(1)
    b, blks = res
    print(f"file={path} len={len(b)} nblk={len(blks)}")
    for bi, blk in enumerate(blks):
        if blk[0] == 'raw':
            print(f" b{bi} RAW pos={blk[1]} ds={blk[2]}")
        else:
            _, pos, ds, bo, fo = blk
            print(f" b{bi} COMP pos={pos} ds={ds} bo={bo} fo={fo} blen={fo+10}")
            p, e = parse_comp(b, pos, ds, bo, fo)
            if e: print(f"  PARSE-FAIL {e}"); continue
            print(f"  flags={p['flags']:04x} tc={p['tc']} lc={p['lc']} litc={p['litc']} dc={p['dc']} "
                  f"ml={p['ml']} mt={p['mt']} mlen={p['mlen']} md={p['md']}")
            for k in ('lit', 'tok', 'len', 'dist'):
                v = p['regs'][k]
                if v is None: print(f"  {k}=HUFFMAN")
                else: print(f"  {k}[{len(v)}]={v[:16].hex() if v else ''}")
            print(f"  region={p['rsize']} ib={p['ib']} idx={p['idxsize']} payload={p['payload']} lanes={p['lanes']}")
            if p['dc'] and p['md'] in (0, 1):
                s, e2 = read_suffixes(p)
                if e2: print(f"  SUF-FAIL {e2}")
                else:
                    for i in range(min(p['dc'], 4)):
                        print(f"  d{i} sym=0x{s['dsyms'][i]:02x} sb={s['sbs'][i]} low3={s['low3'][i]} "
                              f"suf={s['sufs'][i]} dist={s['dists'][i]}")

if __name__ == '__main__':
    main()
