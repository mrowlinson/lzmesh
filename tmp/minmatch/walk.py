#!/usr/bin/env python3
"""Own framing walk + footer parse. Verifies S2 block walk independently."""
import struct, sys

def walk(blob):
    """Returns (blocks, ok, err). blocks = list of dicts."""
    blocks = []
    pos = 0
    n = len(blob)
    while True:
        if pos >= n:
            return blocks, False, f"ran out at pos {pos}"
        tag = blob[pos]
        if tag == 0xFF:
            if pos != n - 1:
                return blocks, False, f"terminator at {pos} but len {n} (trailing {n-1-pos})"
            return blocks, True, "ok"
        elif tag == 0x00:
            if pos + 5 > n:
                return blocks, False, "trunc raw header"
            raw_size = struct.unpack_from('<I', blob, pos+1)[0]
            blocks.append({"type": "raw", "off": pos, "raw_size": raw_size, "total": 5+raw_size})
            pos += 5 + raw_size
        elif tag == 0x01:
            if pos + 9 > n:
                return blocks, False, "trunc comp header"
            dec_size = struct.unpack_from('<I', blob, pos+1)[0]
            bs_off = struct.unpack_from('<H', blob, pos+5)[0]
            f_off = struct.unpack_from('<H', blob, pos+7)[0]
            blocks.append({"type": "comp", "off": pos, "raw_size": dec_size,
                           "bs_off": bs_off, "f_off": f_off, "total": f_off+10})
            pos += f_off + 10
        else:
            return blocks, False, f"bad tag 0x{tag:02x} at {pos}"

def parse_footer(blob, blk):
    """Parse footer of a comp block. Returns dict or raises."""
    if blk["type"] != "comp":
        return None
    base = blk["off"]
    fpos = base + blk["f_off"]
    flags, tc, lc_len, lc_lit, dc = struct.unpack_from('<HHHHH', blob, fpos)
    modes = [(flags >> (3*i)) & 7 for i in range(4)]
    res = (flags >> 12) & 15
    bs = base + blk["bs_off"]
    byte_region = blob[base+9:bs]
    bitstream = blob[bs:fpos]
    return {"flags": flags, "modes": modes, "res": res, "tc": tc, "lc_len": lc_len,
            "lc_lit": lc_lit, "dc": dc, "byte_region": byte_region, "bitstream": bitstream,
            "fpos": fpos}

def split_byte_region(footer):
    """Split byte_region by RAW/REPEAT consumption in substream order.
    Returns dict with per-substream payload slices, or None if HUFFMAN present."""
    modes = footer["modes"]
    tc, ll, li, dc = footer["tc"], footer["lc_len"], footer["lc_lit"], footer["dc"]
    counts = [li, tc, ll, dc]
    br = footer["byte_region"]
    cur = 0
    out = {}
    names = ["lit", "tok", "len", "dist"]
    for i, name in enumerate(names):
        m, c = modes[i], counts[i]
        if m == 0:  # RAW
            out[name] = br[cur:cur+c]
            cur += c
        elif m == 1:  # REPEAT
            if c == 0:
                out[name] = b""
            else:
                # REPEAT with count>0 consumes 1 byte; count==0 consumes 0
                out[name] = br[cur:cur+1] * 0 + br[cur:cur+1]  # single byte
                cur += 1
        elif m == 2:  # HUFFMAN
            out[name] = None
        else:
            out[name] = None
    out["_consumed"] = cur
    out["_brlen"] = len(br)
    return out

def decode_token_byte(t):
    lit_short = (t >> 6) & 3
    new_dist = (t >> 5) & 1
    if new_dist == 0:
        rep = (t >> 3) & 3
        len_short = t & 7
        len_limit = 7
    else:
        rep = None
        len_short = t & 31
        len_limit = 31
    return {"lit_short": lit_short, "new_dist": new_dist, "rep": rep,
            "len_short": len_short, "len_limit": len_limit}

if __name__ == "__main__":
    for path in sys.argv[1:]:
        blob = open(path, "rb").read()
        blocks, ok, err = walk(blob)
        print(f"== {path} len={len(blob)} ok={ok} {err} nblocks={len(blocks)}")
        tot = sum(b["raw_size"] for b in blocks)
        print(f"   sum raw_size={tot}")
        for b in blocks:
            print(f"   {b}")
            if b["type"] == "comp":
                try:
                    f = parse_footer(blob, b)
                    print(f"     flags=0x{f['flags']:04x} modes={f['modes']} res={f['res']} "
                          f"tc={f['tc']} ll={f['lc_len']} li={f['lc_lit']} dc={f['dc']} "
                          f"brlen={len(f['byte_region'])} bslen={len(f['bitstream'])}")
                    sp = split_byte_region(f)
                    print(f"     br split consumed={sp['_consumed']}/{sp['_brlen']}")
                    for k in ["lit", "tok", "len", "dist"]:
                        v = sp[k]
                        if v is None:
                            print(f"       {k}: HUFFMAN")
                        else:
                            print(f"       {k}: len={len(v)} hex={v[:32].hex()} {'...' if len(v)>32 else ''}")
                            if k == "tok" and len(v) > 0 and len(v) <= 16:
                                for byte in v:
                                    print(f"         tok 0x{byte:02x} {decode_token_byte(byte)}")
                except Exception as e:
                    print(f"     footer parse FAIL: {e}")
