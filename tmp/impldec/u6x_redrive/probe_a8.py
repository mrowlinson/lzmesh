#!/usr/bin/env python3
"""u6x-a8 probe: (A) 51B census (13 valids + 6 REV-8): heads/tags/N/C01/C11/T/led/L0;
(B) B1 census (21 valids): ds/bo/fo/br/modes/cnt/tok/blk[11]/tc/P1-range.
Own-rig inputs only (u6x_redrive/valid/*.bin + R9 REV-8 bins). Stdlib only."""
import os
R10 = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec/round10"
R9 = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec/round9"
OUT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/impldec/u6x_redrive"
def rd32(b, o): return b[o] | (b[o+1] << 8) | (b[o+2] << 16) | (b[o+3] << 24)
def rd16(b, o): return b[o] | (b[o+1] << 8)
def walk_blocks(s):
    blocks, pos, n = [], 0, len(s)
    while True:
        if pos >= n: return None
        tag = s[pos]
        if tag == 0xFF: return blocks, pos
        if tag == 0x00:
            if n - pos < 5: return None
            ds = rd32(s, pos+1); blocks.append(("RAW", pos, ds, None, None)); pos += 5 + ds
        elif tag == 0x01:
            if n - pos < 9: return None
            ds, bo, fo = rd32(s, pos+1), rd16(s, pos+5), rd16(s, pos+7)
            blocks.append(("COMP", pos, ds, bo, fo)); pos += fo + 10
        else: return None
def lane_parse(bs):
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
            v |= ((index[bit_idx // 8] >> (bit_idx % 8)) & 1) << b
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

V51 = [("00","s01-n63-alphabet","0xe00"),("01","s03-n100-period","0xe00"),
      ("01","s03-n64-sparse","0xe00"),("02","s05-n64-period","0xe00"),
      ("03","s06-n64-alphabet","0xe00"),("03","s07-n100-sparse","0xe00"),
      ("04","s08-n65-sparse","0xe00"),("04","s09-n64-sparse","0xe00"),
      ("05","s11-n64-period","0xe00"),("05","s11-n65-alphabet","0xe00"),
      ("06","s12-n64-alphabet","0xe00"),("07","s14-n65-sparse","0xe00"),
      ("07","s15-n64-sparse","0xe00")]
R51 = [("00","s01-n100-sparse","0xe00","13"),("01","s02-n65-sparse","0xe00","31"),
       ("02","s04-n63-sparse","0xe00","31"),("03","s07-n100-sparse","0xe00","39"),
       ("04","s09-n64-sparse","0xe00","31"),("07","s15-n64-sparse","0xe00","38")]
VB1 = [("00","s01-n31-sparse","0xe05"),("00","s01-n31-sparse","0xe09"),
       ("01","s02-n256-sparse","0xe05"),("01","s02-n256-sparse","0xe09"),
       ("02","s04-n513-sparse","0xe05"),("02","s04-n513-sparse","0xe09"),
       ("04","s09-n255-sparse","0xe05"),("04","s09-n255-sparse","0xe09"),
       ("05","s11-n33-sparse","0xe01"),("05","s11-n33-sparse","0xe05"),
       ("05","s11-n33-sparse","0xe09"),("05","s11-n512-sparse","0xe05"),
       ("05","s11-n512-sparse","0xe09"),("06","s12-n32-sparse","0xe05"),
       ("06","s12-n32-sparse","0xe09"),("06","s13-n257-sparse","0xe05"),
       ("06","s13-n257-sparse","0xe09"),("06","s13-n31-sparse","0xe05"),
       ("06","s13-n31-sparse","0xe09"),("07","s14-n65-sparse","0xe05"),
       ("07","s14-n65-sparse","0xe09")]

def dump_q1(path, label):
    with open(path, "rb") as f: d = f.read()
    w = walk_blocks(d)
    if w is None: print(f"  {label} WALK-FAIL len={len(d)}"); return
    blocks, end = w
    comp = [b for b in blocks if b[0] == "COMP"]
    if len(comp) != 1: print(f"  {label} blocks={len(comp)}"); return
    _, pos, ds, bo, fo = comp[0]
    blk = d[pos:pos+fo+10]
    modes = rd16(blk, fo); cnt = [rd16(blk, fo+2+2*i) for i in range(4)]
    lp = lane_parse(blk[bo:fo])
    if lp is None: print(f"  {label} LANEPARSE-FAIL"); return
    lanes, ib = lp
    bs = blk[bo:fo]
    shape = q1_shape(lanes)
    heads = [bs[st] if ln > 0 else None for st, ln in lanes]
    tags = [(h & 3) if h is not None else None for h in heads[1:]]
    nact = sum(1 for t in tags if t in (1, 2))
    c01 = sum(1 for t in tags if t == 1); c11 = sum(1 for t in tags if t == 3)
    c10 = sum(1 for t in tags if t == 2); c00 = sum(1 for t in tags if t == 0)
    tag11 = any(t == 3 for t in tags)
    tflag = any(((h & 4) != 0) for h in heads[1:] if h is not None and (h & 3) == 0)
    l0 = bytes(bs[lanes[0][0]:lanes[0][0]+lanes[0][1]])
    print(f"  {label} shape={shape} N={nact} C00={c00} C01={c01} C10={c10} C11={c11} "
          f"tag11={tag11} T={tflag} led={l0[0]:#04x} L0={l0.hex()} "
          f"L0[4..6]=({l0[4]:#04x},{l0[5]:#04x},{l0[6]:#04x}) L0[8]={l0[8]:#04x} "
          f"heads={[('%02x'%h) if h is not None else None for h in heads[1:]]}")

print("=== A1: 51B VALID 13 ===")
for (sh, inp, sel) in V51:
    dump_q1(f"{OUT}/valid/{sh}-{inp}-{sel}-valid.bin", f"V {sh} {inp}")
print("=== A2: 51B REV-8 6 ===")
for (sh, inp, sel, m) in R51:
    dump_q1(f"{R9}/shard{sh}/vectors/{inp}-{sel}-m{m}.bin", f"R {sh} {inp} m{m}")

def dump_b1(path, label):
    with open(path, "rb") as f: d = f.read()
    w = walk_blocks(d)
    if w is None: print(f"  {label} WALK-FAIL len={len(d)}"); return
    blocks, end = w
    comp = [b for b in blocks if b[0] == "COMP"]
    if len(comp) != 1: print(f"  {label} blocks={len(comp)}"); return
    _, pos, ds, bo, fo = comp[0]
    blk = d[pos:pos+fo+10]
    modes = rd16(blk, fo); cnt = [rd16(blk, fo+2+2*i) for i in range(4)]
    br = blk[9:bo]
    tok = blk[10] if len(blk) > 10 else None
    b11 = blk[11] if len(blk) > 11 else None
    lo = ds - 4; hi = ((ds + 31) & ~31) - 4
    print(f"  {label} ds={ds} bo={bo} fo={fo} br={len(br)} modes={modes:#06x} "
          f"tokc={cnt[0]} lenc={cnt[1]} litc={cnt[2]} distc={cnt[3]} "
          f"tok={tok:#04x} b11={b11} P1range=[{lo},{hi}] "
          f"br={br.hex()}")
print("=== B: B1-side VALID 21 ===")
for (sh, inp, sel) in VB1:
    dump_b1(f"{OUT}/valid/{sh}-{inp}-{sel}-valid.bin", f"V {sh} {inp} {sel}")
