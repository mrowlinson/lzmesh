#!/usr/bin/env python3
"""Multi-distance craft: base B random + K planted blocks, distinct D.
Block j at P_j, source S_j=P_j-D_j (base or earlier blocks), bytes copied at craft.
Checks extension hazards at craft time. Verifies Story1 lane model.
Story1: lane j holds suffixes i%8==j; tracked bits=sum(sb); bytes=ceil/8;
  value bits = (sb_i+1)-bit fields of full (v>>3) at cumulative-sb offsets (overlap by 1,
  later overwrites); truncated to flushed bytes.
"""
import random
import subprocess
import sys

D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/suffixlane"
sys.path.insert(0, D)
from parse import walk_stream, parse_footer, parse_lanes, byte_region_split


def craft(dist_list, len_list, seed=31337, B=None):
    K = len(dist_list)
    maxD = max(dist_list)
    if B is None:
        B = maxD + 64
    rng = random.Random(seed)
    inp = bytearray(rng.randbytes(B))
    P = []
    pos = B
    for j in range(K):
        Dj, Lj = dist_list[j], len_list[j]
        Sj = pos - Dj
        assert Sj >= 1, f"block {j}: source {Sj} < 1 (D={Dj} pos={pos})"
        assert Dj > Lj, f"block {j}: overlap D={Dj} L={Lj}"
        blk = bytes(inp[Sj:Sj + Lj])
        assert len(blk) == Lj
        P.append(pos)
        inp.extend(blk)
        pos += Lj
    # hazard checks
    hazards = []
    for j in range(K):
        Pj, Dj, Lj = P[j], dist_list[j], len_list[j]
        Sj = Pj - Dj
        if inp[Pj - 1] == inp[Sj - 1]:
            hazards.append(f"block{j}: backward-extend hazard")
        if Pj + Lj < len(inp) and inp[Pj + Lj] == inp[Sj + Lj]:
            hazards.append(f"block{j}: forward-extend hazard (match longer than {Lj})")
    return bytes(inp), P, hazards


def encode(data, tag):
    inp = f"{D}/md_in_{tag}.bin"
    outp = f"{D}/md_out_{tag}.lzmesh"
    open(inp, "wb").write(data)
    r = subprocess.run([f"{D}/suffix_probe", inp, outp], capture_output=True, text=True)
    return open(outp, "rb").read(), r.stdout.strip()


def story1_lane_predict(suffix_full_list):
    """suffix_full_list: list of (sb, fullval) in lane order. Returns (nbytes, bytes)."""
    acc = 0
    pos = 0
    for sb, full in suffix_full_list:
        # overwrite (mask+assign) (sb+1)-bit field, advance sb (M3-proven)
        acc = (acc & ~(((1 << (sb + 1)) - 1) << pos)) | (full << pos)
        pos += sb
    nbytes = (pos + 7) // 8 if pos > 0 else 0
    if nbytes == 0:
        return 0, b""
    mask = (1 << (8 * nbytes)) - 1
    return nbytes, (acc & mask).to_bytes(nbytes, "little")


def spec_lane_predict(suffix_low_list):
    """spec: low sb bits only, zero pad."""
    acc = 0
    pos = 0
    for sb, low in suffix_low_list:
        acc |= (low << pos)
        pos += sb
    nbytes = (pos + 7) // 8 if pos > 0 else 0
    if nbytes == 0:
        return 0, b""
    return nbytes, (acc & ((1 << (8 * nbytes)) - 1)).to_bytes(nbytes, "little")


def analyze(enc, dist_list, tag):
    """Find target block (dc>0), verify symbols->(sb,low3), lane assignment+values."""
    blocks, end = walk_stream(enc)
    tgts = [(i, b) for i, b in enumerate(blocks) if b["kind"] == "comp"
            and parse_footer(enc, b)["distance_count"] > 0]
    print(f"== {tag}: blocks={len(blocks)} end={end}/{len(enc)-1} targets={len(tgts)}")
    if len(tgts) != 1:
        for i, b in tgts:
            f = parse_footer(enc, b)
            print(f"   tgt blk{i} dc={f['distance_count']} modes={f['mode_lit']}/{f['mode_tok']}/{f['mode_len']}/{f['mode_dist']}")
        return None
    i, blk = tgts[0]
    f = parse_footer(enc, blk)
    br = byte_region_split(enc, blk, f)
    Ln = parse_lanes(enc, blk)
    print(f"   blk{i} dec={blk['decoded']} tok={f['token_count']} dc={f['distance_count']} "
          f"modes=L{f['mode_lit']}T{f['mode_tok']}N{f['mode_len']}D{f['mode_dist']} "
          f"lit={f['literal_count']} lc={f['length_count']}")
    dv = br["dist"]
    if dv is None:
        print("   dist symbols HUFFMAN — need full decode (M5)")
        print(f"   lanes: ib={Ln.get('index_bits')} pay={Ln.get('payload_size')} lens={Ln.get('lane_lens')}")
        return {"huffman": True, "blk": blk, "footer": f, "lanes": Ln}
    if f["mode_dist"] == 1:  # REPEAT: one byte x count
        syms = [dv[0]] * f["distance_count"]
    else:
        syms = list(dv)
    print(f"   dist syms ({len(syms)}): {' '.join(f'{s:02x}' for s in syms)}")
    # decode each: sb, low3; suffix from lanes under i%8 assignment (need lane walk first)
    if Ln.get("empty"):
        print("   lanes EMPTY")
        lanebytes = [b""] * 8
        lens = [0] * 8
    else:
        lens = Ln["lane_lens"]
        print(f"   lanes ib={Ln['index_bits']} pay={Ln['payload_size']} lens={lens}")
        base = blk["pos"] + blk["bso"]
        lanebytes = [enc[base + Ln["lane_starts"][j]: base + Ln["lane_starts"][j] + lens[j]]
                     for j in range(8)]
        for j in range(8):
            print(f"     lane{j} ({lens[j]}B): {lanebytes[j].hex() or '(empty)'}")
    nosym = all(m != 2 for m in (f["mode_lit"], f["mode_tok"], f["mode_len"], f["mode_dist"]))
    print(f"   nosym={nosym}")
    # per-suffix: predicted sb from PLANTED D vs symbol sb
    ok = True
    for idx, s in enumerate(syms):
        sb, low3 = s >> 3, s & 7
        if idx < len(dist_list):
            dd = dist_list[idx]
            v = dd + 7
            esb = v.bit_length() - 1 - 3
            elow = v & 7
            match = (sb == esb and low3 == elow)
            ok &= match
            flag = "OK " if match else "DIFF"
            print(f"     suf{idx}: sym=0x{s:02x} sb={sb} low3={low3} | planted D={dd} esb={esb} elow={elow} {flag}")
        else:
            print(f"     suf{idx}: sym=0x{s:02x} sb={sb} low3={low3} | (extra, dc>planted)")
    # Story1 lane predictions (only valid if nosym: lanes hold only suffixes)
    if nosym and not Ln.get("empty"):
        # group suffixes by lane using MEASURED sb + planted full values
        for j in range(8):
            grp = [(syms[x] >> 3, ((dist_list[x] + 7) >> 3)) for x in range(len(syms)) if x % 8 == j and x < len(dist_list)]
            if not grp:
                pred_ok = (lens[j] == 0)
                print(f"     lane{j} pred EMPTY obs={lens[j]}B {'OK' if pred_ok else 'DIFF'}")
                ok &= pred_ok
                continue
            pn, pb = story1_lane_predict(grp)
            sn, sbv = spec_lane_predict([(sb, full & ((1 << sb) - 1) if sb else 0) for sb, full in grp])
            match1 = (pn == lens[j] and pb == lanebytes[j])
            matchS = (sn == lens[j] and sbv == lanebytes[j])
            print(f"     lane{j} story1: {pb.hex() or 'empty'} ({pn}B) {'OK' if match1 else 'DIFF'} | "
                  f"spec: {sbv.hex() or 'empty'} ({sn}B) {'OK' if matchS else 'DIFF'}")
            ok &= match1
    print(f"   ==> {'PASS' if ok else 'INVESTIGATE'}")
    return {"ok": ok}


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "m1"):
        # M1: 2 distances
        dl = [70, 100]
        data, P, hz = craft(dl, [64, 64])
        print("M1 hazards:", hz or "none")
        enc, line = encode(data, "m1")
        print(" ", line)
        analyze(enc, dl, "M1 dc=2")
    if which in ("all", "m2"):
        # M2: 8 distances, sb=3 each (D 64..71)
        dl = [100, 101, 102, 103, 104, 105, 106, 107]
        data, P, hz = craft(dl, [64] * 8)
        print("M2 hazards:", hz or "none")
        enc, line = encode(data, "m2")
        print(" ", line)
        analyze(enc, dl, "M2 dc=8")
    if which in ("all", "m3"):
        # M3: 9 distances; suf0 D=64 (sb3), suf8 D=73 (sb3, bit0=0) -> lane0 decisive
        dl = [100, 101, 102, 103, 104, 105, 106, 107, 108]
        data, P, hz = craft(dl, [64] * 9)
        print("M3 hazards:", hz or "none")
        enc, line = encode(data, "m3")
        print(" ", line)
        analyze(enc, dl, "M3 dc=9 overlap")
