#!/usr/bin/env python3
"""Scan ALL round10 shard vectors (carried+added, own-rig): multi-block,
large (>=60000B), 51B-sig-intact, e00-59/75-shape census. Also attempt
REV-8 59B/75B base-valid recon from append/dup sibs."""
import glob, os
from collections import Counter
R10 = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec/round10"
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
            ds = rd32(s, pos+1); blocks.append(("RAW", pos, ds)); pos += 5 + ds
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
    return lanes
def q1_shape(lanes):
    l0 = lanes[0][1]; rest = [l for _, l in lanes[1:]]
    if l0 == 10 and all(r == 2 for r in rest): return "51B"
    if l0 == 11 and all(r == 3 for r in rest): return "59B"
    if l0 == 13 and all(r == 5 for r in rest): return "75B"
    return None
files = sorted(glob.glob(R10 + "/shard*/vectors/*.bin"))
print(f"total vectors={len(files)}")
multi, large, sig51, shapes = [], [], [], Counter()
for path in files:
    with open(path, "rb") as f: d = f.read()
    if len(d) >= 60000: large.append((os.path.basename(path), len(d)))
    w = walk_blocks(d)
    if w is None: continue
    blocks, end = w
    comp = [b for b in blocks if b[0] == "COMP"]
    if len(comp) > 1:
        multi.append((os.path.basename(path), len(d), [(c[2], c[3], c[4]) for c in comp]))
    if len(comp) == 1:
        _, pos, ds, bo, fo = comp[0]
        if fo + 10 > len(d) - pos: continue
        blk = d[pos:pos+fo+10]
        modes = rd16(blk, fo); cnt = [rd16(blk, fo+2+2*i) for i in range(4)]
        if any(((modes >> (3*i)) & 7) == 2 for i in range(4)) and cnt[3] == 0:
            lp = lane_parse(blk[bo:fo])
            if lp is None: continue
            sh = q1_shape(lp)
            if sh:
                shapes[sh] += 1
                if sh == "51B":
                    l0 = bytes(blk[bo:fo][lp[0][0]:lp[0][0]+10])
                    b4, b5, b6 = l0[4], l0[5], l0[6]
                    if b4 != 0 and b4 % 2 == 0 and b5 == 0 and b6 != 0 and (b6 & (b6-1)) == 0:
                        heads = [blk[bo:fo][st] if ln > 0 else None for st, ln in lp]
                        tags = [(h & 3) if h is not None else None for h in heads[1:]]
                        nact = sum(1 for t in tags if t in (1, 2))
                        sig51.append((os.path.basename(path), len(d), nact, any(t == 3 for t in tags), l0.hex()))
print(f"multi-block={len(multi)}"); [print("  MULTI:", r) for r in multi[:30]]
print(f"large>={60000}B: {len(large)}"); [print("  LARGE:", r) for r in large[:30]]
print(f"Q1-shape census: {dict(shapes)}")
print(f"51B-sig-intact (L0cap pool): {len(sig51)}")
for r in sig51[:30]: print("  SIG51:", r)
# REV-8 base recon: s07-n128-period e00 + s11-n256-alphabet e00 append/dup sibs
print("=== REV-8 base recon ===")
for (inp, sel, ln_guess) in [("s07-n128-period", "0xe00", 59), ("s11-n256-alphabet", "0xe00", 75)]:
    cands = []
    for path in glob.glob(f"{R10}/shard*/vectors/{inp}-{sel}-m*.bin"):
        with open(path, "rb") as f: d = f.read()
        # dup_concat => len 2x; append => longer than base; try prefix ln_guess
        if len(d) >= ln_guess and (len(d) == 2*ln_guess or len(d) > ln_guess):
            cands.append((path, d[:ln_guess]))
    from collections import defaultdict
    agree = defaultdict(list)
    for p, pref in cands: agree[pref].append(p)
    print(f"{inp}: cands={len(cands)} distinct-prefixes={len(agree)}")
    for pref, ps in sorted(agree.items(), key=lambda kv: -len(kv[1]))[:3]:
        print(f"  n={len(ps)} sha={__import__('hashlib').sha256(pref).hexdigest()[:16]} ex={os.path.basename(ps[0])}")
