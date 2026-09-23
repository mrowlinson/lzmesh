#!/usr/bin/env python3
# confirm remaining anomalies: 3 multi dc>0 + 2 noncontig. own code.
import subprocess
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/padding"
TRYDEC=D+"/trydec"; MUT=D+"/_mut2.enc"
def trydec(m,r):
    import subprocess
    p=subprocess.run([TRYDEC,m,r,"E05"],capture_output=True,text=True)
    return (p.returncode==0)
def test(fn,blk,lane,ln,abs_off,orig,k):
    enc=open(D+"/"+fn,"rb").read(); raw=D+"/"+fn[:-4]+".raw"
    assert enc[abs_off]==orig
    mask_pad=0xFF ^ ((1<<k)-1) if 0<k<8 else (0xFF if k==0 else 0x00)
    mut=bytearray(enc); mut[abs_off]^=mask_pad
    open(MUT,"wb").write(mut); ok_pad=trydec(MUT,raw)
    print(f"{fn} blk@{blk} lane{lane} orig={orig:02x} k={k} allpad->{ 'OK' if ok_pad else 'FAIL'}")
# 3 multi dc>0 (from padanalyze): vec26 blk5810 lane3 8e k5, vec35 blk13765 lane2 1d k3, lane7 c1 k1
test("vec_26_text500k_SE05.enc",5810,3,1472,11738,0x8E,5)
test("vec_35_mix90kE_SE05.enc",13765,2,3430,24095,0x1D,3)
test("vec_35_mix90kE_SE05.enc",13765,7,3431,41246,0xC1,1)
# 2 noncontig: need per-bit re-test to confirm false PASS bits
# vec26 blk39821 lane7 orig1a, pat PPPPFPFF (bits0,1 FAIL, bit2 PASS?, bit3 FAIL, bits4-7 PASS)
# flip bit2 alone (should be PASS per fliptest, but suspected false PASS=true used? No, false PASS means truly used but flip OK. Re-flip to confirm OK.)
# flip bits4-7 together (pad, should OK), flip bits0,1,3 together (data, should FAIL)
import os
def flip_bits(fn,blk,abs_off,bits):
    enc=open(D+"/"+fn,"rb").read(); raw=D+"/"+fn[:-4]+".raw"
    mut=bytearray(enc)
    for b in bits: mut[abs_off]^=(1<<b)
    open(MUT,"wb").write(mut); return trydec(MUT,raw)
print("noncontig vec26 blk39821 lane7 orig1a:")
for b in range(8):
    print(f" bit{b} alone -> {'OK' if flip_bits('vec_26_text500k_SE05.enc',39821,62064,[b]) else 'FAIL'}")
print(f" bits4-7 together -> {'OK' if flip_bits('vec_26_text500k_SE05.enc',39821,62064,[4,5,6,7]) else 'FAIL'}")
print(f" bits0,1,3 together -> {'OK' if flip_bits('vec_26_text500k_SE05.enc',39821,62064,[0,1,3]) else 'FAIL'}")
print(f" bits0-3 together -> {'OK' if flip_bits('vec_26_text500k_SE05.enc',39821,62064,[0,1,2,3]) else 'FAIL'}")
print("noncontig vec34 blk15964 lane0 orig33:")
for b in range(8):
    print(f" bit{b} alone -> {'OK' if flip_bits('vec_34_mix60kD_SE05.enc',15964,16943,[b]) else 'FAIL'}")
