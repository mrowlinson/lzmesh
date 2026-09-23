#!/usr/bin/env python3
"""l00big: large-L00 B-sample sweep + stale-source test. Own harness only."""
import sys, json, collections
sys.path.insert(0, '.')
from probe import enc_bytes, dec_bytes, walk, parse_comp, analyze_block, GENS

B = []
NB = 0
for corp in ["TEXT", "MIX", "R8", "BIN", "P8"]:
    for N in [30000, 60000, 100000]:
        for seed in [1, 2, 3, 4, 5]:
            data = GENS[corp](N, seed)
            e = enc_bytes(data, 0xE00)
            if not e: continue
            r, d = dec_bytes(e, N, 0xE00)
            if not (r == N and d == data): continue
            blocks, ok, _ = walk(e)
            if not ok: continue
            # gather per-block payloads for stale-source test
            payIdx = {}
            for bi, b in enumerate(blocks):
                if b["tag"] != 1: continue
                pb = parse_comp(e, b)
                if pb.get("region_size", 0) > 0 and not pb.get("lane_err"):
                    payIdx[bi] = (b["start"], pb)
            for bi, b in enumerate(blocks):
                if b["tag"] != 1: continue
                pb = parse_comp(e, b)
                ab = analyze_block(e, pb)
                if ab["decode"] != "ok": continue
                s = b["start"]; bso = pb["bso"]
                starts = []
                a = 0
                for L in pb["lanes"]:
                    starts.append(a); a += L
                pay = pb["payload"]
                for ld in ab["lanes_detail"]:
                    if ld["L"] == 0 or ld["k"] == 0: continue
                    NB += 1
                    hi = ld["pad"] >> 1
                    bitC = ld["pad"] & 1
                    if bitC != 0:
                        B.append(("BITC1!", corp, N, seed, bi, ld["lane"]))
                        continue
                    if hi == 0: continue
                    # stale-source candidates for pad-high bits
                    off = starts[ld["lane"]] + ld["L"] - 1  # offset in payload
                    m = 8 - ld["k"]
                    mask = 0xFF ^ ((1 << m) - 1)
                    stale_hi = ld["final"] & mask
                    cands = {}
                    # prev block same-lane same-offset
                    if bi - 1 in payIdx:
                        ps, ppb = payIdx[bi - 1]
                        pstarts = []
                        aa = 0
                        for L in ppb["lanes"]:
                            pstarts.append(aa); aa += L
                        li = ld["lane"]
                        if pstarts[li] + off - starts[li] < len(ppb["payload"]) and off - starts[li] >= 0:
                            poff = pstarts[li] + (off - starts[li])
                            if poff < len(ppb["payload"]):
                                cands["prevblk"] = ppb["payload"][poff] & mask
                    # same lane first byte / last-data-byte-1
                    cands["lanefirst"] = pay[starts[ld["lane"]]] & mask
                    # byte region bytes
                    Breg = bytes(e[s+9:s+bso])
                    cands["bytereg0"] = (Breg[0] & mask) if Breg else None
                    B.append((corp, N, seed, bi, ld["lane"], pb["distc"], ld["L"],
                              ld["C"], ld["k"], ld["final"], ld["pad"],
                              pb["tok"], pb["lenc"], pb["litc"], stale_hi, cands))
print(f"L00big lanes={NB} B-multibit={len([x for x in B if x[0]!='BITC1!'])} "
      f"BITC1-viol={len([x for x in B if x[0]=='BITC1!'])}")
bv = collections.Counter(x[10] for x in B if x[0] != "BITC1!")
print("B pad values:", dict(bv))
bk = collections.Counter(x[8] for x in B if x[0] != "BITC1!")
print("B k:", dict(bk))
bc = collections.Counter((x[0], x[1]) for x in B if x[0] != "BITC1!")
print("B by (corp,N):", dict(bc))
# stale-source match rates
mt = collections.Counter(); tot = 0
for x in B:
    if x[0] == "BITC1!": continue
    tot += 1
    stale_hi, cands = x[-2], x[-1]
    for k, v in cands.items():
        if v is not None and v == stale_hi:
            mt[k] += 1
print(f"stale-source matches /{tot}:", dict(mt))
json.dump(B, open("L00B.json", "w"), default=str)
# show all B rows compact
for x in B:
    if x[0] == "BITC1!":
        print("BITC1-VIOLATION:", x); continue
    print(f"B {x[0]} N={x[1]} S={x[2]} bi={x[3]} lane={x[4]} L={x[6]} C={x[7]} k={x[8]} "
          f"fin={x[9]:#04x} pad={x[10]} litc={x[14]} cands={x[-1]}")
