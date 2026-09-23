#!/usr/bin/env python3
# U1 long L at D1000 + mid-D scan. Own deterministic builder (copy of u1_build logic).
import subprocess,struct
from collections import defaultdict
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ucloser"
U=D+"/ucloser"
def run(a): return subprocess.run(a,capture_output=True,text=True).stdout.strip()
def tripset(b):
  s=set()
  for i in range(len(b)-2): s.add(b[i:i+3])
  return s
def build(Dd,L):
  A=b"A"*100
  P=bytes([0x50+(i%32) for i in range(L)])  # for L>32 wrap? L<=20 here, no wrap
  forb={0x41}|set(P)
  ctx=A; seen=tripset(ctx)
  F0=bytearray()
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
  ctx1=ctx+P
  F1len=Dd-L
  F1=bytearray()
  for k in range(F1len):
    base=(k*41+11)%256; placed=False
    for i in range(0x100):
      cand=(base+i)%0x100
      if cand in forb: continue
      tail=(ctx1+bytes(F1))[-2:]+bytes([cand])
      if len(tail)==3 and tail in seen: continue
      F1.append(cand)
      if len(tail)==3: seen.add(tail)
      placed=True; break
    if not placed: raise Exception(f"F1 stuck {k}/{F1len}")
  if F1len>0 and F0[-1]==F1[-1]:
    lasttrip=(ctx1+bytes(F1))[-3:]; seen.discard(lasttrip); F1=F1[:-1]
    for cand in range(0x100):
      if cand in forb or cand==F0[-1]: continue
      tail=(ctx1+bytes(F1))[-2:]+bytes([cand])
      if len(tail)==3 and tail in seen: continue
      F1.append(cand)
      if len(tail)==3: seen.add(tail)
      break
  ctx2=ctx1+bytes(F1)
  need_ne=bytes(F1)[:1] if F1len>0 else P[:1]
  S=bytearray()
  for cand in range(0x100):
    if cand in forb: continue
    if bytes([cand])==need_ne: continue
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
  full=A+bytes(F0)+P+bytes(F1)+P+bytes(S)
  n=len(full)
  d=defaultdict(list)
  for i in range(n-2): d[full[i:i+3]].append(i)
  extras=[]
  ptrips=set(P[i:i+3] for i in range(len(P)-2)) if len(P)>=3 else set()
  for tri,poslist in d.items():
    if tri==b"AAA":
      bad=[p for p in poslist if p>97]
      if bad: extras.append((tri,poslist))
    elif tri in ptrips:
      if len(poslist)!=2: extras.append((tri,poslist))
    else:
      if len(poslist)>1: extras.append((tri,poslist))
  b_after_first=bytes(F1)[:1] if F1len>0 else P[:1]
  cap_ok=(b_after_first!=bytes(S)[:1]) and (bytes(F0)[-1:]!=(bytes(F1)[-1:] if F1len>0 else P[-1:]))
  return full,cap_ok,extras
def test(Dd,L):
  full,cap_ok,extras=build(Dd,L)
  ib=f"{D}/u1b_D{Dd}L{L}.bin"; eb=f"{D}/u1b_D{Dd}L{L}.enc"
  open(ib,"wb").write(full)
  run([U,"enc",ib,eb,"e05"])
  enc=open(eb,"rb").read()
  ds=struct.unpack_from('<I',enc,1)[0]; bo=struct.unpack_from('<H',enc,5)[0]; fo=struct.unpack_from('<H',enc,7)[0]
  flags,tok_c,len_c,lit_c,dis_c=struct.unpack_from('<HHHHH',enc,fo)
  # toks/dis hex
  cur=9; ml,mT,mL,mD=flags&7,(flags>>3)&7,(flags>>6)&7,(flags>>9)&7
  out={}
  for mode,cnt,nm in [(ml,lit_c,"lit"),(mT,tok_c,"tok"),(mL,len_c,"len"),(mD,dis_c,"dis")]:
    if mode==0: b=enc[cur:cur+cnt]; cur+=cnt
    elif mode==1: b=enc[cur:cur+(1 if cnt>0 else 0)]; cur+=(1 if cnt>0 else 0)
    else: b=b""
    out[nm]=b.hex()
  taken="TAKEN" if dis_c>=1 else "NOT"
  print(f"D{Dd} L{L} n={len(full)} cap={cap_ok} x3={len(extras)} tok={tok_c} dis={dis_c} lit={lit_c} tokhex={out['tok']} dishex={out['dis']} => {taken}")
for L in [7,8,9,10,12,16,20]:
  test(1000,L)
for Dd in [300,400,600,800]:
  for L in [7,8]:
    test(Dd,L)
