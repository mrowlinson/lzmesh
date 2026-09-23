#!/usr/bin/env python3
# U1: D800 longer, random control, determinism
import subprocess,struct,random
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ucloser"
U=D+"/ucloser"
def run(a): return subprocess.run(a,capture_output=True,text=True).stdout.strip()
import sys
sys.path.insert(0,D)
# reuse build from u1_long via exec (avoid import side-effects? u1_long has top-level test loop, import would rerun. So copy minimal.)
from collections import defaultdict
def tripset(b):
  s=set()
  for i in range(len(b)-2): s.add(b[i:i+3])
  return s
def build_det(Dd,L):
  A=b"A"*100; P=bytes([0x50+(i%32) for i in range(L)]); forb={0x41}|set(P)
  ctx=A; seen=tripset(ctx); F0=bytearray()
  for k in range(10):
    for cand in range(0x100):
      if cand in forb: continue
      tail=(ctx+bytes(F0))[-2:]+bytes([cand]) if len(ctx+bytes(F0))>=2 else bytes([cand])
      if len(tail)==3 and tail in seen: continue
      F0.append(cand)
      if len(tail)==3: seen.add(tail)
      break
  ctx=A+bytes(F0)
  for i in range(len(P)):
    window=(ctx+P[:i+1])[-3:]
    if len(window)==3: seen.add(window)
  ctx1=ctx+P; F1len=Dd-L; F1=bytearray()
  for k in range(F1len):
    base=(k*41+11)%256
    for i in range(0x100):
      cand=(base+i)%0x100
      if cand in forb: continue
      tail=(ctx1+bytes(F1))[-2:]+bytes([cand])
      if len(tail)==3 and tail in seen: continue
      F1.append(cand)
      if len(tail)==3: seen.add(tail)
      break
  ctx2=ctx1+bytes(F1)
  need_ne=bytes(F1)[:1] if F1len>0 else P[:1]
  S=bytearray()
  for cand in range(0x100):
    if cand in forb or bytes([cand])==need_ne: continue
    tail=P[-2:]+bytes([cand]) if len(P)>=2 else (ctx2+P)[-2:]+bytes([cand])
    if len(tail)==3 and tail in seen: continue
    S.append(cand)
    if len(tail)==3: seen.add(tail)
    break
  for cand in range(0x100):
    if cand in forb: continue
    tail=(ctx2+P+bytes(S))[-2:]+bytes([cand])
    if len(tail)==3 and tail in seen: continue
    S.append(cand)
    if len(tail)==3: seen.add(tail)
    break
  return A+bytes(F0)+P+bytes(F1)+P+bytes(S)
def finfo(enc):
  ds=struct.unpack_from('<I',enc,1)[0]; fo=struct.unpack_from('<H',enc,7)[0]
  flags,tok_c,len_c,lit_c,dis_c=struct.unpack_from('<HHHHH',enc,fo)
  return tok_c,dis_c,flags
print("== D800 L9,10,12 ==")
for L in [9,10,12]:
  full=build_det(800,L)
  open(f"{D}/u1c.bin","wb").write(full)
  run([U,"enc",f"{D}/u1c.bin",f"{D}/u1c.enc","e05"])
  enc=open(f"{D}/u1c.enc","rb").read()
  tok,dis,fl=finfo(enc)
  print(f"D800 L{L} tok={tok} dis={dis} => {'TAKEN' if dis>=1 else 'NOT'}")
print("== random-filler control D1000 L6 (seeded) ==")
for seed in [1,2,3,4,5]:
  r=random.Random(seed)
  A=b"A"*100; P=bytes([0x50+i for i in range(6)])
  F0=bytes(r.randrange(256) for _ in range(10))
  F1=bytes(r.randrange(256) for _ in range(1000-6))
  S=bytes(r.randrange(256) for _ in range(2))
  full=A+F0+P+F1+P+S
  # count 3B extras (excluding AAA + P trips)
  d=defaultdict(list)
  for i in range(len(full)-2): d[full[i:i+3]].append(i)
  ptrips=set(P[i:i+3] for i in range(4))
  extras=sum(1 for tri,pl in d.items() if tri!=b"AAA" and tri not in ptrips and len(pl)>1)
  open(f"{D}/u1r.bin","wb").write(full)
  run([U,"enc",f"{D}/u1r.bin",f"{D}/u1r.enc","e05"])
  enc=open(f"{D}/u1r.enc","rb").read()
  tok,dis,fl=finfo(enc)
  # dump toks/dis if taken
  info=""
  if dis>=1:
    bo=struct.unpack_from('<H',enc,5)[0]; fo=struct.unpack_from('<H',enc,7)[0]
    ml,mT,mL,mD=fl&7,(fl>>3)&7,(fl>>6)&7,(fl>>9)&7
    lit_c=len_c=0
    _,tok_c,len_c,lit_c,dis_c=struct.unpack_from('<HHHHH',enc,fo)
    cur=9
    for mode,cnt,nm in [(ml,lit_c,"lit"),(mT,tok_c,"tok"),(mL,len_c,"len"),(mD,dis_c,"dis")]:
      if mode==0: b=enc[cur:cur+cnt]; cur+=cnt
      elif mode==1: b=enc[cur:cur+(1 if cnt>0 else 0)]; cur+=(1 if cnt>0 else 0)
      else: b=b""
      if nm in ("tok","dis"): info+=f" {nm}={b.hex()}"
  print(f"seed{seed} x3extras={extras} tok={tok} dis={dis}{info} => {'TAKEN' if dis>=1 else 'NOT'}")
print("== determinism 10 iters + xproc ==")
import hashlib
for (Dd,L) in [(12,6),(12,7),(1000,6),(1000,9),(1000,10)]:
  full=build_det(Dd,L)
  open(f"{D}/u1d.bin","wb").write(full)
  hs=set()
  for i in range(10):
    run([U,"enc",f"{D}/u1d.bin",f"{D}/u1d.enc","e05"])
    hs.add(hashlib.sha256(open(f"{D}/u1d.enc","rb").read()).hexdigest()[:16])
  print(f"D{Dd} L{L} 10iters distinct={len(hs)} {'DET' if len(hs)==1 else 'NONDET'}")
