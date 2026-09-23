#!/usr/bin/env python3
# multiflip: flip all pad bits together vs singly. own code.
import subprocess, os
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/padding"
TRYDEC=D+"/trydec"; MUT=D+"/_mut2.enc"
def trydec(m,r):
    p=subprocess.run([TRYDEC,m,r,"E05"],capture_output=True,text=True)
    return (p.returncode==0,(p.stdout+p.stderr).strip())
def test(fn,blk_off,lane,ln,abs_off,orig,k):
    enc_path=D+"/"+fn; raw_path=enc_path[:-4]+".raw"
    enc=open(enc_path,"rb").read()
    assert enc[abs_off]==orig, f"orig mismatch {enc[abs_off]:02x} vs {orig:02x}"
    mask_pad=0xFF ^ ((1<<k)-1) if k>0 else 0xFF
    mask_data=(1<<k)-1 if k<8 else 0xFF
    # flip all pad together
    mut=bytearray(enc); mut[abs_off]^=mask_pad
    open(MUT,"wb").write(mut)
    ok_pad,_=trydec(MUT,raw_path)
    # flip all data together (if k>0 and k<8? for k=8, data=all, pad=none)
    if k>0 and k<8:
        mut2=bytearray(enc); mut2[abs_off]^=mask_data
        open(MUT,"wb").write(mut2)
        ok_data,_=trydec(MUT,raw_path)
    elif k==8:
        mut2=bytearray(enc); mut2[abs_off]^=0xFF
        open(MUT,"wb").write(mut2)
        ok_data,_=trydec(MUT,raw_path)
    else: ok_data=None
    # flip lowest pad bit alone (bit k) - should be PASS per single test (if k<8)
    # already known PASS from fliptest, but re-confirm? skip
    print(f"{fn} blk@{blk_off} lane{lane} len={ln} orig={orig:02x} k={k} mask_pad={mask_pad:02x} allpad_flip-> {'OK(still unused)' if ok_pad else 'FAIL(used!)'} ; alldata_flip-> {'OK?!' if ok_data else 'FAIL(data)'}")
    return ok_pad, ok_data
# sample: single1 cases (dc>0) + C0 cases (dc0 multi) + ZERO cases
tests=[
    # single1 dc>0
    ("vec_14_rndA2_SE05.enc",0,0,567,575,0x03,1),
    ("vec_14_rndA2_SE05.enc",0,1,540,1115,0x58,6),
    ("vec_14_rndA2_SE05.enc",0,3,526,2179,0x04,2),
    ("vec_32_mix120kB_SE05.enc",32666,0,5158,37832,0x76,6),
    ("vec_12_per16_SE05.enc",0,0,1,33,0x02,1),  # tiny suffix-only
    ("vec_13_per64_SE05.enc",0,0,1,81,0x08,3),
    ("vec_27_match5k_SE05.enc",0,0,2,5023,0x02,1),
    ("vec_30_incr51k_SE05.enc",0,0,1,273,0x20,5),
    # C0 multi dc0
    ("vec_20_rndA128_SE05.enc",14397,0,3595,18006,0xC0,1),
    ("vec_20_rndA128_SE05.enc",43131,0,103,43248,0xC0,1),
    ("vec_35_mix90kE_SE05.enc",0,4,1716,8597,0xC1,1),
    ("vec_37_sel32A_E01_SE01.enc",0,3,1280,5156,0x12,2),
    ("vec_37_sel32A_E01_SE01.enc",0,4,1280,6436,0x4A,2),
    # ZERO dc0 (should stay OK when flipping pad zeros to ones? flipping zero pad 0->1 should still OK if truly unused)
    ("vec_20_rndA128_SE05.enc",43131,1,96,43344,0x2D,7),
    ("vec_36_sel32A_E00_SE00.enc",0,0,1290,1304,0x03,2),
    # ZERO dc>0 (2 cases)
    ("vec_35_mix90kE_SE05.enc",13765,4,3431,30953,0x00,3),
    ("vec_35_mix90kE_SE05.enc",13765,6,3425,37815,0x04,4),
    # SINGLE1 dc0 (2 cases)
    ("vec_37_sel32A_E01_SE01.enc",0,1,1280,2596,0x80,7),
    ("vec_37_sel32A_E01_SE01.enc",0,2,1280,3876,0x88,7),
]
for t in tests: test(*t)
