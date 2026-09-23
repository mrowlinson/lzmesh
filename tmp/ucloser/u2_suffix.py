#!/usr/bin/env python3
# U2 suffix brute-force: lanes fully, try offsets widths 4 vs 3
import struct
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ucloser"
enc=open(f"{D}/u2_35b.enc","rb").read()
# parse first block (single)
ds=struct.unpack_from('<I',enc,1)[0]; bo=struct.unpack_from('<H',enc,5)[0]; fo=struct.unpack_from('<H',enc,7)[0]
rs=fo-bo; last=enc[fo-1]; ib=last>>3; isize=max(4,(7*ib+12)//8); psize=rs-isize
print(f"bo={bo} fo={fo} rs={rs} ib={ib} isz={isize} psz={psize}")
idxbase=bo+psize
lens=[]
for i in range(7):
  bit=i*ib; byte=bit//8; sh=bit%8
  v=struct.unpack_from('<I',enc,idxbase+byte)[0]
  f=(v>>sh)&((1<<ib)-1)
  lens.append(f)
lens.append(psize-sum(lens))
print(f"lanes={lens} sum={sum(lens)}")
lanebytes=[]
off=bo
for i,l in enumerate(lens):
  lanebytes.append(enc[off:off+l]); off+=l
  print(f"lane{i} len={l} hex={enc[off-l:off].hex(' ')}")
# expected Ds per lane (35 suffixes, D cycle 57,65,73,81,89)
Ds=[57,65,73,81,89]*7
# lane j gets i=j, j+8, j+16, ... <35
def bits_of(b):  # LSB-first bit list
  out=[]
  for byte in b:
    for k in range(8): out.append((byte>>k)&1)
  return out
for j in range(8):
  idxs=[i for i in range(35) if i%8==j]
  exp=[Ds[i] for i in idxs]
  lb=lanebytes[j]; bl=bits_of(lb)
  n=len(idxs)
  print(f"== lane{j} n={n} exp={exp} totalbits={len(bl)} ==")
  # try width4 (s+1)
  hits4=[]
  for offb in range(len(bl)-n*4+1):
    ok=True
    for k in range(n):
      v=bl[offb+k*4]+(bl[offb+k*4+1]<<1)+(bl[offb+k*4+2]<<2)+(bl[offb+k*4+3]<<3)
      suf=v&0x7; lead=v>>3
      if lead!=1: ok=False; break
      dist=57+8*suf
      if dist!=exp[k]: ok=False; break
    if ok: hits4.append(offb)
  # width3 (s)
  hits3=[]
  for offb in range(len(bl)-n*3+1):
    ok=True
    for k in range(n):
      suf=bl[offb+k*3]+(bl[offb+k*3+1]<<1)+(bl[offb+k*3+2]<<2)
      dist=57+8*suf
      if dist!=exp[k]: ok=False; break
    if ok: hits3.append(offb)
  print(f"  width4 hits={hits4} width3 hits={hits3}")
