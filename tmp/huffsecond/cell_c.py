#!/usr/bin/env python3
"""cell C: table1 syms reused in b2 payload w/o redef -> persist ACCEPT or REJECT?"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from walk import run_dec, walk, parse_footer
from huffparse import parse_block_huff
HERE=os.path.dirname(os.path.abspath(__file__))
two=open(os.path.join(HERE,"B_base_two.lzm"),"rb").read()
base_out=open(os.path.join(HERE,"B_base_two.out"),"rb").read() if os.path.exists(os.path.join(HERE,"B_base_two.out")) else None
clean,blks,_=walk(two)
print(f"base clean={clean} len={len(two)}")
for b in blks: print(" ",b)
# parse X and Y literals to confirm shared groups
for idx in [0,1]:
    f=parse_footer(two, blks[idx])
    ok,err,det=parse_block_huff(two, blks[idx], f)
    s=det["subs"][0]
    print(f"b{idx} lit gb=0x{s['group_bitmap']:08x} meta={s['meta_lens']} distinct={len(set(s['syms']))} syms_set={sorted(set(s['syms']))[:20]}")
    if idx==0: gx=s
    else: gy=s
# Y gb 0x3, groups 0,1. payload uses 0..15. swap group1 -> group2 => new gb 0x5
old_gb=gy["group_bitmap"]
print(f"old_gb=0x{old_gb:08x} pop={bin(old_gb).count('1')}")
# verify payload needs group1 syms 8..15
need1=[c for c in gy["syms"] if 8<=c<=15]
print(f"Y lit payload needs 8..15: count {len(need1)}/{len(gy['syms'])} ex {need1[:10]}")
# X also has group1 (gb 0x3) => stale slots would exist if persist
print(f"X has group1? {(gx['group_bitmap']>>1)&1} (stale candidate)")

def set_lane0_gb(data_bytes, blk, new_gb):
    """rewrite lane0 bits33..64 with new_gb, preserve rest. blk is Y block dict."""
    ypos=blk["pos"]; bo=blk["bitstream_offset"]
    lane0_off=ypos+bo
    m=bytearray(data_bytes)
    # lane bit p -> file byte lane0_off + p//8, bit p%8
    for i in range(32):
        p=33+i
        byte_idx=lane0_off + p//8
        bit=p%8
        v=(new_gb>>i)&1
        if v: m[byte_idx]|=(1<<bit)
        else: m[byte_idx]&=~(1<<bit)
    return bytes(m)

# C1: swap 1->2 (0x3 -> 0x5)
new_gb=0x5
print(f"new_gb=0x{new_gb:08x} pop={bin(new_gb).count('1')}")
mut=set_lane0_gb(two, blks[1], new_gb)
cleanm,blksm,errm=walk(mut)
print(f"C1 walk clean={cleanm} err={errm} len={len(mut)}")
for b in blksm: print(" ",b)
# parse mutated Y
fYm=parse_footer(mut, blksm[1])
okm,errm2,detm=parse_block_huff(mut, blksm[1], fYm)
print(f"C1 Y parse ok={okm} err={errm2}")
if detm:
    for s in detm["subs"]:
        if s.get("skipped"): print(f" {s['name']} skipped"); continue
        print(f" {s['name']} gb=0x{s.get('group_bitmap',0):08x} kraft={s.get('kraft')} mkraft={s.get('meta_kraft')} err={s.get('error')} distinct={len(set(s.get('syms',[]))) if s.get('syms') else '?'}")
        if s["name"]=="literals" and s.get("syms"):
            print(f"  lit syms first16={s['syms'][:16]} set={sorted(set(s['syms']))[:24]}")
# decode
okd,nd,outd,sod,sed=run_dec(mut)
print(f"C1 decode {sod} {sed} ok={okd} n={nd}")
if okd and outd is not None:
    print(f" out len {len(outd)} vs base {len(base_out)} match_base={outd==base_out}")
    # find first diff
    if outd!=base_out and base_out:
        for i,(a,b) in enumerate(zip(outd,base_out)):
            if a!=b:
                print(f" first diff at {i}: got {a} exp {b}")
                break
else:
    print(f" REJECT (no fallback/persist). whole-stream code 0.")
open(os.path.join(HERE,"C1_swap12.lzm"),"wb").write(mut)
if outd: open(os.path.join(HERE,"C1_swap12.out"),"wb").write(outd)

# C2: swap 1->31 (far unused group) => new gb bit0+bit31 = 0x80000001
new_gb2=(1<<0)|(1<<31)
print(f"\nC2 new_gb2=0x{new_gb2:08x}")
mut2=set_lane0_gb(two, blks[1], new_gb2)
clean2,blks2,err2=walk(mut2)
print(f"C2 walk clean={clean2} err={err2}")
fY2=parse_footer(mut2, blks2[1])
ok2,errm2b,det2=parse_block_huff(mut2, blks2[1], fY2)
print(f"C2 Y parse ok={ok2} err={errm2b}")
if det2:
    s0=det2["subs"][0]
    print(f" lit gb=0x{s0.get('group_bitmap',0):08x} kraft={s0.get('kraft')} err={s0.get('error')}")
okd2,nd2,outd2,sod2,sed2=run_dec(mut2)
print(f"C2 decode {sod2} {sed2} ok={okd2} n={nd2}")
open(os.path.join(HERE,"C2_swap131.lzm"),"wb").write(mut2)
if outd2: open(os.path.join(HERE,"C2_swap131.out"),"wb").write(outd2)
