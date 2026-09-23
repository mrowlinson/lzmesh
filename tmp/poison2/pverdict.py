#!/usr/bin/env python3
"""poison2 verdict — condensed, cross-poison."""
import hashlib
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/poison2"
A=open(f"{D}/post_A5.bin","rb").read()
B=open(f"{D}/post_5A.bin","rb").read()
C=open(f"{D}/post_00.bin","rb").read()
def cls(i):
    a,b,c=A[i],B[i],C[i]
    if a==0xA5 and b==0x5A and c==0x00: return "U"
    if a==b==c: return "W"
    return "M"
# full tallies
from collections import Counter
ct=Counter(cls(i) for i in range(65536))
print(f"FULL-64K U={ct['U']} W={ct['W']} M={ct.get('M',0)}")
# ranges
def report(s,e,label):
    u=w=m=0; mex=[]
    for i in range(s,e+1):
        k=cls(i)
        if k=="U": u+=1
        elif k=="W": w+=1
        else: m+=1; mex.append(i)
    print(f"{label} [{s}..{e}] len={e-s+1}: U={u} W={w} M={m}")
    if mex[:12]:
        for i in mex[:12]:
            print(f"  M {i}: A5=0x{A[i]:02X} 5A=0x{B[i]:02X} 00=0x{C[i]:02X}")
    return u,w,m
report(0,11,"HEAD012")
report(0,19023,"EXTENT0-19023")
report(17452,18491,"V-GAP17452-18491")
report(17472,18511,"OWN-GAP17472-18511")
report(18492,19003,"V-TAIL18492-19003")
report(18512,19023,"OWN-TAIL18512-19023")
report(19024,20479,"MID19024-20479")
report(20480,65535,"HIGH20480-up")
report(10616,10623,"SMGAP10616-10623")
report(13278,13279,"SMGAP13278-13279")
report(13283,13311,"SMGAP13283-13311")
report(13713,13727,"SMGAP13713-13727")
report(16445,16447,"SMGAP16445-16447")
# head bytes cross-poison
print("\nHEAD [0..16] cross:")
for i in range(0,17):
    print(f" {i:5d}: A5=0x{A[i]:02X} 5A=0x{B[i]:02X} 00=0x{C[i]:02X} {cls(i)}")
# own gap head/mid/tail samples
print("\nOWN-GAP samples:")
for i in [17472,17473,17500,18000,18400,18510,18511,18512,18513]:
    print(f" {i}: A5=0x{A[i]:02X} 5A=0x{B[i]:02X} 00=0x{C[i]:02X} {cls(i)}")
# V-gap edge samples (shift check)
print("\nV-GAP edge samples (shift +20?):")
for i in [17451,17452,17471,17472,18491,18492,18511,18512]:
    print(f" {i}: A5=0x{A[i]:02X} 5A=0x{B[i]:02X} 00=0x{C[i]:02X} {cls(i)}")
# per-poison nchanged recompute condensed (no run dump for 00)
for k,pv in [("A5",0xA5),("5A",0x5A),("00",0x00)]:
    P={"A5":A,"5A":B,"00":C}[k]
    ch=[1 if b!=pv else 0 for b in P]
    n=sum(ch); lo=ch.index(1); hi=len(ch)-1-ch[::-1].index(1)
    # count runs without printing all
    nr=0; inrun=False
    for c in ch:
        if c and not inrun: nr+=1; inrun=True
        elif not c: inrun=False
    print(f"{k}: nchanged={n} extent=[{lo}..{hi}] nruns={nr}")
