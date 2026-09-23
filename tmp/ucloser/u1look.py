#!/usr/bin/env python3
# U1 look-ahead isolate: tok/len large (C8-C12 pass, lanes insufficient)
import subprocess,struct
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ucloser"
U=D+"/ucloser"
def run(a): return subprocess.run(a,capture_output=True,text=True).stdout.strip()
def dec(enc,inb,cap):
  open(f"{D}/u1w.enc","wb").write(enc); open(f"{D}/u1w.in","wb").write(inb)
  return run([U,"dec",f"{D}/u1w.enc",f"{D}/u1w.in",str(cap)])
base=open(f"{D}/u2_35b.enc","rb").read(); inb=open(f"{D}/u2_35b.bin","rb").read()
# fo=2081. footer at 2081: flags, tok35, len35, lit2021, dis35.
for name,off,val in [("tok1000",2081+2,1000),("len1000",2081+4,1000),("lit5000",2081+6,5000)]:
  m=bytearray(base); struct.pack_into('<H',m,off,val)
  # lit5000>ds2581 fails C11 (validation). tok1000/len1000 pass C8-C12 (1000<=2581).
  print(f"{name} cap2581: {dec(bytes(m),inb,2581)} huge: {dec(bytes(m),inb,10000)}")
