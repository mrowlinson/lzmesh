#!/usr/bin/env python3
import struct, math, os, sys
sys.path.insert(0,"/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/bothesc")
from builder import build_block, build_bitstream, dist_encode, write_case
def pat(first,run): return bytes([first]+[(0x42+i)&0xFF for i in range(run)])
def u32le(v): return struct.pack("<I",v)
# f1 both short max: lit254 len253
lit_run=3+254; match=9+253; dec=1+lit_run+match; lit=pat(0x41,lit_run); tok=bytes([0xC7])
for nm,lb in [("f1_litfirst",bytes([254,253])),("f1_lenfirst",bytes([253,254]))]:
    s,m=build_block(dec,lit,tok,lb,b"",b"",0)
    write_case(nm,s,{**m,"dec":dec,"lb":lb.hex()})
# f2 lit255ff + len12
lit_run2=3+255; match2=21; dec2=1+lit_run2+match2; lit2=pat(0x41,lit_run2)
for nm,lb in [("f2_litfirst",b"\xff"+u32le(255)+bytes([12])),("f2_lenfirst",bytes([12])+b"\xff"+u32le(255))]:
    s,m=build_block(dec2,lit2,tok,lb,b"",b"",0)
    write_case(nm,s,{**m,"dec":dec2,"lb":lb.hex(' ')})
# f3 lit12? wait lit short5 + len255ff
lit_run3=8; match3=9+255; dec3=1+8+match3; lit3=pat(0x41,8)
for nm,lb in [("f3_litfirst",bytes([5])+b"\xff"+u32le(255)),("f3_lenfirst",b"\xff"+u32le(255)+bytes([5]))]:
    s,m=build_block(dec3,lit3,tok,lb,b"",b"",0)
    write_case(nm,s,{**m,"dec":dec3,"lb":lb.hex(' ')})
# f4 both 255
lit_run4=258; match4=264; dec4=1+258+264; lit4=pat(0x41,258)
for nm,lb in [("f4_litfirst",b"\xff"+u32le(255)+b"\xff"+u32le(255)),("f4_lenfirst",b"\xff"+u32le(255)+b"\xff"+u32le(255))]:
    # both orders identical bytes when values equal! Need distinct to test order. Use 255 vs 256.
    pass
# f4b both ff distinct: lit255 len256
lit_run4b=258; match4b=265; dec4b=1+258+265; lit4b=pat(0x41,258)
for nm,lb in [("f4b_litfirst",b"\xff"+u32le(255)+b"\xff"+u32le(256)),("f4b_lenfirst",b"\xff"+u32le(256)+b"\xff"+u32le(255))]:
    s,m=build_block(dec4b,lit4b,tok,lb,b"",b"",0)
    write_case(nm,s,{**m,"dec":dec4b,"lb":lb.hex(' ')})
# e0: new_dist d1 sb0 empty bitstream, both short 5,12
sym0,sb0,suf0=dist_encode(1); print(f"e0 d1 sym={sym0:02x} sb={sb0} suf={suf0}")
lit_e0=pat(0x41,8); tok_e0=bytes([0xFF]); dec_e0=54
for nm,lb in [("e0_litfirst_emptybs",bytes([5,12])),("e0_lenfirst_emptybs",bytes([12,5]))]:
    s,m=build_block(dec_e0,lit_e0,tok_e0,lb,bytes([sym0]),b"",0)
    write_case(nm,s,{**m,"dec":dec_e0})
# e1 wrong lane: lane0 wrong(1), lane1 correct(0)
bs_wrong1=build_bitstream([bytes([0x01]),bytes([0x00]),b"",b"",b"",b"",b"",b""])
print(f"e1 wronglane bs {bs_wrong1.hex(' ')}")
lit_e1=pat(0x41,8); sym1,_,_=dist_encode(9)
s,m=build_block(54,lit_e1,bytes([0xFF]),bytes([5,12]),bytes([sym1]),bs_wrong1,0)
write_case("e1_wronglane",s,{**m,"dec":54})
# e2 wrong lane: lane0=7, lane1=5
bs_wrong2=build_bitstream([bytes([0x07]),bytes([0x05]),b"",b"",b"",b"",b"",b""])
print(f"e2 wronglane bs {bs_wrong2.hex(' ')}")
lit_e2=pat(0x41,103); sym2,_,_=dist_encode(100)
s,m=build_block(149,lit_e2,bytes([0xFF]),bytes([100,12]),bytes([sym2]),bs_wrong2,0)
write_case("e2_wronglane",s,{**m,"dec":149})
print("extra grid done")
