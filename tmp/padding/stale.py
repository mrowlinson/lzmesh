#!/usr/bin/env python3
# stale test: NZ dc0 non-first pad vs prev block same offset. own code.
import os
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/padding"
def u32le(b,o): return b[o]|(b[o+1]<<8)|(b[o+2]<<16)|(b[o+3]<<24)
def u16le(b,o): return b[o]|(b[o+1]<<8)
def comps(enc):
    pos=0; n=len(enc); out=[]
    while pos<n:
        tag=enc[pos]
        if tag==0xFF: break
        elif tag==0x00:
            ds=u32le(enc,pos+1); pos+=5+ds
        elif tag==0x01:
            ds=u32le(enc,pos+1); bo=u16le(enc,pos+5); fo=u16le(enc,pos+7)
            out.append((pos,ds,bo,fo)); pos+=fo+10
        else: break
    return out
def lanes(enc,bpos,bo,fo):
    rs=fo-bo
    if rs<=0: return None
    fb=enc[bpos+fo-1]; ib=fb>>3
    idx=max(4,(7*ib+12)//8); pay=rs-idx
    if rs<=idx: return None
    idx_off=bpos+bo+pay
    L=[]
    for i in range(7):
        boff=i*ib; byte_off=boff//8; bit_in=boff%8
        v=u32le(enc,idx_off+byte_off); L.append((v>>bit_in)&((1<<ib)-1))
    s=sum(L); l7=pay-s
    if s>pay or l7<0: return None
    L.append(l7)
    starts=[]; acc=0
    for i in range(8): starts.append(acc); acc+=L[i]
    return (ib,idx,pay,L,starts)
# 4 non-first NZ dc0
targets=[
    ("vec_20_rndA128_SE05.enc",14397,0),
    ("vec_20_rndA128_SE05.enc",43131,0),
    ("vec_35_mix90kE_SE05.enc",41269,4),
    ("vec_39_selTx_E00_SE00.enc",26606,5),
]
for fn,bpos,lane in targets:
    enc=open(D+"/"+fn,"rb").read()
    cs=comps(enc)
    # find idx of bpos
    idx=[i for i,(p,_,_,_) in enumerate(cs) if p==bpos][0]
    assert idx>0, "not non-first"
    prev=cs[idx-1]; cur=cs[idx]
    _,_,cbo,cfo=cur; _,_,pbo,pfo=prev
    cli=lanes(enc,bpos,cbo,cfo)
    plipos,_,_,_=prev
    pli=lanes(enc,plipos,pbo,pfo)
    print(f"{fn} blk@{bpos} lane{lane} cur_len={cli[3][lane]} prev_len={pli[3][lane]}")
    # cur final byte offset within lane (0-indexed)
    cur_off_in_lane=cli[3][lane]-1
    # prev byte at same lane+offset (if prev lane long enough)
    if cur_off_in_lane < pli[3][lane]:
        cur_abs=bpos+cbo+cli[4][lane]+cur_off_in_lane
        prev_abs=plipos+pbo+pli[4][lane]+cur_off_in_lane
        print(f"  cur_abs={cur_abs} val={enc[cur_abs]:02x} prev_abs={prev_abs} val={enc[prev_abs]:02x} match={enc[cur_abs]==enc[prev_abs]}")
        # also show surrounding bytes
        print(f"  cur_lane_bytes around final: {enc[cur_abs-4:cur_abs+1].hex(' ') if cur_abs>=4 else ''}")
        print(f"  prev_lane_bytes same off: {enc[prev_abs-4:prev_abs+1].hex(' ') if prev_abs>=4 else ''}")
    else:
        print(f"  prev lane too short ({pli[3][lane]} <= {cur_off_in_lane}), cannot be stale from same offset (would be beyond prev len)")
        # check prev final? or initial garbage?
    # also check: cur final byte pad bits vs prev byte's bits? pad bits1-7 vs prev bits1-7?
    # for k=1, pad bits1-7 should equal prev bits1-7 if stale (since data bit0 overwritten, pad retained)
    # cur final orig C0/C1, k=1, data bit0 = orig&1, pad=orig>>1
    # prev byte at same offset: prev_data? prev byte fully used? If prev lane longer, prev byte at same offset is middle (fully used data, all 8 bits data). Current writer overwrites bit0 (data) but leaves bits1-7 (pad) as stale prev data bits1-7. So pad should equal prev>>1 (prev bits1-7). Check.
    if cur_off_in_lane < pli[3][lane]:
        cur_val=enc[cur_abs]; prev_val=enc[prev_abs]
        # k=1 for all 4? vec20 lane0 k=1, vec35 lane4 k=1, vec39 lane5 k=1. Yes all k=1.
        print(f"  cur pad (>>1)={cur_val>>1:02x} prev>>1={prev_val>>1:02x} match={cur_val>>1==prev_val>>1} ; cur bit0={cur_val&1} prev bit0={prev_val&1}")
print("done")
