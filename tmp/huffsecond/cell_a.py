#!/usr/bin/env python3
"""cell A: two HUFF blocks diff tables, b2 needs table2-only syms, ACCEPT?"""
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from walk import run_enc, run_dec, walk, parse_footer
from huffparse import parse_block_huff
HERE=os.path.dirname(os.path.abspath(__file__))
def gen_alpha(n, alpha, seed):
    import random
    r=random.Random(seed)
    base=[r.randrange(alpha) for _ in range(n)]
    for off in range(5000,n-500,5000):
        cp=min(2000,n-off)
        base[off:off+cp]=base[off-4000:off-4000+cp]
    return bytes(base)

# use alpha16-60k (3 blocks) and alpha4-30k (2 blocks) for A cells
cases=[(60000,16,60016),(30000,4,30004),(100000,8,100008)]
for sz,alpha,seed in cases:
    data=gen_alpha(sz,alpha,seed)
    enc,_,_=run_enc(data)
    clean,blks,_=walk(enc)
    comps=[b for b in blks if b["tag"]==1]
    print(f"=== A sz={sz} alpha={alpha} clean={clean} ncomp={len(comps)} enclen={len(enc)} ===")
    # parse first two comp blocks
    det0=None; det1=None; f0=None; f1=None
    for idx,b in enumerate(comps[:2]):
        f=parse_footer(enc,b)
        ok,err,det=parse_block_huff(enc,b,f)
        print(f" b{idx} pos={b['pos']} ds={b['decoded_size']} modes={f['modes']} parse_ok={ok} err={err}")
        if idx==0: det0=det; f0=f
        else: det1=det; f1=f
    # diff tables: compare literals + tokens gb + lengths + sym sets
    for si,name in enumerate(["literals","tokens","lengths","distances"]):
        s0=det0["subs"][si]; s1=det1["subs"][si]
        if s0.get("skipped") or s1.get("skipped"):
            print(f"  {name}: skipped (modes {f0['modes'][si]},{f1['modes'][si]})")
            continue
        gb0=s0["group_bitmap"]; gb1=s1["group_bitmap"]
        same_gb=(gb0==gb1); same_meta=(s0["meta_lens"]==s1["meta_lens"]); same_len=(s0["lengths"]==s1["lengths"])
        set0=set(s0["syms"]); set1=set(s1["syms"])
        only1=set1-set0; only0=set0-set1
        # groups present
        g0=set(g for g in range(32) if (gb0>>g)&1); g1=set(g for g in range(32) if (gb1>>g)&1)
        gonly1=g1-g0
        print(f"  {name}: same_gb={same_gb} same_meta={same_meta} same_lengths={same_len} gb0=0x{gb0:08x} gb1=0x{gb1:08x}")
        print(f"    distinct0={len(set0)} distinct1={len(set1)} only_in_b1={len(only1)} {sorted(list(only1))[:20]} gonly1={sorted(gonly1)}")
        # table2-only proof: symbols in b1 payload not definable under table0? check lengths0 zero for those syms
        if only1:
            undef=[s for s in only1 if s0["lengths"][s]==0]
            print(f"    of only_in_b1, undef_in_table0={len(undef)}/{len(only1)} ex={undef[:10]}")
            # if any undef, then table0 cannot encode those syms -> b1 must use table1
    # roundtrip
    ok,n,out,so,se=run_dec(enc)
    print(f"  decode ok={ok} n={n} match={out==data} {so}")
    # save one case for later mutations (use first 2-block? use alpha16-60k b0,b1)
    if sz==60000 and alpha==16:
        open(os.path.join(HERE,"A_base_data.bin"),"wb").write(data)
        open(os.path.join(HERE,"A_base_enc.lzm"),"wb").write(enc)
        print(f"  saved A_base_* for B/C")
    print("")
