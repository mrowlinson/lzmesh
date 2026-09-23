import json, heapq
from collections import Counter
import sys
sys.path.insert(0, "tmp/encbatt")
from r9t1 import huffman_lens, deflate_clamp
ties = json.load(open("tmp/portrepo/results/encbatt-r8foren/r9ties.json"))
for t in ties:
    hl = huffman_lens(t["freq"], "leaffirst")
    cl = deflate_clamp(t["freq"], hl, max(t["olens"]))
    if cl != t["olens"]:
        f,o,p = t["freq"], t["olens"], t["plens"]
        print(f"=== {t['tag']} blk{t['blk']} kind={t['kind']} bs={t['bs']} omax={max(o)} pmax={max(p)} hmax={max(hl)}")
        ds = [i for i in range(len(f)) if hl[i]!=o[i]]
        print(f"  huff-vs-oracle diffs: {[(i,f[i],hl[i],o[i],p[i]) for i in ds]}")
        ds2 = [i for i in range(len(f)) if cl[i]!=o[i]]
        print(f"  clamp-vs-oracle diffs: {[(i,f[i],cl[i],o[i]) for i in ds2]}")
        # try other tiebreaks + clamp q sweep
        for tb in ["pkgfirst","minsym","maxsym"]:
            h2 = huffman_lens(f, tb)
            ok = "EXACT" if h2==o else ""
            print(f"  tb={tb} hmax={max(h2)} {ok}")
        for q in range(max(o)-2, 11):
            c2 = deflate_clamp(f, hl, q)
            if c2==o: print(f"  clamp q={q}: EXACT")
