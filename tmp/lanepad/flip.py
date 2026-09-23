#!/usr/bin/env python3
"""flip-test lane final bytes: find pad extent k (LSB data contig), pad values, bit1."""
import os, sys, struct
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import block_walk, parse_comp_block, total_decoded, dec_bytes, enc_bytes, hexbytes

def classify(orig_in, enc_mut, true_len):
    """decode mutated stream at exact cap. returns (verdict, ret, same_bool, first_diff)."""
    ret, dec, log = dec_bytes(enc_mut, true_len)
    if ret == 0:
        return ("REJECT", ret, False, None)
    if ret != true_len:
        # ACCEPT-OTHER (length differs)
        same = (dec == orig_in[:ret]) if ret <= len(orig_in) else False
        return ("ACCEPT-OTHER(ret=%d)" % ret, ret, same, None)
    same = (dec == orig_in)
    if same:
        return ("ACCEPT-SAME", ret, True, None)
    # find first diff
    fd = next((i for i in range(len(dec)) if dec[i] != orig_in[i]), None)
    return ("ACCEPT-DIFFER(fd=%s)" % fd, ret, False, fd)

def fliptest_stream(orig_in, enc, max_blocks=None):
    """for each comp block with nonempty region, fliptest each lane final byte bit 0..7.
    returns list of lane records."""
    blocks, tpos, ok = block_walk(enc)
    if not ok:
        return [], {"walk": False, "tpos": tpos}
    true_len = total_decoded(blocks)
    assert true_len == len(orig_in), (true_len, len(orig_in))
    # baseline decode check at exact cap
    ret0, dec0, _ = dec_bytes(enc, true_len)
    base_ok = (ret0 == true_len and dec0 == orig_in)
    recs = []
    for bi, b in enumerate(blocks):
        if b["tag"] != 1:
            continue
        if max_blocks is not None and bi >= max_blocks:
            break
        pb = parse_comp_block(enc, b)
        if not pb.get("ok"):
            recs.append({"block": bi, "err": pb.get("err")})
            continue
        if pb["region_size"] == 0:
            continue
        for lane in pb["lanes"]:
            i = lane["i"]; L = lane["len"]
            if L <= 0:
                recs.append({"block": bi, "lane": i, "len": 0, "k": None, "note": "empty"})
                continue
            abs_last = lane["abs_start"] + L - 1
            fbyte = enc[abs_last]
            bits = []
            for bit in range(8):
                mut = bytearray(enc)
                mut[abs_last] ^= (1 << bit)
                v, ret, same, fd = classify(orig_in, bytes(mut), true_len)
                ignored = (v == "ACCEPT-SAME")
                bits.append({"bit": bit, "verdict": v, "ignored": ignored})
            # find k: first ignored bit from LSB where all higher also ignored (contig)
            # also report lsb_contig bool
            ignored = [x["ignored"] for x in bits]
            # k = number of trailing non-ignored from bit0? i.e. low bits data
            k = 0
            for bit in range(8):
                if not ignored[bit]:
                    k = bit + 1
                else:
                    break
            # check contig: all bits >=k ignored?
            contig = all(ignored[bit] for bit in range(k, 8))
            # pad value = fbyte>>k if k<8 else None(full)
            if k >= 8:
                pad = None; pad_desc = "FULL"
            else:
                pad = fbyte >> k
                pad_desc = "0x%02x>>%d=0x%x" % (fbyte, k, pad)
            bit1 = (fbyte >> 1) & 1
            # pad-bit1 = second pad bit (bit k+1) if exists
            if k is not None and k + 1 < 8:
                padbit1 = (fbyte >> (k+1)) & 1
            else:
                padbit1 = None
            recs.append({
                "block": bi, "lane": i, "len": L, "abs_last": abs_last,
                "fbyte": fbyte, "fbyte_hex": "%02x" % fbyte,
                "k": k, "contig": contig, "ignored": ignored,
                "bits": bits, "pad": pad, "pad_desc": pad_desc,
                "bit1": bit1, "padbit1": padbit1,
                "bo": pb["bo"], "fo": pb["fo"], "ib": pb["ib"],
                "flags": pb["flags"], "tokc": pb["tokc"], "disc": pb["disc"],
            })
    return recs, {"walk": True, "base_ok": base_ok, "true_len": true_len}

if __name__ == "__main__":
    # smoke: encode A*1000, fliptest
    data = b"A" * 1000
    enc, log = enc_bytes(data)
    print("enc len", len(enc))
    print(log)
    recs, meta = fliptest_stream(data, enc)
    print(meta)
    for r in recs:
        print(r.get("block"), r.get("lane"), r.get("len"), r.get("fbyte_hex"), "k=", r.get("k"), "contig=", r.get("contig"), "ign=", r.get("ignored"), "pad=", r.get("pad_desc"), "bit1=", r.get("bit1"))
