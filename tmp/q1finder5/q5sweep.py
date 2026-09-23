#!/usr/bin/env python3
"""U5 split sweep: prefix L=0..20K step500 x rand/zeros/period4 + island suffix."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from q5lib import *

def prefix(kind, L, seed):
    if kind == "rand": return xorshift64star(seed, L)
    if kind == "zeros": return bytes(L)
    if kind == "period4": return (bytes([(seed + i) & 0xFF for i in range(4)]) * ((L + 3) // 4))[:L]
    raise ValueError(kind)

SUFFIX_N = 8000; ISL = 1000; K = 70; DD = 64
results = []
for kind in ("rand", "zeros", "period4"):
    for L in range(0, 20001, 500):
        seed = 0x5000 + L
        pre = prefix(kind, L, seed)
        suf, Q = island_cell(n=SUFFIX_N, P=ISL, K=K, d_near=DD, seed=seed ^ 0x77, qseed=0x999)
        data = pre + suf
        P = L + ISL
        name = "sw-%s-%05d" % (kind, L)
        try:
            kv, enc = run_enc(name, data)
            blks = walk_blocks(enc)
            nb = len([b for b in blks if b["tag"] != 0xFF])
            # block-rel offset of island: find block containing P
            ro = 0; brel = None; bi = None
            for idx, b in enumerate(blks):
                if b["tag"] == 0xFF: break
                if ro <= P < ro + b["raw"]:
                    brel = P - ro; bi = idx; break
                ro += b["raw"]
            # take/skip at P
            sol, rec, tot = solve_stream(enc)
            take = None; det = ""
            opos = 0
            for blk in sol:
                if blk.get("raw") or blk["sol"].get("huffman"):
                    if blk.get("raw"): opos += blk["blk"]["raw"]
                    else: det = "HUFF"; break
                    continue
                for e in blk["sol"]["events"]:
                    opos = e["out"]
                    if opos - e["mlen"] <= P < opos and e["mlen"] >= 4:
                        take = True; det = "S(d%d,L%d)" % (e["d"], e["mlen"]); break
                if take: break
            if take is None and det != "HUFF": take = False; det = "LIT"
            if nb == 1 and blks[0]["tag"] == 0 and det in ("", "LIT"):
                det = "RAWFB"
            splits = []
            ro2 = 0
            for b in blks:
                if b["tag"] == 0xFF: break
                splits.append(ro2); ro2 += b["raw"]
            results.append((kind, L, P, kv["enc"], nb, bi, brel, take, det, splits))
            print("%s L=%d P=%d enc=%s nb=%d bi=%s brel=%s take=%s %s" % (
                kind, L, P, kv["enc"], nb, bi, brel, take, det), flush=True)
        except Exception as ex:
            print(kind, L, "FAIL", ex, flush=True)
            results.append((kind, L, P, "FAIL", 0, None, None, None, str(ex), []))

with open(os.path.join(HERE, "logs", "q5-sweep.log"), "w") as f:
    for r in results:
        f.write("%s L=%d P=%d enc=%s nb=%d bi=%s brel=%s take=%s det=%s splits=%s\n" % r)
print("SWEEP-DONE n=%d" % len(results))
