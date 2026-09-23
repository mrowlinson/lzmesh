#!/usr/bin/env python3
"""cell B: b2 BROKEN (kraft!=1024) after valid b1 -> REJECT whole or fallback?"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from walk import run_dec, walk, parse_footer
from huffparse import parse_block_huff, parse_lanes, kraft_sum_1024
HERE=os.path.dirname(os.path.abspath(__file__))

base=open(os.path.join(HERE,"A_base_enc.lzm"),"rb").read()
# base is 3 blocks + FF. make 2-block prefix X+Y+FF
clean,blks,_=walk(base)
print(f"base clean={clean} blocks={len(blks)} len={len(base)}")
for b in blks: print(" ",b)
# blocks[0], [1] are X,Y; [2] Z; [3] END
x=blks[0]; y=blks[1]
two=base[x["pos"]:x["pos"]+x["len"]] + base[y["pos"]:y["pos"]+y["len"]] + b"\xff"
clean2,blks2,err2=walk(two)
print(f"two-block prefix clean={clean2} err={err2} len={len(two)}")
for b in blks2: print(" ",b)
# baseline decode
ok,n,out,so,se=run_dec(two)
print(f"baseline two decode {so} {se} ok={ok} n={n}")
# expected output len = ds0+ds1
exp_len=x["decoded_size"]+y["decoded_size"]
print(f"exp_len={exp_len} match_len={n==exp_len if ok else False}")
# save baseline
open(os.path.join(HERE,"B_base_two.lzm"),"wb").write(two)
if out: open(os.path.join(HERE,"B_base_two.out"),"wb").write(out)

# parse Y baseline to get lane0 off + meta
fY=parse_footer(two, blks2[1])
okp,errp,detp=parse_block_huff(two, blks2[1], fY)
print(f"Y baseline parse ok={okp} err={errp}")
li=detp["lane_info"]
print(f" Y idxbits={li['index_bits']} ps={li['payload_size']} lens={li['lane_lens']}")
print(f" Y literals meta={detp['subs'][0]['meta_lens']} gb=0x{detp['subs'][0]['group_bitmap']:08x}")

# mutate: zero first 5 bytes of lane0 in Y
# lane0 file off = Y.pos + bitstream_offset + 0
ypos=blks2[1]["pos"]; bo=blks2[1]["bitstream_offset"]; fo=blks2[1]["footer_offset"]
lane0_off=ypos+bo
print(f"lane0_off={lane0_off} (ypos {ypos}+bo {bo}) lane0_len={li['lane_lens'][0]}")
orig5=two[lane0_off:lane0_off+5]
print(f"orig5={orig5.hex()}")

def test_mut(name, mut_bytes):
    cleanm,blksm,errm=walk(mut_bytes)
    print(f"{name} walk clean={cleanm} err={errm} len={len(mut_bytes)}")
    for b in blksm: print("  ",b)
    # parse Y mutated to show kraft
    if cleanm and len(blksm)>=2:
        fYm=parse_footer(mut_bytes, blksm[1])
        okm,errm2,detm=parse_block_huff(mut_bytes, blksm[1], fYm)
        print(f" {name} Y parse ok={okm} err={errm2}")
        if detm and detm["subs"]:
            s0=detm["subs"][0]
            print(f"  lit meta={s0.get('meta_lens')} mkraft={s0.get('meta_kraft')} gb=0x{s0.get('group_bitmap',0):08x} err={s0.get('error')}")
    okd,nd,outd,sod,sed=run_dec(mut_bytes)
    print(f" {name} decode {sod} {sed} ok={okd} n={nd}")
    if okd and outd is not None:
        print(f"  out len {len(outd)} vs baseline {len(out) if out else '?'} match_baseline={outd==out if out else False}")
    print("")
    open(os.path.join(HERE,f"{name}.lzm"),"wb").write(mut_bytes)
    if outd: open(os.path.join(HERE,f"{name}.out"),"wb").write(outd)

# B1: zero 5 bytes
m1=bytearray(two); m1[lane0_off:lane0_off+5]=b"\x00"*5
test_mut("B1_zero5", bytes(m1))
# B2: 0xFF 5 bytes (meta all 7s? 0xFF bits all 1 => meta [7,7,...]? 33 ones => 11x 0b111=7)
m2=bytearray(two); m2[lane0_off:lane0_off+5]=b"\xff"*5
test_mut("B2_ff5", bytes(m2))
# B3: single bit flip in meta (flip LSB of first byte) -> likely kraft break but maybe still valid? test
m3=bytearray(two); m3[lane0_off]^=0x01
test_mut("B3_flip1", bytes(m3))
