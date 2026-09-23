#!/usr/bin/env python3
"""(b) hand-patch lane pads bit1 0->1 and 1->0 in 6 valid streams. ACCEPT? SAME/DIFFER?"""
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import enc_bytes, block_walk, parse_comp_block, total_decoded
from flip import classify

HERE = os.path.dirname(os.path.abspath(__file__))

def get_lane_abs(enc, block_i, lane_i):
    blocks, tpos, ok = block_walk(enc)
    pb = parse_comp_block(enc, blocks[block_i])
    lane = pb["lanes"][lane_i]
    return lane["abs_start"] + lane["len"] - 1, pb

def patch_and_classify(name, data, block_i, lane_i, bit, direction):
    enc, _ = enc_bytes(data)
    blocks, _, _ = block_walk(enc)
    true_len = total_decoded(blocks)
    assert true_len == len(data)
    # baseline
    bv, bret, bsame, _ = classify(data, enc, true_len)
    assert bv == "ACCEPT-SAME", (name, bv)
    ab, pb = get_lane_abs(enc, block_i, lane_i)
    fbyte = enc[ab]
    old = (fbyte >> bit) & 1
    if direction == "0->1":
        assert old == 0, (name, hex(fbyte), bit)
        new = fbyte | (1 << bit)
    else:
        assert old == 1, (name, hex(fbyte), bit)
        new = fbyte & ~(1 << bit)
    mut = bytearray(enc); mut[ab] = new
    v, ret, same, fd = classify(data, bytes(mut), true_len)
    # control: flip bit0 (data for k1 lanes)
    mut0 = bytearray(enc); mut0[ab] = fbyte ^ 0x01
    v0, ret0, same0, fd0 = classify(data, bytes(mut0), true_len)
    return {
        "name": name, "blk": block_i, "lane": lane_i, "abs": ab,
        "fbyte": "0x%02x" % fbyte, "new": "0x%02x" % new,
        "bit": bit, "dir": direction,
        "verdict": v, "ret": ret, "same": same, "fd": fd,
        "ctl0_verdict": v0, "ctl0_same": same0, "ctl0_fd": fd0,
        "enclen": len(enc),
    }

def main():
    rnd = random.Random(1234)
    text8k = (b"the quick brown fox jumps over the lazy dog. " * 200)[:8000]
    per16 = bytes(range(16)) * 256
    randA2 = bytes(rnd.randrange(2) for _ in range(4096))
    spr = bytearray(b"A" * 4000)
    for i in range(0, 4000, 97):
        spr[i] = rnd.randrange(256)
    sprinkle = bytes(spr)
    # rebuild alpha4 seed555: rnd555 second draw after randA64_20k
    r555 = random.Random(555)
    _ = bytes(r555.randrange(64) for _ in range(20000))
    alpha4_50k = bytes(r555.randrange(4) for _ in range(50000))
    r555a = random.Random(555)
    randA64_20k = bytes(r555a.randrange(64) for _ in range(20000))
    cases = [
        ("B1 per16 lane0 1->0", per16, 0, 0, 1, "1->0", 0xE05),
        ("B2 text8k lane0 1->0", text8k, 0, 0, 1, "1->0", 0xE05),
        ("B3 randA2 lane3 1->0", randA2, 0, 3, 1, "1->0", 0xE05),
        ("B4 text8k lane4 0->1", text8k, 0, 4, 1, "0->1", 0xE05),
        ("B5 e00randA64 blk1lane0 0->1", randA64_20k, 1, 0, 1, "0->1", 0xE00),
        ("B6 e00alpha4 blk0lane2 0->1", alpha4_50k, 0, 2, 1, "0->1", 0xE00),
    ]
    out = open(os.path.join(HERE, "patch.log"), "w")
    for (label, data, bi, li, bit, direction, sel) in cases:
        if sel != 0xE05:
            enc, _ = enc_bytes(data, sel)
            blocks, _, _ = block_walk(enc)
            true_len = total_decoded(blocks)
            assert true_len == len(data)
            ab, pb = get_lane_abs(enc, bi, li)
            fbyte = enc[ab]
            assert ((fbyte >> 1) & 1) == 0, (label, hex(fbyte))
            mut = bytearray(enc); mut[ab] = fbyte | 0x02
            v, ret, same, fd = classify(data, bytes(mut), true_len)
            mut0 = bytearray(enc); mut0[ab] = fbyte ^ 0x01
            v0, ret0, same0, fd0 = classify(data, bytes(mut0), true_len)
            out.write("%s fb=0x%02x->0x%02x bit1 %s: %s ret=%s same=%s fd=%s | ctl-bit0: %s same=%s fd=%s (enclen=%d sel=E00)\n" % (
                label, fbyte, fbyte | 0x02, direction, v, ret, same, fd, v0, same0, fd0, len(enc)))
            print(out.getvalue().splitlines()[-1] if hasattr(out, "getvalue") else label, v, same)
            continue
        r = patch_and_classify(label, data, bi, li, bit, direction)
        out.write("%(name)s fb=%(fbyte)s->%(new)s bit%(bit)d %(dir)s: %(verdict)s ret=%(ret)s same=%(same)s fd=%(fd)s | ctl-bit0: %(ctl0_verdict)s same=%(ctl0_same)s fd=%(ctl0_fd)s (enclen=%(enclen)d abs=%(abs)d)\n" % r)
        print(r["name"], r["verdict"], "same=" + str(r["same"]), "| ctl0:", r["ctl0_verdict"])
    out.close()

if __name__ == "__main__":
    main()
