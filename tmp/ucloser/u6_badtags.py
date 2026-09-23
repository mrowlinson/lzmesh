#!/usr/bin/env python3
# TERM U6: bad-tag shapes
import subprocess,struct
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ucloser"
U=D+"/ucloser"
def run(a): return subprocess.run(a,capture_output=True,text=True).stdout.strip()
def dec(enc,inb,cap):
  open(f"{D}/u6.enc","wb").write(enc); open(f"{D}/u6.in","wb").write(inb)
  return run([U,"dec",f"{D}/u6.enc",f"{D}/u6.in",str(cap)])
print("== U6a single bad+FF at pos0 (all 02-FE) ==")
# input empty? bad+FF has no valid blocks, decodable prefix 0. Use empty in for mlen baseline.
# But also need inlen for cap choices: use empty (0) + caps 0,1,8
fails=[]
for tag in range(0x02,0xFF):
  enc=bytes([tag])+b"\xff"
  r0=dec(enc,b"",0); r1=dec(enc,b"",1)
  # expect ret0 mlen0 both
  if "ret=0" not in r0 or "mlen=0" not in r0 or "ret=0" not in r1:
    fails.append((tag,r0,r1))
print(f"U6a 253 tags bad+FF cap0/1: fails={len(fails)}")
for f in fails[:10]: print(f)
if not fails: print("U6a ALL 253 tags reject ret0 mlen0 cap0+cap1 [MEASURED]")
print("== U6b single bad alone (no END) sample ==")
for tag in [0x02,0x03,0x7f,0x80,0xfe]:
  print(f"tag {tag:02x} alone cap0:{dec(bytes([tag]),b'',0)} cap1:{dec(bytes([tag]),b'',1)}")
print("== U6c valid-raw prefix + bad + FF ==")
# A1 raw block 6B + bad + FF. in=A (1B). prefix=1.
a1enc=open(f"{D}/w_a1.enc","rb").read()  # 00 01..41 ff
a1in=open(f"{D}/w_a1.bin","rb").read()
blk=a1enc[:-1]  # strip END
for tag in [0x02,0x03,0x7f,0xfe]:
  enc=blk+bytes([tag])+b"\xff"
  for cap in [0,1,2,1028]:
    print(f"raw1+{tag:02x}+FF cap{cap}: {dec(enc,a1in,cap)}")
print("== U6d 3-raw craft, bad at block1 tag ==")
# craft 3 raw: 100 H + 200 W + 50 V (own bytes, deterministic)
def rawblk(b): return b"\x00"+struct.pack('<I',len(b))+b
b0=b"H"*100; b1=b"W"*200; b2=b"V"*50
in3=b0+b1+b2
full3=rawblk(b0)+rawblk(b1)+rawblk(b2)+b"\xff"
print("craft3 full:",dec(full3,in3,350),dec(full3,in3,2000))
# bad at b1 tag (pos = 5+100=105)
for tag in [0x02,0xfe]:
  bad=rawblk(b0)+bytes([tag])+rawblk(b1)[1:]+rawblk(b2)+b"\xff"
  for cap in [100,350,2000,50]:
    print(f"craft3 bad1={tag:02x} cap{cap}: {dec(bad,in3,cap)}")
print("== U6e 3-raw craft, bad at block2 tag ==")
for tag in [0x02]:
  bad=rawblk(b0)+rawblk(b1)+bytes([tag])+rawblk(b2)[1:]+b"\xff"
  for cap in [300,350,2000,100]:
    print(f"craft3 bad2 cap{cap}: {dec(bad,in3,cap)}")
print("== U6f multi-cmp M8, bad at block1 tag ==")
m8in=open(f"{D}/w_rand4-500K.bin","rb").read(); m8enc=open(f"{D}/w_rand4-500K.enc","rb").read()
# parse block0 end via walk: from earlier, b0 tot=5429 (but recompute via py)
pos=0; ends=[]
while True:
  t=m8enc[pos]
  if t==0xFF: break
  elif t==0x00: ds=struct.unpack_from('<I',m8enc,pos+1)[0]; pos+=5+ds; ends.append(pos)
  elif t==0x01: fo=struct.unpack_from('<H',m8enc,pos+7)[0]; pos+=fo+10; ends.append(pos)
  else: break
print(f"M8 block ends: {ends[:3]}... total {len(ends)}")
# bad at block1 tag (pos=ends[0])
b0end=ends[0]
# prefix decodable: block0 complete, but trailing? block0 is complete compressed, needs following byte (C7). Following byte exists (bad tag byte), so block0 decodable? But bad tag causes reject after? Need measurement.
for tag in [0x02,0xfe]:
  bad=m8enc[:b0end]+bytes([tag])+m8enc[b0end+1:]
  # caps: prefix0=sum block0 ds? need ds block0: parse
  ds0=struct.unpack_from('<I',m8enc,1)[0]
  for cap in [ds0,500000,2000000,1000]:
    print(f"M8 bad1={tag:02x} cap{cap}: {dec(bad,m8in,cap)}")
print("== U6g bad after END already covered U5 (ignore) confirm 1 ==")
print("A1+02-trail cap1:",dec(a1enc+b"\x02",a1in,1))
