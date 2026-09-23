#!/usr/bin/env python3
"""Filter brute hits: true off has leading1+zeros to end (non-8) or zeros to end (sum8)."""
from parse import walk, parse_comp, lane_bits_le, suffix_of_d
def bits_of_seq(seq):
    b=[]
    for sb,v in seq:
        for k in range(sb): b.append((v>>k)&1)
    return b
def find(src_bits, exp):
    n=len(exp); return [o for o in range(len(src_bits)-n+1) if src_bits[o:o+n]==exp]
planted={
    "enc_multi_C_16xSb3.bin": [57,65,73,81,89,97,105,113]*2,
    "enc_multi_D_var8.bin": [25,57,100,200,600,1000,2000,113],
    "enc_multi_G_8xSb3_4xSb5.bin": [57,65,73,81,89,97,105,113,249,300,400,500],
    "enc_multi_F_12xSb4.bin": [121,133,145,157,169,181,193,None,205,217,229,241,248],
}
import os
H=os.path.dirname(os.path.abspath(__file__))
for enc,Ds in planted.items():
    print(f"\n=== {enc} ===")
    src=open(os.path.join(H,enc),"rb").read()
    blocks,_,_,_=walk(src); b=[x for x in blocks if x["tag"]==1][0]
    c=parse_comp(src,b); ll=c["lane_lens"]; lps=c["lane_payloads"]
    N=len(Ds)
    for j in range(8):
        idxs=[i for i in range(N) if i%8==j]
        if any(Ds[i] is None for i in idxs):
            print(f" lane{j}: unknown, skip"); continue
        seq=[(lambda sb,lo,sf,sy:(sb,sf))(*suffix_of_d(Ds[i])) for i in idxs]
        ssum=sum(s for s,_ in seq); exp=bits_of_seq(seq)
        lb=lane_bits_le(lps[j]); hits=find(lb,exp)
        # filter true: (non-8: bit=1 + rest0) or (sum8: rest0 all? bit may be 0 (no leading) + rest0)
        cands=[]
        for off in hits:
            tail=lb[off+ssum:]
            if ssum%8==0 and ssum>0:
                # sum8: expect no leading? tail all 0 (pad, no 1)? Or tail[0]=1 (leading)? Check both
                if all(x==0 for x in tail):
                    cands.append((off,"zeros-no-leading"))
                elif tail and tail[0]==1 and all(x==0 for x in tail[1:]):
                    cands.append((off,"leading1+zeros"))
            else:
                if tail and tail[0]==1 and all(x==0 for x in tail[1:]):
                    cands.append((off,"leading1+zeros"))
        print(f" lane{j} sum={ssum} hits={len(hits)} cands={cands}")
