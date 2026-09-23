#!/usr/bin/env python3
"""u6x-a8 L0cap census: over R10 added MUTs (own-rig), count 51B-shape rows
falling in the a8 keyed context + their N distribution (close-direction pool)."""
import glob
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
# added-MUT file set from added_r10.txt
muts = set()
with open(R10 + "/added_r10.txt") as f:
    for line in f:
        p = line.split()
        if p[4] == "DEC_MUT":
            muts.add(f"{R10}/shard{p[0]}/vectors/{p[1]}-{p[2]}-m{p[3].split('=')[1]}.bin")
print(f"added-MUT files listed: {len(muts)}")
shape51 = inkey = 0
nvals = {}
ex = []
for path in sorted(muts):
    try:
        with open(path, "rb") as f: d = f.read()
    except FileNotFoundError:
        continue
    w = walk_blocks(d)
    if w is None: continue
    blocks, end = w
    comp = [b for b in blocks if b[0] == "COMP"]
    if len(comp) != 1: continue
    _, pos, ds, bo, fo = comp[0]
    if fo + 10 > len(d) - pos: continue
    blk = d[pos:pos+fo+10]
    modes = rd16(blk, fo); cnt = [rd16(blk, fo+2+2*i) for i in range(4)]
    if not (any(((modes >> (3*i)) & 7) == 2 for i in range(4)) and cnt[3] == 0):
        continue
    lp = lane_parse(blk[bo:fo])
    if lp is None: continue
    if not (lp[0][1] == 10 and all(l == 2 for _, l in lp[1:])): continue
    shape51 += 1
    bs = blk[bo:fo]
    l0 = bytes(bs[lp[0][0]:lp[0][0]+10])
    b0, b4, b5, b6, b8 = l0[0], l0[4], l0[5], l0[6], l0[8]
    sig = (b4 != 0 and b4 % 2 == 0) and b5 == 0 and b6 != 0 and (b6 & (b6-1)) == 0
    if sig: continue
    if b0 == 0x09 and b4 == 0x02 and b6 == 0x00 and b8 == 0x02 and b5 in (0x00, 0x04, 0x08):
        inkey += 1
        heads = [bs[st] for st, ln in lp[1:]]
        tags = [(h & 3) for h in heads]
        nact = sum(1 for t in tags if t in (1, 2))
        t11 = any(t == 3 for t in tags)
        nvals[(nact, t11)] = nvals.get((nact, t11), 0) + 1
        if len(ex) < 8: ex.append((path.split("/")[-1], nact, t11, l0.hex()))
print(f"51B-shape non-sig mutants: {shape51}; in-key(a8): {inkey}; N-dist(N,tag11): {sorted(nvals.items())}")
for r in ex: print("  EX:", r)
