#!/usr/bin/env python3
"""Brute-force mixed lanes: find suffix offset, check +1 bit."""
from parse import walk, parse_comp, lane_bits_le, suffix_of_d

def bits_of_seq(seq):
    """seq list of (sb,val) -> bit list LSB-first (val low sb bits)."""
    bits=[]
    for sb,val in seq:
        for k in range(sb):
            bits.append((val>>k)&1)
    return bits

def find_offsets(lane_bits, exp_bits):
    """Return all off where lane_bits[off:off+len(exp)]==exp."""
    n=len(exp_bits); out=[]
    for off in range(len(lane_bits)-n+1):
        if lane_bits[off:off+n]==exp_bits:
            out.append(off)
    return out

# planted Ds per multi (in order)
planted={
    "enc_multi_C_16xSb3.bin": [57,65,73,81,89,97,105,113]*2,
    "enc_multi_D_var8.bin": [25,57,100,200,600,1000,2000,113],
    "enc_multi_G_8xSb3_4xSb5.bin": [57,65,73,81,89,97,105,113,249,300,400,500],
    # F has extra 0x33 at idx7 (unknown D); use observed order with None for unknown
    "enc_multi_F_12xSb4.bin": [121,133,145,157,169,181,193,None,205,217,229,241,248],
}
import os
H=os.path.dirname(os.path.abspath(__file__))
for enc, Ds in planted.items():
    print(f"\n=== {enc} ===")
    src=open(os.path.join(H,enc),"rb").read()
    blocks,_,ok,_=walk(src); b=[x for x in blocks if x["tag"]==1][0]
    c=parse_comp(src,b)
    ll=c["lane_lens"]; lps=c["lane_payloads"]
    N=len(Ds)
    # build per-lane seqs (skip lanes with None)
    for j in range(8):
        idxs=[i for i in range(N) if i%8==j]
        if any(Ds[i] is None for i in idxs):
            print(f" lane{j}: contains unknown D, skip"); continue
        seq=[]
        for i in idxs:
            sb,low,suf,sym=suffix_of_d(Ds[i])
            seq.append((sb,suf))
        ssum=sum(sb for sb,_ in seq)
        exp=bits_of_seq(seq)
        lb=lane_bits_le(lps[j])
        offs=find_offsets(lb,exp)
        print(f" lane{j} k={len(seq)} sum={ssum} seq={seq} lane_len={ll[j]}B ({len(lb)}b) hits={len(offs)} offs={offs[:10]}")
        for off in offs[:3]:
            # bit after + pad
            after=lb[off+ssum] if off+ssum < len(lb) else "oob"
            pad=lb[off+ssum+1:off+ssum+9] if off+ssum+1 < len(lb) else []
            print(f"   off{off}: bit@{ssum}={after} next8={pad} tail0={lb[off+ssum:off+ssum+8]}")
