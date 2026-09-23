#!/usr/bin/env python3
"""gen bothesc grid"""
import struct, math, os, sys
sys.path.insert(0,"/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/bothesc")
from builder import build_block, build_bitstream, dist_encode, write_case, OUT
def pat(first,run):
    # first byte + run pattern bytes 0x42+i
    return bytes([first]+[(0x42+i)&0xFF for i in range(run)])
def u32le(v): return struct.pack("<I",v)
# (a) both short rep0: lit_extra=5 len_extra=12
lit_run_a=3+5; match_a=9+12; dec_a=1+lit_run_a+match_a; lit_a=pat(0x41,lit_run_a)
tok_a=bytes([0xC7])
lb_a_litfirst=bytes([5,12]); lb_a_lenfirst=bytes([12,5])
for nm,lb in [("a_litfirst",lb_a_litfirst),("a_lenfirst",lb_a_lenfirst)]:
    s,m=build_block(dec_a,lit_a,tok_a,lb,b"",b"",0)
    write_case(nm,s,{**m,"dec":dec_a,"lit_run":lit_run_a,"match":match_a,"lb":lb.hex()})
# (b) lit ff300 + len short12 rep0
lit_extra_b=300; len_extra_b=12; lit_run_b=3+lit_extra_b; match_b=9+len_extra_b; dec_b=1+lit_run_b+match_b
lit_b=pat(0x41,lit_run_b); tok_b=bytes([0xC7])
lb_b_litfirst=b"\xff"+u32le(300)+bytes([12])
lb_b_lenfirst=bytes([12])+b"\xff"+u32le(300)
for nm,lb in [("b_litfirst",lb_b_litfirst),("b_lenfirst",lb_b_lenfirst)]:
    s,m=build_block(dec_b,lit_b,tok_b,lb,b"",b"",0)
    write_case(nm,s,{**m,"dec":dec_b,"lit_run":lit_run_b,"match":match_b,"lb":lb.hex(' ')})
# (c) lit short5 + len ff400 rep0
lit_extra_c=5; len_extra_c=400; lit_run_c=3+5; match_c=9+400; dec_c=1+lit_run_c+match_c
lit_c=pat(0x41,lit_run_c); tok_c=bytes([0xC7])
lb_c_litfirst=bytes([5])+b"\xff"+u32le(400)
lb_c_lenfirst=b"\xff"+u32le(400)+bytes([5])
for nm,lb in [("c_litfirst",lb_c_litfirst),("c_lenfirst",lb_c_lenfirst)]:
    s,m=build_block(dec_c,lit_c,tok_c,lb,b"",b"",0)
    write_case(nm,s,{**m,"dec":dec_c,"lit_run":lit_run_c,"match":match_c,"lb":lb.hex(' ')})
# (d) both ff rep0: lit300 len400
lit_extra_d=300; len_extra_d=400; lit_run_d=303; match_d=409; dec_d=1+303+409
lit_d=pat(0x41,303); tok_d=bytes([0xC7])
lb_d_litfirst=b"\xff"+u32le(300)+b"\xff"+u32le(400)
lb_d_lenfirst=b"\xff"+u32le(400)+b"\xff"+u32le(300)
for nm,lb in [("d_litfirst",lb_d_litfirst),("d_lenfirst",lb_d_lenfirst)]:
    s,m=build_block(dec_d,lit_d,tok_d,lb,b"",b"",0)
    write_case(nm,s,{**m,"dec":dec_d,"lb":lb.hex(' ')})
# baselines: lit direct + len esc
# base1: lit=2 direct, len_extra=20 -> match29, dec=1+2+29=32
lit_base1=pat(0x41,2); tok_base1=bytes([0x87]) # lit=2(10),new0,rep0,len=7 esc -> 10 0 00 111 = 0x87
lb_base1=bytes([20])
s,m=build_block(32,lit_base1,tok_base1,lb_base1,b"",b"",0)
write_case("base_lit2_lenesc20",s,{**m,"dec":32})
# base2: lit=0 direct, len_extra=12 -> match21, dec=1+0+21=22, lit_count=1, byte_region=1+1+1=3, footer=12, 12<22 ok
lit_base2=bytes([0x41]); tok_base2=bytes([0x07]) # 00 0 00 111
lb_base2=bytes([12])
s,m=build_block(22,lit_base2,tok_base2,lb_base2,b"",b"",0)
write_case("base_lit0_lenesc12",s,{**m,"dec":22})
print("grid abcd+base done")
# (e) new_dist cases
def lane_for_suffix(sb,suffix):
    # single distance -> lane0 holds suffix bits LSB-first
    if sb==0:
        return [b""]*8
    nbytes=(sb+7)//8
    # pack suffix LSB-first starting bit0
    v=suffix & ((1<<sb)-1)
    payload=v.to_bytes(nbytes,'little')
    return [payload]+[b""]*7
# e1: both short, d=9, lit_extra5 len_extra12
for tag in ["e1"]:
    lit_ex=5; len_ex=12; lit_run=8; match_code=31+12; match_len=match_code+2; dec=1+lit_run+match_len
    lit=pat(0x41,lit_run); tok=bytes([0xFF])
    sym,sb,suf=dist_encode(9); print(f"e1 d9 sym={sym:02x} sb={sb} suf={suf}")
    bs=build_bitstream(lane_for_suffix(sb,suf))
    print(f"e1 bitstream {bs.hex(' ')}")
    for nm,lb in [("e1_litfirst",bytes([5,12])),("e1_lenfirst",bytes([12,5]))]:
        s,m=build_block(dec,lit,tok,lb,bytes([sym]),bs,0)
        write_case(nm,s,{**m,"dec":dec,"lit_run":lit_run,"match":match_len,"lb":lb.hex(),"d":9,"sym":f"{sym:02x}","sb":sb,"suf":suf})
# e2: both short, d=100, lit_extra100 len12 -> lit_run103 match45 dec149
sym,sb,suf=dist_encode(100); print(f"e2 d100 sym={sym:02x} sb={sb} suf={suf}")
bs=build_bitstream(lane_for_suffix(sb,suf)); print(f"e2 bitstream {bs.hex(' ')}")
lit_run2=103; match2=45; dec2=1+103+45; lit2=pat(0x41,103); tok2=bytes([0xFF])
for nm,lb in [("e2_litfirst",bytes([100,12])),("e2_lenfirst",bytes([12,100]))]:
    s,m=build_block(dec2,lit2,tok2,lb,bytes([sym]),bs,0)
    write_case(nm,s,{**m,"dec":dec2,"lb":lb.hex()})
# e3: lit ff300 + len short12, new_dist d100
lit_run3=303; match3=45; dec3=1+303+45; lit3=pat(0x41,303)
for nm,lb in [("e3_litfirst",b"\xff"+u32le(300)+bytes([12])),("e3_lenfirst",bytes([12])+b"\xff"+u32le(300))]:
    s,m=build_block(dec3,lit3,tok2,lb,bytes([sym]),bs,0)
    write_case(nm,s,{**m,"dec":dec3,"lb":lb.hex(' ')})
# e4: both ff, new_dist d100: lit300 len400 -> lit303 match433? 31+400+2=433 dec737
match4=31+400+2; dec4=1+303+match4; lit4=pat(0x41,303)
for nm,lb in [("e4_litfirst",b"\xff"+u32le(300)+b"\xff"+u32le(400)),("e4_lenfirst",b"\xff"+u32le(400)+b"\xff"+u32le(300))]:
    s,m=build_block(dec4,lit4,tok2,lb,bytes([sym]),bs,0)
    write_case(nm,s,{**m,"dec":dec4,"lb":lb.hex(' ')})
print("grid e done")
