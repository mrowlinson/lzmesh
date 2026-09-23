#!/usr/bin/env python3
# U1 random hunt 50 seeds D1000 L6
import subprocess,struct,random
from collections import defaultdict
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ucloser"
U=D+"/ucloser"
def run(a): return subprocess.run(a,capture_output=True,text=True).stdout.strip()
hits=0
for seed in range(1,51):
  r=random.Random(1000+seed)
  A=b"A"*100; P=bytes([0x50+i for i in range(6)])
  F0=bytes(r.randrange(256) for _ in range(10))
  F1=bytes(r.randrange(256) for _ in range(994))
  S=bytes(r.randrange(256) for _ in range(2))
  full=A+F0+P+F1+P+S
  open(f"{D}/u1h.bin","wb").write(full)
  run([U,"enc",f"{D}/u1h.bin",f"{D}/u1h.enc","e05"])
  enc=open(f"{D}/u1h.enc","rb").read()
  fo=struct.unpack_from('<H',enc,7)[0]
  flags,tok_c,len_c,lit_c,dis_c=struct.unpack_from('<HHHHH',enc,fo)
  if dis_c>=1:
    hits+=1
    # dump toks/dis
    bo=struct.unpack_from('<H',enc,5)[0]
    ml,mT,mL,mD=flags&7,(flags>>3)&7,(flags>>6)&7,(flags>>9)&7
    cur=9
    for mode,cnt,nm in [(ml,lit_c,"lit"),(mT,tok_c,"tok"),(mL,len_c,"len"),(mD,dis_c,"dis")]:
      if mode==0: b=enc[cur:cur+cnt]; cur+=cnt
      elif mode==1: b=enc[cur:cur+(1 if cnt>0 else 0)]; cur+=(1 if cnt>0 else 0)
      else: b=b""
      if nm in ("tok","dis"): print(f"seed{seed} HIT tok={tok_c} dis={dis_c} {nm}={b.hex()} flags=0x{flags:04x}")
print(f"hunt done hits={hits}/50")
