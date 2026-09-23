#!/usr/bin/env python3
# TERM U4: empty-ff cap0 + surrounding
import subprocess
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ucloser"
U=D+"/ucloser"
def run(a): return subprocess.run(a,capture_output=True,text=True).stdout.strip()
def dec(encbytes,inbytes,cap,tag):
  open(f"{D}/u4.enc","wb").write(encbytes)
  open(f"{D}/u4.in","wb").write(inbytes)
  print(tag, run([U,"dec",f"{D}/u4.enc",f"{D}/u4.in",str(cap)]))
# e0 from walk: ff
ff=b"\xff"
empty=b""
print("== U4 empty-ff ==")
for cap in [0,1,2,10,1028]:
  dec(ff,empty,cap,f"ff cap{cap}:")
print("== U4 empty-src (0B cut) ==")
for cap in [0,1,2]:
  dec(empty,empty,cap,f"empty-src cap{cap}:")
print("== U4 ff vs bad-tag cap0 contrast ==")
for enc in [b"\x00",b"\x02",b"\xfe",b"\x01",b"\x00\x01"]:
  dec(enc,empty,0,f"enc={enc.hex()} cap0:")
  dec(enc,empty,1,f"enc={enc.hex()} cap1:")
print("== U4 non-empty cap0 contrast ==")
open(f"{D}/u4a.bin","wb").write(b"A")
run([U,"enc",f"{D}/u4a.bin",f"{D}/u4a.enc","e05"])
import os
print("a1 enc",open(f"{D}/u4a.enc","rb").read().hex(' '))
for cap in [0,1,2]:
  print(f"a1-full cap{cap}:",run([U,"dec",f"{D}/u4a.enc",f"{D}/u4a.bin",str(cap)]))
# ff + trailing with empty input (trail ignored? written 0)
for trail in [b"\x00",b"\x00\x01\x02",b"HELLO123"]:
  dec(ff+trail,empty,0,f"ff+{trail.hex()} cap0:")
  dec(ff+trail,empty,5,f"ff+{trail.hex()} cap5:")
