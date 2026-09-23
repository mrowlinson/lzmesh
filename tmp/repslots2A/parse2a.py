#!/usr/bin/env python3
"""parse2a — S2/S3 RAW+REPEAT + lane suffix parser (fresh, from Part A)."""
import struct, sys

def u16(b, o): return b[o] | (b[o+1] << 8)
def u32(b, o): return b[o] | (b[o+1] << 8) | (b[o+2] << 16) | (b[o+3] << 24)

def parse_bitstream(region):
    """region: bytes of bitstream region. Returns dict with lanes."""
    if len(region) == 0:
        return {"index_bits": None, "index_size": 0, "payload_size": 0,
                "lane_lens": [0]*8, "lane_starts": [0]*8, "payload": b""}
    ib = region[-1] >> 3
    if not (1 <= ib <= 23):
        raise ValueError(f"index_bits {ib} out of range")
    isize = max(4, (7 * ib + 12) // 8)
    if len(region) <= isize:
        raise ValueError("region <= index")
    psize = len(region) - isize
    payload = region[:psize]
    idx = region[psize:]
    lens = []
    for i in range(7):
        bit = i * ib
        byte = bit // 8
        sh = bit % 8
        # load u32le at payload-relative? No: index bytes start at psize.
        # field read: u32le at psize + byte, shr sh, mask.
        # idx is region[psize:], so offset byte within idx.
        v = 0
        for k in range(4):
            o = byte + k
            by = idx[o] if o < len(idx) else 0
            v |= by << (8 * k)
        v = (v >> sh) & ((1 << ib) - 1) if ib else 0
        lens.append(v)
    s = sum(lens)
    l7 = psize - s
    lens.append(l7)
    starts = []
    acc = 0
    for L in lens:
        starts.append(acc); acc += L
    return {"index_bits": ib, "index_size": isize, "payload_size": psize,
            "lane_lens": lens, "lane_starts": starts, "payload": payload}

def lane_read_bit(lanes, lane, bitpos):
    st = lanes["lane_starts"][lane]; ln = lanes["lane_lens"][lane]
    payload = lanes["payload"]
    if bitpos // 8 >= ln:
        raise ValueError(f"lane {lane} overrun bitpos {bitpos} len {ln}")
    by = payload[st + bitpos // 8]
    return (by >> (bitpos % 8)) & 1

def lane_read_bits(lanes, lane, start, n):
    v = 0
    for t in range(n):
        v |= lane_read_bit(lanes, lane, start + t) << t
    return v

def decode_distances(syms, lanes, start_pos=None):
    """syms: list of symbol bytes. Returns (distances, end_pos). start_pos: 8 lane bit offsets."""
    if start_pos is None: pos = [0]*8
    else: pos = list(start_pos)
    out = []
    for j, sb in enumerate(syms):
        sfx_bits = (sb >> 3) & 0x1F
        low3 = sb & 7
        if sfx_bits == 0:
            sfx = 0
        else:
            lane = j % 8
            sfx = lane_read_bits(lanes, lane, pos[lane], sfx_bits)
            pos[lane] += sfx_bits
        d = (8 << sfx_bits) + low3 + 8 * sfx - 7
        out.append(d)
    return out, pos

def parse_stream(data):
    blocks = []
    pos = 0
    n = len(data)
    while True:
        if pos >= n: raise ValueError("no END")
        tag = data[pos]
        if tag == 0xFF:
            blocks.append({"type": "END", "offset": pos})
            if pos != n - 1:
                raise ValueError(f"trailing after END: pos {pos} n {n}")
            break
        elif tag == 0x00:
            if pos + 5 > n: raise ValueError("trunc raw hdr")
            ds = u32(data, pos+1)
            blocks.append({"type": "RAW", "offset": pos, "decoded_size": ds,
                           "total": 5+ds})
            pos += 5 + ds
        elif tag == 0x01:
            if pos + 9 > n: raise ValueError("trunc comp hdr")
            ds = u32(data, pos+1); bo = u16(data, pos+5); fo = u16(data, pos+7)
            total = fo + 10
            if pos + total > n: raise ValueError(f"comp overrun fo={fo} total={total}")
            br = data[pos+9:pos+bo] if bo >= 9 else b""
            bs = data[pos+bo:pos+fo]
            ft = data[pos+fo:pos+fo+10]
            flags = u16(ft, 0); tc = u16(ft, 2); lc = u16(ft, 4)
            litc = u16(ft, 6); dc = u16(ft, 8)
            modes = [(flags >> (3*i)) & 7 for i in range(4)]
            # byte region cursor in order lit,tok,len,dist-sym
            cur = 0
            subs = {}
            for idx, name, cnt in [(0,"lit",litc),(1,"tok",tc),(2,"len",lc),(3,"dsym",dc)]:
                m = modes[idx]
                if m == 0:  # RAW
                    subs[name] = list(br[cur:cur+cnt]); cur += cnt
                elif m == 1:  # REPEAT
                    if cnt == 0:
                        subs[name] = []
                    else:
                        if cur >= len(br): raise ValueError("repeat overrun")
                        subs[name] = [br[cur]] * cnt; cur += 1
                elif m == 2:
                    subs[name] = None  # HUFFMAN
                else:
                    raise ValueError(f"reserved mode {m}")
            if cur > len(br): raise ValueError("byte region overrun")
            lanes = parse_bitstream(bs)
            # decode distances if dsym RAW/REPEAT
            dists = None; lane_end = None
            if subs["dsym"] is not None:
                # suffix pass starts at 0 if no Huffman consumed lanes.
                # If any HUFFMAN present, start unknown -> still try 0 but flag.
                try:
                    dists, lane_end = decode_distances(subs["dsym"], lanes, [0]*8)
                except Exception as e:
                    dists = f"SUFFIX-ERR: {e}"
            blocks.append({"type": "COMP", "offset": pos, "decoded_size": ds,
                           "bitstream_offset": bo, "footer_offset": fo, "total": total,
                           "flags": flags, "modes": modes, "token_count": tc,
                           "length_count": lc, "literal_count": litc,
                           "distance_count": dc, "subs": subs, "lanes": lanes,
                           "distances": dists, "lane_end": lane_end,
                           "byte_region": br, "bitstream": bs, "footer": ft})
            pos += total
        else:
            raise ValueError(f"bad tag {tag:#x} at {pos}")
    return blocks

def replay_tokens(blk, recent_init=(1,1,1,1), out_base=0):
    """Replay token list to per-token details. Returns list of dicts.
    out_base: bytes written before this block (for C13, first-byte rule needs global 0)."""
    toks = blk["subs"]["tok"]; lens = blk["subs"]["len"]
    dists = blk["distances"]
    if toks is None or lens is None or not isinstance(dists, list):
        return [{"err": "HUFFMAN-present-or-suffix-err"}]
    recent = list(recent_init)
    li = 0  # literal cursor (count consumed, not needed for token parse except lit_run)
    lenc = 0  # length cursor (index into lens list)
    dc = 0
    out = []
    # first-byte rule: if global offset 0, first literal emitted before tokens.
    # For token replay we just track recent; lit consumption matters for C15 but skip strict.
    wrote = out_base
    first = (out_base == 0)
    if first:
        if blk["literal_count"] == 0:
            return [{"err": "first-byte-no-lit"}]
        li = 1; wrote = 1
    for ti, t in enumerate(toks):
        lit_short = (t >> 6) & 3
        new = (t >> 5) & 1
        rb = list(recent)
        if new:
            len_short = t & 0x1F; limit = 31
            rep = None
        else:
            rep = (t >> 3) & 3
            len_short = t & 7; limit = 7
        # decode lit_run
        if lit_short != 3:
            lit_run = lit_short
        else:
            if lenc >= len(lens): return out + [{"err": f"len-overrun lit tok{ti}"}]
            ex = lens[lenc]; lenc += 1
            if ex == 255:
                if lenc + 4 > len(lens): return out + [{"err": "len-u32-overrun"}]
                ex = lens[lenc] | (lens[lenc+1] << 8) | (lens[lenc+2] << 16) | (lens[lenc+3] << 24)
                lenc += 4
            lit_run = 3 + ex
        # decode match_code
        if len_short != limit:
            mc = len_short
        else:
            if lenc >= len(lens): return out + [{"err": f"len-overrun match tok{ti}"}]
            ex = lens[lenc]; lenc += 1
            if ex == 255:
                if lenc + 4 > len(lens): return out + [{"err": "len-u32-overrun2"}]
                ex = lens[lenc] | (lens[lenc+1] << 8) | (lens[lenc+2] << 16) | (lens[lenc+3] << 24)
                lenc += 4
            mc = limit + ex
        ml = mc + 2
        if new:
            if dc >= len(dists): return out + [{"err": f"dist-overrun tok{ti}"}]
            d = dists[dc]; dc += 1
            sel = 4
        else:
            d = recent[rep]; sel = rep
        # update recent
        for j in range(min(sel, 3), 0, -1):
            recent[j] = recent[j-1]
        recent[0] = d
        li += lit_run; wrote += lit_run + ml
        out.append({"idx": ti, "tok": f"{t:02x}", "lit": lit_run, "new": new,
                    "rep": rep, "mlen": ml, "dist": d, "recent_before": rb,
                    "recent_after": list(recent)})
    return out

def fmt_block(blk):
    if blk["type"] != "COMP": return f"{blk['type']} off={blk['offset']}"
    s = (f"COMP off={blk['offset']} dec={blk['decoded_size']} bo={blk['bitstream_offset']} "
         f"fo={blk['footer_offset']} flags={blk['flags']:04x} modes={blk['modes']} "
         f"tok={blk['token_count']} len={blk['length_count']} lit={blk['literal_count']} "
         f"dist={blk['distance_count']}")
    if blk["subs"]["tok"] is not None:
        s += f"\n  toks={' '.join(f'{b:02x}' for b in blk['subs']['tok'])}"
    else: s += "\n  toks=HUFFMAN"
    if isinstance(blk["distances"], list):
        s += f"\n  dsyms={' '.join(f'{b:02x}' for b in blk['subs']['dsym'])}"
        s += f"\n  dists={blk['distances']}"
    else: s += f"\n  dists={blk['distances']}"
    if blk["subs"]["len"] is not None:
        s += f"\n  lens={' '.join(f'{b:02x}' for b in blk['subs']['len'])}"
    L = blk["lanes"]
    s += (f"\n  lanes ib={L['index_bits']} ps={L['payload_size']} "
          f"lens={L['lane_lens']} end={blk['lane_end']}")
    return s

if __name__ == "__main__":
    data = open(sys.argv[1], "rb").read()
    blks = parse_stream(data)
    for b in blks:
        print(fmt_block(b))
        if b["type"] == "COMP":
            # chain recent across blocks (persist)
            pass
    # replay with chaining
    recent = (1,1,1,1); base = 0
    for b in blks:
        if b["type"] == "COMP":
            det = replay_tokens(b, recent, base)
            for d in det:
                print("  tokdet", d)
            if det and "recent_after" in det[-1]:
                recent = tuple(det[-1]["recent_after"])
            base += b["decoded_size"]
        elif b["type"] == "RAW":
            base += b["decoded_size"]
