#!/usr/bin/env python3
# U5 level sweep 0xE00/01/05/09 threshold D12 L5..10 + D8/40 spot
import subprocess,struct
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ucloser"
U=D+"/ucloser"
def run(a): return subprocess.run(a,capture_output=True,text=True).stdout.strip()
for sel in ["e00","e01","e05","e09"]:
  print(f"== sel 0x{sel.upper()} ==")
  for L in [5,6,7,8,9,10]:
    ib=f"{D}/u1_D12L{L}.bin" if L<=8 else None
    # need L9,10 D12? Build quickly via u1_long build? Use existing? u1_D12L5..8 exist. L9,10 missing. Build via inline? For sweep, L5..8 suffices for threshold 7 (6→7). L9,10 to confirm TAKEN persists (not needed for min). Skip L9,10 (assume TAKEN if L8 TAKEN? Could be threshold higher at some level (e.g., min9: L8 NOT, L9 TAKEN). Need L9,10 to detect min9. Build L9,10 D12 via quick builder (copy from u1_long? Use python -c with u1_long build? u1_long has top-level test loop (runs on import). Import would rerun (harmless). Let's just build L9,10 via subprocess calling u1_long? u1_long tests D1000+mid-D, not D12 L9,10. Write minimal builder here (copy).
    pass
# minimal builder for D12 L9,10 (copy logic, 4-value? No, use u1_build logic with spread, forb A+P, x3=0)
from collections import defaultdict
def build(Dd,L):
  A=b"A"*100; P=bytes([0x50+i for i in range(L)]); forb={0x41}|set(P)
  import subprocess
  def tripset(b):
    s=set()
    for i in range(len(b)-2): s.add(b[i:i+3])
    return s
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
    w=(ctx+P[:i+1])[-3:]
    if len(w)==3: seen.add(w)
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
for L in [9,10]:
  full=build(12,L)
  open(f"{D}/u5_D12L{L}.bin","wb").write(full)
for sel in ["e00","e01","e05","e09"]:
  print(f"== sel 0x{sel.upper()} D12 ==")
  for L in [5,6,7,8,9,10]:
    ib=f"{D}/u1_D12L{L}.bin" if L<=8 else f"{D}/u5_D12L{L}.bin"
    eb=f"{D}/u5_s{sel}L{L}.enc"
    inb=open(ib,"rb").read()
    e=run([U,"enc",ib,eb,sel])
    enc=open(eb,"rb").read()
    if not enc:
      print(f"L{L} ENC-FAIL {e}"); continue
    w=run([U,"walk",eb,str(len(inb))]).splitlines()[-1]
    if enc[0]==0x01:
      fo=struct.unpack_from('<H',enc,7)[0]
      flags,tok_c,len_c,lit_c,dis_c=struct.unpack_from('<HHHHH',enc,fo)
      taken="TAKEN" if dis_c>=1 else "NOT"
      print(f"L{L} encl={len(enc)} tok={tok_c} dis={dis_c} {taken} {w.split()[-1]}")
    elif enc[0]==0x00:
      print(f"L{L} RAW encl={len(enc)} {w.split()[-1]}")
    else:
      print(f"L{L} tag={enc[0]:02x}")
