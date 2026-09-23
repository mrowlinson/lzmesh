#!/usr/bin/env python3
"""Forge controls: flip suffix LSB (should misdecode/reject) + pad bit (should accept)."""
import os, subprocess
from parse import walk, parse_comp
def forge_flip(enc_path, lane_idx, bit_pos, out_path):
    src = bytearray(open(enc_path, "rb").read())
    blocks, epos, ok, reason = walk(bytes(src))
    assert ok
    b = blocks[0]; c = parse_comp(bytes(src), b)
    ll = c["lane_lens"]; ln = ll[lane_idx]
    assert bit_pos < ln*8
    start = sum(ll[:lane_idx]); bso=c["bso"]; pos=c["pos"]
    abs_off = pos+bso+start+bit_pos//8
    old = src[abs_off]; src[abs_off] = old ^ (1<<(bit_pos%8))
    open(out_path,"wb").write(src)
    return old, src[abs_off]
def decode_check(enc_path, cap, ref_path):
    out = enc_path+".dec2"
    r = subprocess.run(["./mesh_probe","dec",enc_path,out,str(cap)],capture_output=True,text=True,cwd=os.path.dirname(os.path.abspath(__file__)))
    ret=None
    for line in r.stdout.splitlines():
        if line.startswith("enc="):
            for part in line.split():
                if part.startswith("dec="): ret=int(part.split("=")[1])
    ref=open(ref_path,"rb").read()
    if ret==0: return 0,False
    dec=open(out,"rb").read() if os.path.exists(out) else b""
    return ret, (ret==len(ref) and dec==ref)
H=os.path.dirname(os.path.abspath(__file__))
# suffix LSB flips (bit0 of lane0, first suffix LSB) — expect MISDECODE or REJECT (load-bearing)
suffix_cases=[
    ("enc_single_D57.bin","in_single_D57.bin",0,0,"D57 suffix0"),
    ("enc_single_D100.bin","in_single_D100.bin",0,0,"D100 suffix0"),
    ("enc_single_D600.bin","in_single_D600.bin",0,0,"D600 suffix0"),
    ("enc_single_D3000.bin","in_single_D3000.bin",0,0,"D3000 sb8 suffix0"),
    ("enc_single_D9.bin","in_single_D9.bin",0,0,"D9 sb1 suffix0"),
    ("enc_multi_A_8xSb3.bin","in_multi_A_8xSb3.bin",0,0,"A lane0 suffix0"),
    ("enc_multi_B_12xSb3.bin","in_multi_B_12xSb3.bin",0,0,"B lane0 first-suffix0"),
    ("enc_multi_B_12xSb3.bin","in_multi_B_12xSb3.bin",0,3,"B lane0 second-suffix0 (bit3)"),
]
for enc,ref,lane,bit,desc in suffix_cases:
    encp=os.path.join(H,enc); refp=os.path.join(H,ref); rl=len(open(refp,"rb").read())
    forged=encp+f".suf_l{lane}b{bit}.bin"
    old,new=forge_flip(encp,lane,bit,forged)
    fret,ffull=decode_check(forged,rl,refp)
    print(f"{desc}: {old:#04x}->{new:#04x} ret={fret} full={ffull} {'ACCEPT-SAME(?)' if ffull else ('REJECT' if fret==0 else 'MISDECODE')}")
# pad flips above sum+1 (should accept — pad ignored)
pad_cases=[
    ("enc_single_D57.bin","in_single_D57.bin",0,7,"D57 pad bit7"),
    ("enc_single_D100.bin","in_single_D100.bin",0,7,"D100 pad bit7"),
    ("enc_single_D600.bin","in_single_D600.bin",0,7,"D600 pad bit7"),
    ("enc_multi_A_8xSb3.bin","in_multi_A_8xSb3.bin",0,7,"A lane0 pad7"),
]
for enc,ref,lane,bit,desc in pad_cases:
    encp=os.path.join(H,enc); refp=os.path.join(H,ref); rl=len(open(refp,"rb").read())
    forged=encp+f".pad_l{lane}b{bit}.bin"
    old,new=forge_flip(encp,lane,bit,forged)
    fret,ffull=decode_check(forged,rl,refp)
    print(f"{desc}: {old:#04x}->{new:#04x} ret={fret} full={ffull} {'ACCEPT-SAME' if ffull else ('REJECT' if fret==0 else 'MISDECODE')}")
