#!/usr/bin/env python3
import subprocess,struct
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ucloser"
U=D+"/ucloser"
def run(a): return subprocess.run(a,capture_output=True,text=True).stdout.strip()
def dec(enc,inb,cap):
  open(f"{D}/u6b.enc","wb").write(enc); open(f"{D}/u6b.in","wb").write(inb)
  return run([U,"dec",f"{D}/u6b.enc",f"{D}/u6b.in",str(cap)])
def rawblk(b): return b"\x00"+struct.pack('<I',len(b))+b
# bad at pos0 with valid raw after + FF: 02 + raw(1B A) + FF. written=0.
a1blk=rawblk(b"A")
for tag in [0x02,0x80,0xfe]:
  enc=bytes([tag])+a1blk+b"\xff"
  print(f"bad0={tag:02x}+raw+FF cap0:{dec(enc,b'A',0)} cap1:{dec(enc,b'A',1)} cap8:{dec(enc,b'A',8)}")
# raw payload containing all 256 byte values (tags inside payload must NOT reject)
allb=bytes(range(256))
enc_all=rawblk(allb)+b"\xff"
print("all256 raw full cap256:",dec(enc_all,allb,256),"cap2000:",dec(enc_all,allb,2000))
# same but with bad tag after (prefix 256)
for tag in [0x02]:
  enc=rawblk(allb)+bytes([tag])+b"\xff"
  print(f"all256+bad cap256:{dec(enc,allb,256)} cap2000:{dec(enc,allb,2000)}")
