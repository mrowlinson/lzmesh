#!/usr/bin/env python3
"""build_patch.py — decoder-neutrality proofs (brief e, 2nd half).
(a) near-win input (d12) re-encoded with FAR (d40): same sb (1->1), patch sym byte + 1 lane bit.
(b) far-win input (d20) re-encoded with NEAR (d4): sb 1->0, rebuild block with emptied lane.
ACCEPT + identical content in both => decoder accepts either => arbitration is encoder-side.
Lane model (from pilot MEASURED): dist i suffix -> lane (i mod 8), LSB-first, bit0 first.
"""
import os, struct, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cell_builder import build_cell
from lzmesh_parse import block_walk, parse_comp_block, u16, u32
from reconstruct import dist_from

HERE = os.path.dirname(os.path.abspath(__file__))

def harness_encode(data):
    open(f"{HERE}/_p_in.bin","wb").write(bytes(data))
    if os.path.exists(f"{HERE}/_p_out.lzmesh"): os.remove(f"{HERE}/_p_out.lzmesh")
    p = subprocess.run([f"{HERE}/am3_harness","encode","E05",f"{HERE}/_p_in.bin",f"{HERE}/_p_out.lzmesh"],
                       capture_output=True, text=True, cwd=HERE)
    return open(f"{HERE}/_p_out.lzmesh","rb").read(), p.stdout

def harness_decode(enc, cap):
    open(f"{HERE}/_p_dec.lzmesh","wb").write(bytes(enc))
    if os.path.exists(f"{HERE}/_p_dec.bin"): os.remove(f"{HERE}/_p_dec.bin")
    p = subprocess.run([f"{HERE}/am3_harness","decode","E05",f"{HERE}/_p_dec.lzmesh",f"{HERE}/_p_dec.bin",str(cap)],
                       capture_output=True, text=True, cwd=HERE)
    import re
    m = re.search(r"dec=(\d+)", p.stdout)
    d = int(m.group(1)) if m else -1
    out = open(f"{HERE}/_p_dec.bin","rb").read() if os.path.exists(f"{HERE}/_p_dec.bin") else None
    return d, out, p.stdout

def lane_layout(enc, blk_pos, bo, fo):
    region = enc[blk_pos+bo:blk_pos+fo]
    if len(region) == 0:
        return {"empty": True}
    ib = region[-1] >> 3
    isize = max(4, (7*ib+12)//8)
    psize = len(region) - isize
    idx = region[psize:]
    fields = []
    for i in range(7):
        bit = i*ib
        # load u32le at payload + bit//8 (S3.3.f)
        at = psize + bit//8
        raw = region[at:at+4] + b"\x00"*4
        v = struct.unpack_from('<I', bytes(raw))[0] >> (bit % 8)
        fields.append(v & ((1 << ib)-1))
    starts, acc = [], 0
    for f in fields:
        starts.append(acc); acc += f
    starts.append(acc)  # lane7 start; lane7 end = psize
    return {"ib": ib, "isize": isize, "psize": psize, "fields": fields,
            "starts": starts, "region_len": len(region)}

def test_a():
    print("=== (a) near-win d12 input re-encoded with FAR d40 ===")
    data, m = build_cell(300, 200, [12, 40], 12)
    enc, _ = harness_encode(data)
    blocks, term = block_walk(enc)
    b = parse_comp_block(enc, blocks[0])
    print(f"modes={b['mode_names']} tok={b['token_count']} dist_syms={b['payloads']['distances'].hex(' ')} bs={b['bitstream_size']}")
    # dist order: tok0 (Q1 d28) = dist0, tok1 (P d12) = dist1, helpers = dist2.. (sb0)
    diss = bytes(b["payloads"]["distances"])
    for i, s in enumerate(diss):
        d, sb, lo = dist_from(s, 0)
        print(f" dist{i}: sym=0x{s:02x} sb={sb} (d@suf0={d})")
    lay = lane_layout(enc, 0, b["bitstream_offset"], b["footer_offset"])
    print("lanes:", lay)
    region = bytearray(enc[b["bitstream_offset"]:b["footer_offset"]])
    print("region hex:", bytes(region).hex(" "))
    # dist1 (P) -> lane1. lane1 byte range:
    psize = lay["psize"]; starts = lay["starts"]; fields = lay["fields"]
    l1s, l1e = starts[1], starts[1]+fields[1]
    print(f"lane1 bytes [{l1s}:{l1e}] = {bytes(region[l1s:l1e]).hex(' ')}")
    # patch: dist1 sym 0x0B (d12 suf0) -> 0x17 (d40 suf1): find sym offset in byte_region
    lit_c, tok_c = b["literal_count"], b["token_count"]
    # byte_region order lit,tok,len,dis (RAW): dis starts at 9+lit+tok+len
    dis_off = 9 + b["literal_count"] + b["token_count"] + b["length_count"]
    patched = bytearray(enc)
    assert patched[dis_off+1] == 0x0B, hex(patched[dis_off+1])
    patched[dis_off+1] = 0x17
    # lane1 first bit 0->1 (LSB of first lane1 byte)
    lb0 = b["bitstream_offset"] + l1s
    print(f"lane1 first byte file_off={lb0} val=0x{patched[lb0]:02x}")
    patched[lb0] |= 0x01
    print(f"patched lane1 byte=0x{patched[lb0]:02x}, sym=0x{patched[dis_off+1]:02x}")
    d, out, txt = harness_decode(bytes(patched), len(data))
    print("decode:", txt.strip())
    print("RESULT-A:", "ACCEPT" if d == len(data) else f"REJECT/OTHER dec={d}",
          "content_match=", (out == bytes(data)) if out else False)
    open(f"{HERE}/neutrality_a_orig.lzmesh","wb").write(bytes(enc))
    open(f"{HERE}/neutrality_a_patched.lzmesh","wb").write(bytes(patched))
    open(f"{HERE}/neutrality_a_input.bin","wb").write(bytes(data))
    return d == len(data) and out == bytes(data)

def test_b():
    print("=== (b) far-win d20 input re-encoded with NEAR d4 ===")
    data, m = build_cell(8000, 5000, [4, 20], 12)
    enc, _ = harness_encode(data)
    blocks, term = block_walk(enc)
    b = parse_comp_block(enc, blocks[0])
    print(f"modes={b['mode_names']} tok={b['token_count']} dist_syms={b['payloads']['distances'].hex(' ')} bs={b['bitstream_size']}")
    diss = bytes(b["payloads"]["distances"])
    for i, s in enumerate(diss):
        d, sb, lo = dist_from(s, 0)
        print(f" dist{i}: sym=0x{s:02x} sb={sb}")
    lay = lane_layout(enc, 0, b["bitstream_offset"], b["footer_offset"])
    print("lanes:", lay)
    # dist0 (P d20 sb1) -> lane0. Patch to d4 (sym 0x03 sb0): lane0 loses its only bit.
    # Simplest robust rebuild: zero the suffix bit AND set sym sb0? Decoder reads sb from sym (0 bits) -> ignores lane. Lane stale bit harmless (never read). NO layout change needed!
    lit_c = b["literal_count"]; tok_c = b["token_count"]; len_c = b["length_count"]
    dis_off = 9 + lit_c + tok_c + len_c
    patched = bytearray(enc)
    print(f"dis bytes at {dis_off}: {bytes(patched[dis_off:dis_off+len(diss)]).hex(' ')}")
    assert patched[dis_off] == 0x0B, hex(patched[dis_off])  # d20 suf1 sym (sb1)
    patched[dis_off] = 0x03  # d4 (sb0)
    # leave lanes untouched (stale bit unread)
    d, out, txt = harness_decode(bytes(patched), len(data))
    print("decode:", txt.strip())
    print("RESULT-B:", "ACCEPT" if d == len(data) else f"REJECT/OTHER dec={d}",
          "content_match=", (out == bytes(data)) if out else False)
    open(f"{HERE}/neutrality_b_orig.lzmesh","wb").write(bytes(enc))
    open(f"{HERE}/neutrality_b_patched.lzmesh","wb").write(bytes(patched))
    open(f"{HERE}/neutrality_b_input.bin","wb").write(bytes(data))
    return d == len(data) and out == bytes(data)

if __name__ == "__main__":
    a = test_a()
    print()
    b = test_b()
    print()
    print(f"NEUTRALITY: A(far-accept)={a} B(near-accept)={b}")
