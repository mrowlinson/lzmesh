"""flip_autopsy.py — sp217 down0 flip: find trigger. Own code."""
import os, struct
import c7lib

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(HERE, "work")

SEED = 217
S = 41
IEND = 2000 + S
P = 2000

buf = c7lib.gen_input(SEED, S)
print(f"sp217 S41 end{IEND} len={len(buf)}")

# e01 footer (T2 baseline?) + e05 RAW confirm
for algo in ("e05", "e01"):
    lz_path = os.path.join(WORK, f"sp{SEED}_S{S}.{algo}.lz")
    with open(lz_path, "rb") as f:
        lz = f.read()
    tag = lz[0]
    print(f"{algo}: enc={len(lz)} tag={tag:02x} sha={c7lib.sha256_bytes(lz)[:16]}")
    if tag == 0x01:
        ft = c7lib.parse_comp_footer(lz)
        print(f"  foot T={ft['token_count']} L={ft['length_count']} lit={ft['literal_count']} d={ft['distance_count']} fl={ft['flags']:04x} bo={ft['bitstream_offset']} fo={ft['footer_offset']}")
        # byte-region toks/lens if RAW modes?
        modes = ft["modes"]
        print(f"  modes={modes}")
        if modes[1] == 0:  # tokens RAW
            # byte region cursor: lit RAW? lit count, then toks
            # lit mode?
            print(f"  (token RAW: count {ft['token_count']})")
    # walk
    blocks, raw_sum, wok, tags = c7lib.block_walk(lz)
    print(f"  walk blocks={blocks} raw_sum={raw_sum} ok={wok}")

# broad scans
print("\n-- 3-mer counts (any cnt>=2) --")
n = len(buf)
posmap = {}
for i in range(n - 2):
    k = bytes(buf[i:i+3])
    posmap.setdefault(k, []).append(i)
cnts = {}
for k, lst in posmap.items():
    if len(lst) >= 2:
        cnts[len(lst)] = cnts.get(len(lst), 0) + 1
print(f"cnt dist (cnt>=2): {sorted(cnts.items())}")
# list all cnt>=2 with ml/backext, sorted by dst
print("\n-- all cnt>=2 3-mers (ml, be, positions) --")
cands = []
for k, lst in posmap.items():
    if len(lst) < 2:
        continue
    # for cnt>2, list all pairs? just first pair + count
    for idx in range(len(lst) - 1):
        src, dst = lst[idx], lst[idx+1]
        ml = 3
        while src + ml < n and dst + ml < n and buf[src+ml] == buf[dst+ml]:
            ml += 1
        be = 0
        while src-1-be >= 0 and dst-1-be >= 0 and buf[src-1-be] == buf[dst-1-be]:
            be += 1
        cands.append({"mer": k.hex(), "cnt": len(lst), "src": src, "dst": dst,
                      "dist": dst-src, "ml": ml, "be": be,
                      "b4s": buf[src+3] if src+3 < n else None,
                      "b4d": buf[dst+3] if dst+3 < n else None})
cands.sort(key=lambda d: d["dst"])
for c in cands:
    print(f"  {c['mer']} cnt={c['cnt']} {c['src']}->{c['dst']} d={c['dist']} ml={c['ml']} be={c['be']} "
          f"b4={c['b4s']:02x}/{c['b4d']:02x}" if c['b4s'] is not None else f"  {c['mer']} cnt={c['cnt']} {c['src']}->{c['dst']} d={c['dist']} ml={c['ml']} be={c['be']}")

# 4-mer cnt>=2?
print("\n-- 4-mer cnt>=2 --")
pos4 = {}
for i in range(n - 3):
    k = bytes(buf[i:i+4])
    pos4.setdefault(k, []).append(i)
found4 = [(k.hex(), v) for k, v in pos4.items() if len(v) >= 2]
print(f"4-mer pairs: {len(found4)}")
for mh, lst in sorted(found4, key=lambda x: x[1][1])[:20]:
    print(f"  {mh} @ {lst}")

# len3-8 short matches downstream? brute: for each dst downstream, longest match with any src<dst?
# cheaper: check dst in 2041..8192, src<dst, matchlen>=3?
print("\n-- downstream short-match census (len>=3, any src<dst, dst>=2041) --")
# naive O(n^2) too slow (8192^2). Use 3-mer map: for each dst, check if 3-mer at dst has any earlier occurrence
matches = []
for dst in range(IEND, n - 2):
    k = bytes(buf[dst:dst+3])
    lst = posmap.get(k, [])
    earlier = [s for s in lst if s < dst]
    if not earlier:
        continue
    # longest match among earlier?
    best = 0
    best_src = None
    for s in earlier:
        ml = 3
        while s + ml < n and dst + ml < n and buf[s+ml] == buf[dst+ml]:
            ml += 1
        if ml > best:
            best = ml; best_src = s
    # backext for best?
    be = 0
    s = best_src
    while s-1-be >= 0 and dst-1-be >= 0 and buf[s-1-be] == buf[dst-1-be]:
        be += 1
    matches.append({"dst": dst, "src": best_src, "ml": best, "be": be, "cnt": len(lst), "mer": k.hex()})
print(f"dst with >=3B match: {len(matches)}")
# filter ml 3..8, show all (should be few? but random sea + island? island A-run creates many A-matches? dst downstream of island, src in island? A-run 41B, sea random, A-matches unlikely except A-runs? Actually sea random, island A-run, downstream sea random, 3-mer AAA unlikely in sea? AAA probability (1/256)^3? Actually need AAA in sea to match island? Rare. So matches few.)
for m in sorted(matches, key=lambda d: d["dst"])[:40]:
    print(f"  dst={m['dst']} src={m['src']} ml={m['ml']} be={m['be']} cnt={m['cnt']} mer={m['mer']}")
if len(matches) > 40:
    print(f"  ... +{len(matches)-40} more")
print("done flip autopsy")
