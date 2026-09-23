#!/usr/bin/env python3
import struct,sys
def gen_c(target_d, n_total, out_path, di_pool=None):
    if di_pool is None:
        di_pool=[1000,2000,4000,8000,16000,32000,64000,128000,256000,512000]
    # build di list: one target + rest cycling pool (skip target if in pool? keep)
    dis=[]
    dis.append(target_d)
    for i in range(n_total-1):
        dis.append(di_pool[i % len(di_pool)])
    # patterns Pi distinct
    out=bytearray()
    for idx,di in enumerate(dis):
        if di<8: raise ValueError("di<8")
        # Pi: E0 E1 E2 E3 lo hi E6 E7, lo=idx&0xFF, hi=(idx>>8)&0xFF, ensure not CC/DD? idx<1000, lo/hi <4? Actually idx<200, lo<200, hi=0. Safe (never CC=204/DD=221 for lo? lo up to 199, safe. hi=0 safe.)
        lo=idx&0xFF; hi=(idx>>8)&0xFF
        # avoid 0xCC/0xDD in Pi to keep distinct from filler/tail? lo could be 0xCC if idx=204, but idx<200 safe. hi=0 safe.
        pi=bytes([0xE0,0xE1,0xE2,0xE3,lo,hi,0xE6,0xE7])
        out+=pi
        out+=bytes([0xCC])*(di-8)
        out+=pi
    out+=bytes([0xDD])*200
    open(out_path,'wb').write(out)
    print(f"GEN target={target_d} n={n_total} in={len(out)} out={out_path} dis[:5]={dis[:5]}")
    return out
if __name__=="__main__":
    # args: target_d n out
    gen_c(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3])
