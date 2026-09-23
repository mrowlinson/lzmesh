#!/usr/bin/env python3
# TERM U2 RC-splice reproduce + chain support
import subprocess,struct
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ucloser"
U=D+"/ucloser"
def run(a): return subprocess.run(a,capture_output=True,text=True).stdout.strip()
def dec(enc,inb,cap):
  open(f"{D}/u2t.enc","wb").write(enc); open(f"{D}/u2t.in","wb").write(inb)
  return run([U,"dec",f"{D}/u2t.enc",f"{D}/u2t.in",str(cap)])
# B1K analog: run1000 (inlen1000 encl27 1cmp). Raw H*100.
r1k_in=open(f"{D}/w_run1000.bin","rb").read(); r1k_enc=open(f"{D}/w_run1000.enc","rb").read()
raw100=b"H"*100
rawblk=b"\x00"+struct.pack('<I',100)+raw100
# RC: raw100 + r1k block (strip END? r1k_enc ends with FF. RC full = rawblk + r1k_block + FF, where r1k_block = r1k_enc without END (26B).
r1k_blk=r1k_enc[:-1]
rc_full=rawblk+r1k_blk+b"\xff"
rc_in=raw100+r1k_in
print(f"RC full len={len(rc_full)} inlen={len(rc_in)}")
for cap in [1100,5000,100,50]:
  print(f"RC cap{cap}: {dec(rc_full,rc_in,cap)}")
# CR (control): r1k block + raw + FF (should decode? Prior R4 CR-splice full→1010 Y. Our CR: r1k_blk + rawblk(Z*10?) Use Z*10.
raw10=b"Z"*10; raw10blk=b"\x00"+struct.pack('<I',10)+raw10
cr_full=r1k_blk+raw10blk+b"\xff"
cr_in=r1k_in+raw10
print(f"CR full len={len(cr_full)} inlen={len(cr_in)}")
for cap in [1010,5000]:
  print(f"CR cap{cap}: {dec(cr_full,cr_in,cap)}")
# dump r1k block (lit1? first-byte?)
print("--- r1k dump ---")
import sys
sys.path.insert(0,D)
# use dump.py via subprocess (avoid import)
print(run(["python3",f"{D}/dump.py",f"{D}/w_run1000.enc"]))
