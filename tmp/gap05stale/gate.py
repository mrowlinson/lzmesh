#!/usr/bin/env python3
"""gate: multi-block periodic non-L00 -> distc=0 blocks? Own harness."""
import sys
sys.path.insert(0, '.')
from probe import enc_bytes, dec_bytes, walk, parse_comp, analyze_block

for N in [200000, 400000]:
    base = (b"ABCDEFGH" * ((N + 7) // 8))[:N]
    for alg, lv in [(0xE01, "L01"), (0xE05, "L05"), (0xE09, "L09")]:
        e = enc_bytes(base, alg)
        r, d = dec_bytes(e, N, alg)
        mok = (r == N and d == base)
        blocks, ok, _ = walk(e)
        comp = [b for b in blocks if b["tag"] == 1]
        line = f"N={N} {lv} mok={mok} walk={ok} nblocks={len(blocks)} comp={len(comp)}"
        distcs = []
        for b in comp:
            pb = parse_comp(e, b)
            ab = analyze_block(e, pb)
            if ab["decode"] != "ok":
                distcs.append(f"bi{b['start']}?{ab['decode']}")
                continue
            distcs.append(pb["distc"])
            if pb["distc"] == 0 and pb.get("region_size", 0) > 0:
                print(f"  !! {lv} N={N} distc=0 nonempty-bs modes={pb['modes']} "
                      f"counts={(pb['tok'], pb['lenc'], pb['litc'])}")
                for ld in ab["lanes_detail"]:
                    if ld["L"] > 0 and ld["k"] > 0:
                        print(f"     lane={ld['lane']} L={ld['L']} C={ld['C']} k={ld['k']} "
                              f"fin={ld['final']} pad={ld['pad']}")
        print(line + f" distcs={distcs}")
