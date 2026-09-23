#!/usr/bin/env python3
# U2 build v2: unique gap heads/tails
import subprocess,struct
from collections import defaultdict
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ucloser"
U=D+"/ucloser"
def run(a): return subprocess.run(a,capture_output=True,text=True).stdout.strip()
L=16
P=bytes([0x50+i for i in range(L)])
Ds=[57,65,73,81,89]*7
forb=set(P)
seen=set(); F0=bytearray(); ctx=b""
for k in range(10):
  base=(k*41+11)%256
  for i in range(0x100):
    cand=(base+i)%0x100
    if cand in forb: continue
    tail=(ctx+bytes(F0))[-2:]+bytes([cand]) if len(ctx+bytes(F0))>=2 else bytes([cand])
    if len(tail)==3 and tail in seen: continue
    F0.append(cand)
    if len(tail)==3: seen.add(tail)
    break
full=bytes(F0)
for i in range(len(P)):
  w=(full+P[:i+1])[-3:]
  if len(w)==3: seen.add(w)
full+=P
f0tail=bytes(F0)[-2:]
used_heads=set(); used_tails=set([f0tail])
gaps=[]
for gi,Dd in enumerate(Ds):
  gl=Dd-L
  # retry loop for tail uniqueness
  for attempt in range(50):
    g=bytearray(); ok=True
    # temp seen copy? Use global seen + local? For greedy, need to avoid global seen (prior gaps) + local (current gap). Use global seen directly, but on retry need to rollback? Instead, use local seen2 = set(seen) for trial, commit on success.
    seen2=set(seen)
    # first byte: must be new head (not in used_heads), not forb, trip new
    base0=(gi*131+7+attempt*17)%256
    first=None
    for i in range(0x100):
      cand=(base0+i)%0x100
      if cand in forb or cand in used_heads: continue
      tail=full[-2:]+bytes([cand])  # P tail + cand
      if tail in seen2: continue
      first=cand; break
    if first is None: continue  # retry
    g.append(first); seen2.add(full[-2:]+bytes([first]))
    # rest
    for k in range(1,gl):
      base=((gi*131+k*41+7+attempt*29))%256
      placed=False
      for i in range(0x100):
        cand=(base+i)%0x100
        if cand in forb: continue
        # also if k==gl-1 (last byte), need tail uniqueness? Check after full gap built (tail 2B). For now, just avoid seen.
        tail=(full+bytes(g))[-2:]+bytes([cand])
        if tail in seen2: continue
        g.append(cand); seen2.add(tail); placed=True; break
      if not placed: ok=False; break
    if not ok: continue
    tail2=bytes(g)[-2:]
    if tail2 in used_tails: continue  # tail collision, retry
    # also check overlapping trips gap tail+P head new? t1=tail2+P[0], t2=g[-1:]+P[:2]. Since tail2 new (distinct 2B), t1 new? t1 = tail2 (2B) + P[0]. Prior t1's are prior_tail2 + P[0] (distinct tails → distinct t1). Since tail2 distinct, t1 new. Good. t2 = g[-1]+P[:2]. g[-1] could repeat? g[-1] is last byte, tails distinct (2B) doesn't guarantee last byte distinct (different tails could share last byte? e.g., AB vs CB, same B). Then t2 = B+P[:2] same. Could collide. Check t2 new.
    t1=tail2+P[:1]; t2=bytes(g)[-1:]+P[:2]
    if t1 in seen2 or t2 in seen2: continue
    # success: commit
    seen=seen2; seen.add(t1); seen.add(t2)
    used_heads.add(first); used_tails.add(tail2)
    gaps.append(bytes(g)); full+=bytes(g)+P
    break
  else: raise Exception(f"gap{gi} failed after retries")
print(f"built n={len(full)}")
d=defaultdict(list)
for i in range(len(full)-2): d[full[i:i+3]].append(i)
ptrips=set(P[i:i+3] for i in range(len(P)-2))
bad=[]
for tri,pl in d.items():
  if tri in ptrips:
    if len(pl)!=36: bad.append((tri.hex(),len(pl),"P"))
  else:
    if len(pl)>1: bad.append((tri.hex(),len(pl),pl[:4]))
print(f"x3 bad={len(bad)}")
for b in bad[:8]: print(b)
open(f"{D}/u2_35b.bin","wb").write(full)
print(run([U,"enc",f"{D}/u2_35b.bin",f"{D}/u2_35b.enc","e05"]))
print(run([U,"walk",f"{D}/u2_35b.enc",str(len(full))]))
