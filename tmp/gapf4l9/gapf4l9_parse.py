#!/usr/bin/env python3
"""gapf4l9_parse.py — own block parser: walk/footer/byte_region/tokens/dists/suffix.
Usage: parse.py <in.bin> <in.lz> <far_d> <near_d> <Lnext>
Prints: walk ok, blocks, per-comp-block footer, tokens/dist lens, TAKE/SKIP verdict.
INVALID if any HUFFMAN symbol stream (expect 0 on zeros-sea).
Suffix lanes: LSB-first per-lane readers, i%8 assignment, start bit 0 (all-RAW assumption
verified: if any HUFFMAN, INVALID and no suffix attempt).
"""
import struct
import sys

def u16(b, o): return b[o] | (b[o+1] << 8)
def u32(b, o): return b[o] | (b[o+1] << 8) | (b[o+2] << 16) | (b[o+3] << 24)

def walk(src):
    pos = 0
    blocks = []
    n = len(src)
    while True:
        if pos >= n: return None, "walk-overrun"
        tag = src[pos]
        if tag == 0xFF:
            if pos != n - 1: return None, f"trailing-after-term pos={pos} n={n}"
            blocks.append(("END", pos, 1))
            return blocks, "ok"
        elif tag == 0x00:
            if pos + 5 > n: return None, "raw-trunc"
            ds = u32(src, pos+1)
            blocks.append(("RAW", pos, 5+ds))
            pos += 5 + ds
        elif tag == 0x01:
            if pos + 9 > n: return None, "comp-trunc"
            fo = u16(src, pos+7)
            blocks.append(("COMP", pos, fo+10))
            pos += fo + 10
        else:
            return None, f"badtag {tag:#x} @{pos}"

def parse_comp(src, base):
    ds = u32(src, base+1)
    bo = u16(src, base+5)
    fo = u16(src, base+7)
    fbase = base + fo
    flags = u16(src, fbase+0)
    tok_c = u16(src, fbase+2)
    len_c = u16(src, fbase+4)
    lit_c = u16(src, fbase+6)
    dis_c = u16(src, fbase+8)
    modes = [(flags >> (3*i)) & 7 for i in range(4)]  # lit,tok,len,dis
    # byte region cursor in substream order 0,1,2,3
    cur = base + 9
    bend = base + bo
    streams = {}
    counts = [lit_c, tok_c, len_c, dis_c]
    names = ["lit", "tok", "len", "dis"]
    for i in range(4):
        c = counts[i]; m = modes[i]
        if m == 0:  # RAW
            if cur + c > bend: return None, f"byte-overrun {names[i]}"
            streams[names[i]] = bytes(src[cur:cur+c])
            cur += c
        elif m == 1:  # REPEAT
            if c == 0:
                streams[names[i]] = b""
            else:
                if cur + 1 > bend: return None, f"byte-overrun-rep {names[i]}"
                streams[names[i]] = bytes([src[cur]]) * c
                cur += 1
        elif m == 2:
            return None, f"HUFFMAN-{names[i]} INVALID"
        else:
            return None, f"badmode {m} {names[i]}"
    # suffix bits from lanes (only if dis_c>0)
    dists = []
    if dis_c > 0:
        syms = streams["dis"]
        region = bytes(src[base+bo:base+fo])
        rlen = len(region)
        if rlen == 0:
            # empty bitstream: ok iff all suffix reads are 0 bits (sb==0)
            for i in range(dis_c):
                sym = syms[i]
                sb = sym >> 3
                if sb > 0:
                    return None, f"suffix-needs-lanes-but-empty sym{i}={sym:#x}"
                low3 = sym & 7
                dists.append((8 << sb) + low3 + 0 - 7)
            syms = None  # consumed
            region = None
        else:
            index_bits = region[-1] >> 3
            if not (1 <= index_bits <= 23):
                return None, f"bad-index_bits {index_bits}"
            index_size = max(4, (7*index_bits + 12)//8)
            if rlen <= index_size:
                return None, "region<=index"
            payload_size = rlen - index_size
            # lane lens 0..6 from index, lane7 implicit
            lens = []
            for i in range(7):
                bitpos = i*index_bits
                bytepos = payload_size + bitpos//8
                # u32le load from full src (may extend into footer, S3.3.f)
                abspos = base + bo + bytepos
                if abspos + 4 > len(src):
                    return None, f"index-load-oob-src lane{i}"
                w = u32(src, abspos)
                v = (w >> (bitpos % 8)) & ((1 << index_bits)-1)
                lens.append(v)
            starts = [0]
            for v in lens:
                starts.append(starts[-1]+v)
            if any(s > payload_size for s in starts):
                return None, f"lane-start-oob {starts} plen={payload_size}"
            lens.append(payload_size - starts[7])
            lanes = [region[starts[i]:starts[i]+lens[i]] for i in range(8)]
            # per-lane bit offsets, LSB-first
            bitoff = [0]*8
            def readbits(lane, cnt):
                if cnt == 0: return 0
                total = len(lanes[lane])*8
                if bitoff[lane]+cnt > total:
                    raise ValueError(f"lane{lane}-oob bit={bitoff[lane]} cnt={cnt} total={total}")
                val = 0
                for k in range(cnt):
                    bp = bitoff[lane]+k
                    by = lanes[lane][bp//8]
                    bit = (by >> (bp % 8)) & 1
                    val |= (bit << k)
                bitoff[lane] += cnt
                return val
            try:
                for i in range(dis_c):
                    sym = syms[i]
                    sb = sym >> 3
                    low3 = sym & 7
                    suf = readbits(i % 8, sb)
                    d = (8 << sb) + low3 + 8*suf - 7
                    dists.append(d)
            except ValueError as e:
                return None, f"suffix-{e}"
    # replay tokens -> (dist,len,newflag) per token
    toks = streams["tok"]
    lens_b = streams["len"]
    lcur = [0]  # length cursor (list for closure)
    def decode_len(short, escape):
        if short != escape: return short
        if lcur[0] >= len(lens_b): raise ValueError("len-exhaust")
        ex = lens_b[lcur[0]]; lcur[0] += 1
        if ex == 255:
            if lcur[0]+4 > len(lens_b): raise ValueError("len-u32-oob")
            ex = u32(lens_b, lcur[0]); lcur[0] += 4
        return escape + ex
    recent = [1,1,1,1]
    events = []
    di = 0
    try:
        for t in toks:
            lit_short = (t >> 6) & 3
            new_dist = (t >> 5) & 1
            if new_dist:
                len_short = t & 31
                llen = decode_len(lit_short, 3)
                mcode = decode_len(len_short, 31)
                mlen = mcode + 2
                if di >= len(dists): raise ValueError("dis-exhaust")
                d = dists[di]; di += 1
                sel = 4
            else:
                rep = (t >> 3) & 3
                len_short = t & 7
                llen = decode_len(lit_short, 3)
                mcode = decode_len(len_short, 7)
                mlen = mcode + 2
                d = recent[rep]
                sel = rep
            # MTF update
            for j in range(min(sel,3), 0, -1):
                recent[j] = recent[j-1]
            recent[0] = d
            events.append((d, mlen, new_dist, llen, t))
    except ValueError as e:
        return None, f"replay-{e}"
    info = dict(ds=ds, bo=bo, fo=fo, flags=flags, modes=modes,
                tok_c=tok_c, len_c=len_c, lit_c=lit_c, dis_c=dis_c,
                dists=dists, events=events)
    return info, "ok"

def main():
    inp, lz, far_d, near_d, Lnext = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    src = open(lz, "rb").read()
    blocks, msg = walk(src)
    if blocks is None:
        print(f"walk=FAIL {msg}"); sys.exit(1)
    n_in = len(open(inp, "rb").read())
    # sum decoded sizes
    total = 0
    for typ, pos, ln in blocks:
        if typ in ("RAW", "COMP"):
            total += u32(src, pos+1)
    wok = (total == n_in)
    print(f"walk={msg} blocks={len(blocks)} sum={total} n={n_in} sumok={int(wok)}")
    # find intended in COMP blocks: exact-len NEW matches
    found_take = []
    found_skip = []
    for typ, pos, ln in blocks:
        if typ != "COMP": continue
        info, m = parse_comp(src, pos)
        if info is None:
            print(f" block@{pos} PARSE-FAIL {m}")
            continue
        print(f" block@{pos} ds={info['ds']} flags={info['flags']:04x} modes={info['modes']} "
              f"tok={info['tok_c']} len={info['len_c']} lit={info['lit_c']} dis={info['dis_c']}")
        for idx, (d, ml, nd, llen, t) in enumerate(info["events"][:12]):
            print(f"   tidx{idx} d={d} len={ml} new={nd} lit={llen} tok={t:02x}")
        for idx, (d, ml, nd, llen, t) in enumerate(info["events"]):
            if nd == 1 and d == far_d and ml == 7:
                found_take.append((pos, idx))
            if nd == 1 and d == near_d and ml == Lnext:
                found_skip.append((pos, idx))
    take = len(found_take) > 0
    skip = len(found_skip) > 0
    if take and not skip: verdict = "TAKE"
    elif skip and not take: verdict = "SKIP"
    elif take and skip: verdict = f"BOTH take{found_take[0]} skip{found_skip[0]}"
    else: verdict = "NEITHER"
    print(f"intended far={far_d}/7 near={near_d}/{Lnext} take={found_take} skip={found_skip} VERDICT={verdict}")

if __name__ == "__main__":
    main()
