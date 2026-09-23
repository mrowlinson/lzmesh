#!/usr/bin/env python3
"""true layout from cross-poison W mask; single-byte gap verdict; head u32s."""
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/poison2"
import struct
A=open(f"{D}/post_A5.bin","rb").read()
B=open(f"{D}/post_5A.bin","rb").read()
C=open(f"{D}/post_00.bin","rb").read()
W=[1 if (A[i]==B[i]==C[i]) else 0 for i in range(65536)]
U=[1 if (A[i]==0xA5 and B[i]==0x5A and C[i]==0x00) else 0 for i in range(65536)]
M=[1 if not W[i] and not U[i] else 0 for i in range(65536)]
print(f"W={sum(W)} U={sum(U)} M={sum(M)}")
# W runs (true written)
def runs(mask):
    out=[]; i=0
    while i<65536:
        if mask[i]:
            j=i
            while j<65536 and mask[j]: j+=1
            out.append((i,j-1,j-i)); i=j
        else: i+=1
    return out
wr=runs(W)
print(f"true-W nruns={len(wr)} extent=[{wr[0][0]}..{wr[-1][1]}]")
for s,e,l in wr: print(f"  W [{s}..{e}] len={l}")
ur=runs(U)
# gaps = U runs inside W extent
lo,hi=wr[0][0],wr[-1][1]
gaps=[r for r in ur if r[0]>=lo and r[1]<=hi]
print(f"true-U gaps inside extent: n={len(gaps)}")
for s,e,l in gaps: print(f"  U [{s}..{e}] len={l}")
# single-byte A5 gaps: check W const value
A5gaps=[1244,1260,5300,7008,7092,9388,9952,18933]
print("\nA5 single-byte gaps (expect W const=0xA5 = written-A5):")
for i in A5gaps:
    print(f" {i}: A5=0x{A[i]:02X} 5A=0x{B[i]:02X} 00=0x{C[i]:02X} W={W[i]} U={U[i]}")
print("\n5A single-byte gaps (expect W const=0x5A = written-5A):")
B5gaps=[504,888,2380,3568,4536,4592,5280,5960,5988,8044,8372,8496,9148,18858]
for i in B5gaps:
    print(f" {i}: A5=0x{A[i]:02X} 5A=0x{B[i]:02X} 00=0x{C[i]:02X} W={W[i]} U={U[i]}")
# head u32s
print("\nhead u32le [0..32):")
for k in range(8):
    v=struct.unpack_from('<I',A,k*4)[0]
    v2=struct.unpack_from('<I',B,k*4)[0]
    v3=struct.unpack_from('<I',C,k*4)[0]
    print(f" u32[{k}] off={k*4}: A5={v} 5A={v2} 00={v3}")
# tail samples: own tail [18512..19023] first 32 + perms/ramp check
print("\ntail [18512..18544]:", A[18512:18544].hex())
print("tail [18791..18820] (V perm len-13 @18791+20=18811?):", A[18811:18811+32].hex() if 18811+32<65536 else "oob")
print("tail [18812..18836] (V 0..23 @18812+20=18832?):", A[18832:18832+32].hex())
print("tail [18934..19023] last 90:", A[18934:19024].hex()[:120])
# V-tail perm locations shifted? check 0..23 perm
for base in [18812,18832]:
    seg=list(A[base:base+24])
    print(f"perm? @{base}: {seg}")
