#!/usr/bin/env python3
"""walk.py — own framing walk per S2.8 (from allowed spec excerpt).
Usage: walk.py <encoded_file> <expected_decoded_len>
Prints blocks, validates exact consumption.
Exit 0 if walk exact, 1 otherwise.
"""
import struct, sys, os

def walk(data):
    """Returns (blocks, ok, err). blocks = list of dicts."""
    blocks = []
    pos = 0
    n = len(data)
    while True:
        if pos >= n:
            return blocks, False, f"ran out at pos {pos} without END"
        tag = data[pos]
        if tag == 0xFF:
            if pos != n - 1:
                return blocks, False, f"END at {pos} but len {n} trailing {n-1-pos}"
            blocks.append({"idx": len(blocks), "tag": tag, "off": pos, "len": 1, "type": "END"})
            return blocks, True, ""
        elif tag == 0x00:
            if pos + 5 > n:
                return blocks, False, f"raw header truncated at {pos}"
            (ds,) = struct.unpack_from('<I', data, pos+1)
            blen = 5 + ds
            if pos + blen > n:
                return blocks, False, f"raw block {len(blocks)} at {pos} ds={ds} overruns {n}"
            blocks.append({"idx": len(blocks), "tag": tag, "off": pos, "len": blen,
                           "type": "RAW", "decoded_size": ds})
            pos += blen
        elif tag == 0x01:
            if pos + 9 > n:
                return blocks, False, f"comp header truncated at {pos}"
            (ds,) = struct.unpack_from('<I', data, pos+1)
            (bso, fso) = struct.unpack_from('<HH', data, pos+5)
            blen = fso + 10
            if pos + blen > n:
                return blocks, False, f"comp block {len(blocks)} at {pos} ds={ds} bso={bso} fso={fso} overruns {n}"
            blocks.append({"idx": len(blocks), "tag": tag, "off": pos, "len": blen,
                           "type": "COMP", "decoded_size": ds,
                           "bitstream_offset": bso, "footer_offset": fso})
            pos += blen
        else:
            return blocks, False, f"bad tag 0x{tag:02x} at {pos}"

def describe_offset(blocks, data, off):
    """Map absolute encoded offset to block/field description."""
    for b in blocks:
        if b["type"] == "END":
            if off == b["off"]:
                return f"block{b['idx']}:END"
            continue
        base = b["off"]
        if not (base <= off < base + b["len"]):
            continue
        rel = off - base
        if b["type"] == "RAW":
            if rel == 0: return f"block{b['idx']}:RAW.tag"
            if 1 <= rel <= 4: return f"block{b['idx']}:RAW.decoded_size[{rel-1}]"
            return f"block{b['idx']}:RAW.data[+{rel-5}]"
        else:
            ds = b["decoded_size"]; bso = b["bitstream_offset"]; fso = b["footer_offset"]
            if rel == 0: return f"block{b['idx']}:COMP.tag"
            if 1 <= rel <= 4: return f"block{b['idx']}:COMP.decoded_size[{rel-1}]"
            if 5 <= rel <= 6: return f"block{b['idx']}:COMP.bitstream_offset[{rel-5}]"
            if 7 <= rel <= 8: return f"block{b['idx']}:COMP.footer_offset[{rel-7}]"
            if 9 <= rel < bso: return f"block{b['idx']}:COMP.byte_region[+{rel-9}/{bso-9}]"
            if bso <= rel < fso: return f"block{b['idx']}:COMP.bitstream[+{rel-bso}/{fso-bso}]"
            if fso <= rel < fso+10: return f"block{b['idx']}:COMP.footer[+{rel-fso}/10]"
            return f"block{b['idx']}:COMP.???rel{rel}"
    return "beyond-END-or-gap"

def first_diff(a, b):
    m = min(len(a), len(b))
    for i in range(m):
        if a[i] != b[i]:
            return i
    if len(a) != len(b):
        return m
    return -1

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(f"usage: {sys.argv[0]} <encoded> <expected_decoded_len>", file=sys.stderr)
        sys.exit(2)
    enc_path = sys.argv[1]
    exp = int(sys.argv[2])
    data = open(enc_path, 'rb').read()
    blocks, ok, err = walk(data)
    total_ds = sum(b.get("decoded_size", 0) for b in blocks if b["type"] in ("RAW", "COMP"))
    print(f"file={enc_path} enclen={len(data)} nblocks={len([b for b in blocks if b['type']!='END'])} total_ds={total_ds} exp={exp} walk_ok={int(ok)}")
    for b in blocks:
        print(f"  {b}")
    if not ok:
        print(f"WALKFAIL {err}")
        sys.exit(1)
    if total_ds != exp:
        print(f"DSSUM_MISMATCH total {total_ds} vs exp {exp}")
        sys.exit(1)
    print("WALK_EXACT")
