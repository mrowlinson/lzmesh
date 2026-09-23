#!/usr/bin/env python3
# TERM U5: trails >1B, valid blocks after END
import subprocess,os
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ucloser"
U=D+"/ucloser"
def run(a): return subprocess.run(a,capture_output=True,text=True).stdout.strip()
# base streams: a1 (raw 1B), run1000 (cmp 1blk), text450 (cmp 1blk), multi (rand4-500K 8blk from walk_multi)
bases=[]
for tag,infile,encfile in [("A1",f"{D}/w_a1.bin",f"{D}/w_a1.enc"),("R1K",f"{D}/w_run1000.bin",f"{D}/w_run1000.enc"),("TXT",f"{D}/w_text450.bin",f"{D}/w_text450.enc")]:
  # walk_verify used w_a1? actually w_a1? names: a1, run1000, text450
  pass
# fix names from walk_verify: w_a1.bin? walk_verify used w_a1? no: cases a1 -> w_a1.bin? code: f"w_{n}.bin" with n=a1 => w_a1.bin. yes.
def base(tag,n):
  ib=f"{D}/w_{n}.bin"; eb=f"{D}/w_{n}.enc"
  inb=open(ib,"rb").read(); enc=open(eb,"rb").read()
  return (tag,inb,enc,ib,eb)
bases=[base("A1","a1"),base("R1K","run1000"),base("TXT","text450")]
# multi: from walk_multi w_rand4-500K
try:
  bases.append(base("M8","rand4-500K"))
except: pass
def trial(btag,inb,enc,ib,trail,trailname):
  full=enc+trail
  open(f"{D}/u5.enc","wb").write(full)
  # caps: exact, huge
  exact=len(inb); huge=min(exact*4+1024,2000000) if exact else 1028
  if huge<exact+8: huge=exact+1024
  for cap in [exact,huge]:
    r=run([U,"dec",f"{D}/u5.enc",ib,str(cap)])
    print(f"{btag} trail={trailname} len={len(trail)} cap={cap} {r} fullen={len(full)}")
for btag,inb,enc,ib,eb in bases:
  print(f"== base {btag} inlen={len(inb)} enclen={len(enc)} ==")
  # 1B trails (replicate)
  for t,tn in [(b"\x00","00"),(b"\xff","FF"),(b"\x02","02")]:
    trial(btag,inb,enc,ib,t,tn)
  # multi-byte trails
  trial(btag,inb,enc,ib,b"\x00\x00","00x2")
  trial(btag,inb,enc,ib,b"\x00"*7,"00x7")
  trial(btag,inb,enc,ib,b"\x00"*8,"00x8")
  trial(btag,inb,enc,ib,b"\xAB"*100,"ABx100")
  trial(btag,inb,enc,ib,b"\x02\x03\x04\x05\xfe\x02\x11","badmix7")
  # valid raw block after END: raw 1B 'Z' = 00 01 00 00 00 5A + ff? need END after? Actually trail = valid block + FF (second stream)
  rawZ=b"\x00\x01\x00\x00\x00\x5a\xff"
  trial(btag,inb,enc,ib,rawZ,"rawZ+FF")
  # valid raw block without END (dangling block, no terminator)
  rawZnoFF=b"\x00\x01\x00\x00\x00\x5a"
  trial(btag,inb,enc,ib,rawZnoFF,"rawZ-noFF")
  # second full stream (A1 full) after END
  a1full=open(f"{D}/w_a1.enc","rb").read()
  trial(btag,inb,enc,ib,a1full,"A1full-after")
  # truncated compressed header after END
  trial(btag,inb,enc,ib,b"\x01\x02","01-trunc2")
  # 1KB zeros
  trial(btag,inb,enc,ib,b"\x00"*1024,"00x1024")
