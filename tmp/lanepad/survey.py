#!/usr/bin/env python3
"""survey: 20 diverse encodes at E05, flip-test all lanes, log pads + bit1."""
import os, sys, json, hashlib, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import enc_bytes, block_walk, parse_comp_block, total_decoded, hexbytes
from flip import fliptest_stream, classify

HERE = os.path.dirname(os.path.abspath(__file__))

def gen_inputs():
    rnd = random.Random(1234)
    outs = []
    outs.append(("runA100", b"A"*100))
    outs.append(("runA1000", b"A"*1000))
    outs.append(("perAB64", b"AB"*32))
    outs.append(("perAB1k", b"AB"*500))
    outs.append(("per16_4k", bytes(range(16))*256))
    outs.append(("per64_8k", bytes(range(64))*128))
    outs.append(("text_phrase8k", (b"the quick brown fox jumps over the lazy dog. "*200)[:8000]))
    outs.append(("text_lorem30k", (b"Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor. "*500)[:30000]))
    outs.append(("randA2_4k", bytes(rnd.randrange(2) for _ in range(4096))))
    outs.append(("randA4_4k", bytes(rnd.randrange(4) for _ in range(4096))))
    outs.append(("randA16_8k", bytes(rnd.randrange(16) for _ in range(8192))))
    outs.append(("randA64_20k", bytes(rnd.randrange(64) for _ in range(20000))))
    outs.append(("randA256_20k", bytes(rnd.randrange(256) for _ in range(20000))))
    outs.append(("alpha4_100k", bytes(rnd.randrange(4) for _ in range(100000))))
    outs.append(("alpha16_100k", bytes(rnd.randrange(16) for _ in range(100000))))
    outs.append(("zeros4k", b"\x00"*4096))
    outs.append(("incr256_4k", bytes(i % 256 for i in range(4096))))
    # sprinkle: mostly A with random sprinkles
    s = bytearray(b"A"*4000)
    for i in range(0, 4000, 97):
        s[i] = rnd.randrange(256)
    outs.append(("sprinkle4k", bytes(s)))
    # dict+random: repeated 1k block + random tail
    outs.append(("dict1k_rand3k", b"HELLO-WORLD-"*84 + bytes(rnd.randrange(256) for _ in range(3000))))
    # match at distance: copy 500B at D2000
    base = bytes(rnd.randrange(256) for _ in range(2000))
    outs.append(("dupD2k", base + base[:500] + bytes(rnd.randrange(256) for _ in range(1000))))
    return outs

def main():
    inputs = gen_inputs()
    assert len(inputs) == 20, len(inputs)
    summary = []
    all_recs = {}
    logf = open(os.path.join(HERE, "survey.log"), "w")
    for name, data in inputs:
        enc, elog = enc_bytes(data)
        h = hashlib.sha256(enc).hexdigest()[:16]
        blocks, tpos, ok = block_walk(enc)
        tds = total_decoded(blocks) if ok else -1
        ncomp = sum(1 for b in blocks if b["tag"] == 1) if ok else -1
        logf.write("=== %s in=%d enc=%d sha=%s walk=%s blocks=%d comp=%d tds=%d\n" % (
            name, len(data), len(enc), h, ok, len(blocks) if ok else -1, ncomp, tds))
        if not ok or tds != len(data):
            logf.write("  WALK-FAIL\n")
            summary.append((name, len(data), len(enc), "WALKFAIL"))
            continue
        recs, meta = fliptest_stream(data, enc)
        all_recs[name] = recs
        # per-block footer line
        for bi, b in enumerate(blocks):
            if b["tag"] == 1:
                pb = parse_comp_block(enc, b)
                logf.write("  blk%d ds=%d bo=%d fo=%d flags=0x%04x modes=%s tok=%d len=%d lit=%d dis=%d ib=%s rs=%s pay=%s lanes=%s\n" % (
                    bi, b["ds"], b["bo"], b["fo"], pb.get("flags", -1), pb.get("modes"), pb.get("tokc"), pb.get("lenc"), pb.get("litc"), pb.get("disc"), pb.get("ib"), pb.get("region_size"), pb.get("pay"), pb.get("lane_lens")))
        for r in recs:
            if r.get("len", 0) and r.get("len", 0) > 0 and "fbyte_hex" in r:
                logf.write("  blk%d lane%d len=%d fb=%s k=%s contig=%s ign=%s pad=%s bit1=%s padbit1=%s\n" % (
                    r["block"], r["lane"], r["len"], r["fbyte_hex"], r["k"], r["contig"],
                    "".join("1" if x else "0" for x in r["ignored"]), r["pad_desc"], r["bit1"], r["padbit1"]))
                # detail bit verdicts if noncontig or pad nonzero with dc0?
                if not r["contig"]:
                    for bd in r["bits"]:
                        logf.write("    bit%d %s\n" % (bd["bit"], bd["verdict"]))
            elif "err" in r:
                logf.write("  blk%d ERR %s\n" % (r.get("block"), r["err"]))
            else:
                logf.write("  blk%d lane%d empty\n" % (r.get("block"), r.get("lane")))
        summary.append((name, len(data), len(enc), "ok"))
    logf.close()
    # aggregate bit1 stats
    tot_lanes = 0; tot_pad = 0; abs_bit1 = 0; pad_has_bit1abs = 0; pad_nonzero = 0
    per_lane_idx = {}
    for name, recs in all_recs.items():
        for r in recs:
            if not r.get("len") or r["len"] <= 0 or "fbyte_hex" not in r:
                continue
            tot_lanes += 1
            k = r["k"]
            if k is None or k >= 8:
                continue
            tot_pad += 1
            fb = r["fbyte"]
            if (fb >> 1) & 1:
                abs_bit1 += 1
            # bit1 within pad?
            if k <= 1 and ((fb >> 1) & 1):
                pad_has_bit1abs += 1
            if (fb >> k) != 0:
                pad_nonzero += 1
            li = r["lane"]
            d = per_lane_idx.setdefault(li, {"n": 0, "bit1pad": 0, "nz": 0})
            d["n"] += 1
            if k <= 1 and ((fb >> 1) & 1):
                d["bit1pad"] += 1
            if (fb >> k) != 0:
                d["nz"] += 1
    with open(os.path.join(HERE, "survey_stats.txt"), "w") as f:
        f.write("inputs=20 lanes_total=%d lanes_with_pad=%d\n" % (tot_lanes, tot_pad))
        f.write("abs_bit1_set(final byte bit1=1, any k)=%d\n" % abs_bit1)
        f.write("pad_bit1abs(k<=1 and bit1=1)=%d\n" % pad_has_bit1abs)
        f.write("pad_nonzero=%d\n" % pad_nonzero)
        f.write("per_lane_idx: %s\n" % json.dumps(per_lane_idx))
    print("lanes=%d pad=%d absbit1=%d padbit1abs=%d padnz=%d" % (tot_lanes, tot_pad, abs_bit1, pad_has_bit1abs, pad_nonzero))
    print(per_lane_idx)
    for s in summary:
        print(s)

if __name__ == "__main__":
    main()
