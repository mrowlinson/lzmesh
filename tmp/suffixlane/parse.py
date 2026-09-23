#!/usr/bin/env python3
"""Own framing + footer + lane-index parser, re-derived from live bytes.
Spec clauses used as hypotheses under test, not ground truth.
"""
import struct
import sys


def u16(b, o):
    return b[o] | (b[o + 1] << 8)


def u32(b, o):
    return b[o] | (b[o + 1] << 8) | (b[o + 2] << 16) | (b[o + 3] << 24)


def walk_stream(b):
    """Walk blocks. Returns (blocks, end_pos). Each block dict has kind, pos, len."""
    pos = 0
    blocks = []
    n = len(b)
    while True:
        if pos >= n:
            return blocks, None  # truncated, no end marker
        tag = b[pos]
        if tag == 0xFF:
            return blocks, pos
        elif tag == 0x00:
            if pos + 5 > n:
                return blocks, None
            ds = u32(b, pos + 1)
            blocks.append({"kind": "raw", "pos": pos, "len": 5 + ds, "decoded": ds})
            pos += 5 + ds
        elif tag == 0x01:
            if pos + 9 > n:
                return blocks, None
            ds = u32(b, pos + 1)
            bso = u16(b, pos + 5)
            fo = u16(b, pos + 7)
            blocks.append({"kind": "comp", "pos": pos, "len": fo + 10,
                           "decoded": ds, "bso": bso, "fo": fo})
            pos += fo + 10
        else:
            return blocks, None  # bad tag


def parse_footer(b, blk):
    fo = blk["pos"] + blk["fo"]
    flags = u16(b, fo)
    tc = u16(b, fo + 2)
    lc = u16(b, fo + 4)
    litc = u16(b, fo + 6)
    dc = u16(b, fo + 8)
    return {
        "flags": flags,
        "mode_lit": flags & 7,
        "mode_tok": (flags >> 3) & 7,
        "mode_len": (flags >> 6) & 7,
        "mode_dist": (flags >> 9) & 7,
        "reserved": (flags >> 12) & 15,
        "token_count": tc, "length_count": lc,
        "literal_count": litc, "distance_count": dc,
    }


MODE = {0: "RAW", 1: "REPEAT", 2: "HUFFMAN"}


def parse_lanes(b, blk):
    """Lane-index walk. Returns dict or None if region empty."""
    base = blk["pos"]
    bso = blk["bso"]
    fo = blk["fo"]
    region = b[base + bso: base + fo]
    rsz = len(region)
    if rsz == 0:
        return {"region_size": 0, "empty": True}
    ib = region[-1] >> 3
    if ib < 1 or ib > 23:
        return {"region_size": rsz, "empty": False, "index_bits": ib,
                "error": "index_bits out of range 1..23"}
    isize = max(4, (7 * ib + 12) // 8)
    if rsz <= isize:
        return {"region_size": rsz, "empty": False, "index_bits": ib,
                "index_size": isize, "error": "region <= index_size"}
    pay = rsz - isize
    # unpack 7 LSB-first fields of ib bits from index bytes
    idx = region[pay:]
    # load as little-endian bit string
    val = int.from_bytes(idx, "little")
    lens = [(val >> (i * ib)) & ((1 << ib) - 1) for i in range(7)]
    starts = []
    acc = 0
    for L in lens:
        starts.append(acc)
        acc += L
    lane7 = pay - acc
    return {"region_size": rsz, "empty": False, "index_bits": ib,
            "index_size": isize, "payload_size": pay,
            "lane_lens": lens + [lane7], "lane_starts": starts + [acc],
            "index_bytes": idx.hex(), "last_byte": region[-1]}


def byte_region_split(b, blk, f):
    """Split byte_region payloads in substream order for RAW/REPEAT modes.
    Returns dict substream -> bytes consumed (None if HUFFMAN)."""
    base = blk["pos"]
    br = b[base + 9: base + blk["bso"]]
    cur = 0
    out = {}
    for name, key, cntkey in (("lit", "mode_lit", "literal_count"),
                              ("tok", "mode_tok", "token_count"),
                              ("len", "mode_len", "length_count"),
                              ("dist", "mode_dist", "distance_count")):
        m = f[key]
        c = f[cntkey]
        if m == 0:  # RAW
            out[name] = bytes(br[cur:cur + c])
            cur += c
        elif m == 1:  # REPEAT
            out[name] = bytes(br[cur:cur + 1]) if c > 0 else b""
            cur += 1 if c > 0 else 0
        else:
            out[name] = None
    out["_byte_region_len"] = len(br)
    out["_consumed"] = cur
    out["_leftover"] = len(br) - cur
    return out


def show(path):
    b = open(path, "rb").read()
    print(f"file={path} len={len(b)} hex={b[:48].hex(' ')}")
    blocks, end = walk_stream(b)
    print(f"blocks={len(blocks)} end_pos={end} trailing={len(b)-end-1 if end is not None else '?'}")
    tot = sum(x["decoded"] for x in blocks)
    print(f"decoded_sum={tot}")
    for i, blk in enumerate(blocks):
        if blk["kind"] == "raw":
            print(f"  [{i}] raw pos={blk['pos']} len={blk['len']} decoded={blk['decoded']}")
            continue
        f = parse_footer(b, blk)
        print(f"  [{i}] comp pos={blk['pos']} len={blk['len']} decoded={blk['decoded']} "
              f"bso={blk['bso']} fo={blk['fo']}")
        print(f"      flags=0x{f['flags']:04x} modes="
              f"{MODE.get(f['mode_lit'], f['mode_lit'])}/"
              f"{MODE.get(f['mode_tok'], f['mode_tok'])}/"
              f"{MODE.get(f['mode_len'], f['mode_len'])}/"
              f"{MODE.get(f['mode_dist'], f['mode_dist'])} "
              f"rsv={f['reserved']} tok={f['token_count']} len={f['length_count']} "
              f"lit={f['literal_count']} dist={f['distance_count']}")
        br = byte_region_split(b, blk, f)
        print(f"      byte_region len={br['_byte_region_len']} consumed={br['_consumed']} "
              f"leftover={br['_leftover']}")
        for nm in ("lit", "tok", "len", "dist"):
            v = br[nm]
            if v is None:
                print(f"        {nm}: HUFFMAN")
            elif len(v) <= 16:
                print(f"        {nm}: {v.hex(' ') if v else '(empty)'}")
            else:
                print(f"        {nm}: {v[:16].hex(' ')} ... ({len(v)} bytes)")
        L = parse_lanes(b, blk)
        if L.get("empty"):
            print("      bitstream: EMPTY")
        elif "error" in L:
            print(f"      bitstream ERROR: {L}")
        else:
            print(f"      bitstream region={L['region_size']} index_bits={L['index_bits']} "
                  f"index_size={L['index_size']} payload={L['payload_size']} "
                  f"last=0x{L['last_byte']:02x}")
            print(f"        lane_lens={L['lane_lens']} starts={L['lane_starts']} "
                  f"sum7={sum(L['lane_lens'][:7])} idx=[{L['index_bytes']}]")


if __name__ == "__main__":
    for p in sys.argv[1:]:
        show(p)
