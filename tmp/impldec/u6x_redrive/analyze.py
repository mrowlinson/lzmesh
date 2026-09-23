#!/usr/bin/env python3
"""u6x attempt-7: reconstruct 47 valids from header-preserving mutants + lane analysis.
Inputs (OWN rig outputs only): round10 added_r10.txt, shard vectors, repros,
round9 REV-8 8 bins. No oracle/port contact. Stdlib only."""
import json, os, sys
from collections import defaultdict

R10 = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec/round10"
R9 = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec/round9"
OUT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/impldec/u6x_redrive"
os.makedirs(OUT + "/valid", exist_ok=True)

def rd32(b, o): return b[o] | (b[o+1] << 8) | (b[o+2] << 16) | (b[o+3] << 24)
def rd16(b, o): return b[o] | (b[o+1] << 8)

def walk_blocks(s):
    """Return list of ('RAW'|'COMP', pos, ds, bo, fo) + end_pos or None."""
    blocks, pos, n = [], 0, len(s)
    while True:
        if pos >= n: return None
        tag = s[pos]
        if tag == 0xFF: return blocks, pos
        if tag == 0x00:
            if n - pos < 5: return None
            ds = rd32(s, pos+1)
            blocks.append(("RAW", pos, ds, None, None))
            pos += 5 + ds
        elif tag == 0x01:
            if n - pos < 9: return None
            ds, bo, fo = rd32(s, pos+1), rd16(s, pos+5), rd16(s, pos+7)
            blocks.append(("COMP", pos, ds, bo, fo))
            pos += fo + 10
        else:
            return None

def lane_parse(bs):
    """Mirror dec.c lz_u3_lanes_parse. Return (lanes[(start,len)], ib) or None."""
    if len(bs) == 0: return None
    ib = bs[-1] >> 3
    if not (1 <= ib <= 23): return None
    idx_size = max(4, (7*ib + 12) >> 3)
    if not (len(bs) > idx_size): return None
    payload = len(bs) - idx_size
    index = bs[payload:]
    fields = []
    for f in range(7):
        v = 0
        for b in range(ib):
            bit_idx = f*ib + b
            if bit_idx // 8 >= idx_size: return None
            bv = (index[bit_idx // 8] >> (bit_idx % 8)) & 1
            v |= bv << b
        fields.append(v)
    starts, acc = [], 0
    for f in fields:
        if acc > payload: return None
        starts.append(acc); acc += f
    if acc > payload: return None
    starts.append(acc)
    if any(s > payload for s in starts): return None
    lanes = [(starts[i], fields[i]) for i in range(7)]
    lanes.append((starts[7], payload - starts[7]))
    return lanes, ib

def q1_shape(lanes):
    l0 = lanes[0][1]; rest = [l for _, l in lanes[1:]]
    if l0 == 10 and all(r == 2 for r in rest): return "51B"
    if l0 == 11 and all(r == 3 for r in rest): return "59B"
    if l0 == 13 and all(r == 5 for r in rest): return "75B"
    return None

def lane_heads(bs, lanes):
    heads = []
    for (st, ln) in lanes:
        heads.append(bs[st] if ln > 0 else None)
    return heads

def parse_added():
    valids, muts = [], []
    with open(R10 + "/added_r10.txt") as f:
        for line in f:
            p = line.split()
            # shard input sel m=X DEC_x op raw=N len=N
            sh, inp, sel = p[0], p[1], p[2]
            m = p[3].split("=")[1]
            chk, op = p[4], p[5]
            raw = int(p[6].split("=")[1]); ln = int(p[7].split("=")[1])
            if chk == "DEC_VALID": valids.append((sh, inp, sel, raw, ln))
            else: muts.append((sh, inp, sel, m, op, raw, ln))
    return valids, muts

def main():
    valids, muts = parse_added()
    print(f"valids={len(valids)} muts={len(muts)}")
    mut_by_key = defaultdict(list)
    for (sh, inp, sel, m, op, raw, ln) in muts:
        mut_by_key[(sh, inp, sel)].append((m, op, ln))
    # --- reconstruct valids ---
    recon, nfail = {}, []
    for (sh, inp, sel, raw, ln) in valids:
        cands = []
        for (m, op, mlen) in mut_by_key[(sh, inp, sel)]:
            if op not in ("append_garbage", "dup_concat"): continue
            path = f"{R10}/shard{sh}/vectors/{inp}-{sel}-m{m}.bin"
            if op == "dup_concat" and mlen != 2*ln: continue
            if op == "append_garbage" and mlen < ln: continue
            try:
                with open(path, "rb") as f: d = f.read()
            except FileNotFoundError:
                continue
            if len(d) < ln: continue
            cands.append((f"{op}/m{m}", d[:ln]))
        agree = defaultdict(int); bypref = {}
        for (who, pref) in cands:
            agree[pref] += 1; bypref.setdefault(pref, []).append(who)
        if not agree:
            nfail.append((sh, inp, sel, "no-cands")); continue
        best = max(agree, key=lambda k: agree[k])
        if agree[best] < 2 and len(cands) > 1:
            # check: disagreement?
            if len(agree) > 1:
                nfail.append((sh, inp, sel, f"SPLIT:{dict((k[:8].hex(),v) for k,v in agree.items())}")); continue
        recon[(sh, inp, sel)] = (best, bypref[best], raw, ln)
        with open(f"{OUT}/valid/{sh}-{inp}-{sel}-valid.bin", "wb") as f:
            f.write(best)
    print(f"reconstructed={len(recon)} failed={len(nfail)}")
    for r in nfail: print("  FAIL:", r)
    # cross-check repro valids
    for rp, key in [
        ("repros/R10R1-newza-valid-s13-n31-sparse-0xe05-mvalid.bin", ("06","s13-n31-sparse","0xe05")),
        ("repros/R10R3-newza-valid-e00-s01-n63-alphabet-0xe00-mvalid.bin", ("00","s01-n63-alphabet","0xe00")),
    ]:
        with open(f"{R10}/{rp}", "rb") as f: d = f.read()
        r = recon.get(key)
        print(f"xcheck {key}: repro_len={len(d)} recon={'MATCH' if r and r[0]==d else 'MISMATCH/NONE'}")
    # --- lane analysis of e00 valids ---
    print("=== e00 valid lane analysis ===")
    rows59, rows75 = [], []
    for (sh, inp, sel, raw, ln) in sorted(valids):
        if sel != "0xe00": continue
        pref, who, _, _ = recon[(sh, inp, sel)]
        w = walk_blocks(pref)
        if w is None: print(f"  {sh} {inp} len={ln} WALK-FAIL"); continue
        blocks, end = w
        comp = [b for b in blocks if b[0] == "COMP"]
        if len(comp) != 1: print(f"  {sh} {inp} len={ln} blocks={blocks}"); continue
        _, pos, ds, bo, fo = comp[0]
        blk = pref[pos:pos+fo+10]
        modes = rd16(blk, fo); cnt = [rd16(blk, fo+2+2*i) for i in range(4)]
        dc = cnt[3]
        any_huf = any(((modes >> (3*i)) & 7) == 2 for i in range(4))
        bs = blk[bo:fo]
        lp = lane_parse(bs)
        if lp is None:
            print(f"  {sh} {inp} len={ln} ds={ds} bo={bo} fo={fo} modes={modes:#x} cnt={cnt} LANEPARSE-FAIL"); continue
        lanes, ib = lp
        shape = q1_shape(lanes)
        heads = lane_heads(bs, lanes)
        tags = [(h & 3) if h is not None else None for h in heads[1:]]
        nact = sum(1 for t in tags if t in (1, 2))
        tag11 = any(t == 3 for t in tags)
        l0 = bytes(bs[lanes[0][0]:lanes[0][0]+lanes[0][1]])
        cur = "SKIP" if (any_huf == 0 or dc != 0 or shape is None) else ("FAIL" if (tag11 or nact != (1 if shape=='51B' else 2)) else "pass-shape")
        print(f"  {sh} {inp} stream={ln} ds={ds} bo={bo} fo={fo} modes={modes:#06x} cnt={cnt} huf={any_huf} shape={shape} N={nact} tag11={tag11} L0={l0.hex()} curQ1={cur} src={len(who)}mut")
        if shape in ("59B","75B"):
            (rows59 if shape=="59B" else rows75).append((inp, nact, tag11, l0.hex(), cur))
    # --- REV-8 lane analysis (round9 bins, OUR mutants) ---
    print("=== REV-8 lane analysis (R9 bins) ===")
    rev8 = [
        ("00","s01-n100-sparse","0xe00","13"),("01","s02-n65-sparse","0xe00","31"),
        ("02","s04-n63-sparse","0xe00","31"),("03","s07-n100-sparse","0xe00","39"),
        ("03","s07-n128-period","0xe00","13"),("04","s09-n64-sparse","0xe00","31"),
        ("05","s11-n256-alphabet","0xe00","38"),("07","s15-n64-sparse","0xe00","38"),
    ]
    for (sh, inp, sel, m) in rev8:
        path = f"{R9}/shard{sh}/vectors/{inp}-{sel}-m{m}.bin"
        with open(path, "rb") as f: d = f.read()
        w = walk_blocks(d)
        if w is None: print(f"  {sh} {inp} m{m} len={len(d)} WALK-FAIL"); continue
        blocks, end = w
        comp = [b for b in blocks if b[0]=="COMP"]
        if len(comp) != 1: print(f"  {sh} {inp} m{m} len={len(d)} blocks={len(blocks)} multi?"); continue
        _, pos, ds, bo, fo = comp[0]
        blk = d[pos:pos+fo+10]
        modes = rd16(blk, fo); cnt = [rd16(blk, fo+2+2*i) for i in range(4)]
        bs = blk[bo:fo]; lp = lane_parse(bs)
        if lp is None: print(f"  {sh} {inp} m{m} len={len(d)} LANEPARSE-FAIL"); continue
        lanes, ib = lp
        shape = q1_shape(lanes); heads = lane_heads(bs, lanes)
        tags = [(h & 3) if h is not None else None for h in heads[1:]]
        nact = sum(1 for t in tags if t in (1,2)); tag11 = any(t==3 for t in tags)
        l0 = bytes(bs[lanes[0][0]:lanes[0][0]+lanes[0][1]])
        print(f"  {sh} {inp} m{m} stream={len(d)} shape={shape} N={nact} tag11={tag11} L0={l0.hex()} tags={tags}")
    # --- scan added MUTs: multi-block + 51B-sig-intact (L0cap) ---
    print("=== mut scan: multi-block / 51B-shape ===")
    multi, sig51 = [], []
    for (sh, inp, sel, m, op, raw, ln) in muts:
        path = f"{R10}/shard{sh}/vectors/{inp}-{sel}-m{m}.bin"
        try:
            with open(path, "rb") as f: d = f.read()
        except FileNotFoundError:
            continue
        w = walk_blocks(d)
        if w is None: continue
        blocks, end = w
        comp = [b for b in blocks if b[0]=="COMP"]
        if len(comp) > 1:
            multi.append((sh, inp, sel, m, op, len(d), len(comp)))
            continue
        if sel == "0xe00" and len(comp) == 1 and op in ("bit1","byte1","swap2","bit3"):
            _, pos, ds, bo, fo = comp[0]
            if fo + 10 > len(d) - pos: continue
            blk = d[pos:pos+fo+10]
            modes = rd16(blk, fo); cnt = [rd16(blk, fo+2+2*i) for i in range(4)]
            if any(((modes >> (3*i)) & 7) == 2 for i in range(4)) and cnt[3] == 0:
                bs = blk[bo:fo]; lp = lane_parse(bs)
                if lp is None: continue
                lanes, ib = lp
                if q1_shape(lanes) == "51B":
                    l0 = bytes(bs[lanes[0][0]:lanes[0][0]+10])
                    b4,b5,b6 = l0[4],l0[5],l0[6]
                    sig = (b4 != 0 and b4 % 2 == 0) and b5 == 0 and b6 != 0 and (b6 & (b6-1)) == 0
                    if sig: sig51.append((sh, inp, m, op, l0.hex()))
    print(f"multi-block muts: {len(multi)}")
    for r in multi[:20]: print("  MULTI:", r)
    print(f"51B-sig-intact small-muts (L0cap): {len(sig51)}")
    for r in sig51[:20]: print("  SIG51:", r)

main()
