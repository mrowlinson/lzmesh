#!/usr/bin/env python3
"""test huffparse on genuine Apple blocks. terse."""
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from walk import run_enc, run_dec, walk, parse_footer
from huffparse import parse_block_huff
HERE=os.path.dirname(os.path.abspath(__file__))

def gen_alpha(n, alpha, seed=2):
    r=random.Random(seed)
    base=[r.randrange(alpha) for _ in range(n)]
    for off in range(5000,n-500,5000):
        cp=min(2000,n-off)
        base[off:off+cp]=base[off-4000:off-4000+cp]
    return bytes(base)

for sz,alpha in [(60000,16),(30000,4)]:
    data=gen_alpha(sz,alpha,seed=sz+alpha)
    enc,_,_=run_enc(data)
    clean,blks,_=walk(enc)
    print(f"=== sz={sz} alpha={alpha} blocks={len(blks)} ===")
    for b in blks:
        if b.get("tag")!=1: continue
        f=parse_footer(enc,b)
        print(f" pos={b['pos']} ds={b['decoded_size']} modes={f['modes']} counts lit={f['literal_count']} tok={f['token_count']} len={f['length_count']} dist={f['distance_count']}")
        ok,err,det=parse_block_huff(enc,b,f)
        print(f"  parse ok={ok} err={err}")
        if det:
            li=det["lane_info"]
            print(f"  idxbits={li['index_bits']} ps={li['payload_size']} lens={li['lane_lens']}")
            for s in det["subs"]:
                if s.get("skipped"): print(f"   {s['name']}: mode={s['mode']} skipped"); continue
                if s.get("error"): print(f"   {s['name']}: ERROR {s['error']} meta={s.get('meta_lens')} gb=0x{s.get('group_bitmap',0):08x} kraft={s.get('kraft')}"); continue
                print(f"   {s['name']}: meta={s['meta_lens']} mkraft={s['meta_kraft']} mmax={s['meta_max']} gb=0x{s['group_bitmap']:08x} used={s['used']} kraft={s['kraft']} max={s['max_len']} nsyms={len(s['syms'])}")
                # show distinct syms + first few
                print(f"     distinct={len(set(s['syms']))} first16={s['syms'][:16]}")
            if "lane_pos_end" in det:
                print(f"  lane pos end={det['lane_pos_end']} total={det['lane_bits_total']}")
    print("")
