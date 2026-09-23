#!/usr/bin/env python3
# U2 35-match same-sym0x18 cycling D57,65,73,81,89. No A, no S trailing (end at match).
import subprocess,struct
from collections import defaultdict
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ucloser"
U=D+"/ucloser"
def run(a): return subprocess.run(a,capture_output=True,text=True).stdout.strip()
L=16
P=bytes([0x50+i for i in range(L)])  # 50..5F
Ds=[57,65,73,81,89]*7  # 35 gaps
assert len(Ds)==35
forb=set(P)  # no A, so only P bytes forbidden? Also avoid 0x00? No, allow all except P to maximize entropy? But need uniqueness. Forbid P bytes to keep P trips unique.
# F0 10B
seen=set()
F0=bytearray()
ctx=b""
for k in range(10):
  base=(k*41+11)%256
  for i in range(0x100):
    cand=(base+i)%0x100
    if cand in forb: continue
    tail=(ctx+bytes(F0))[-2:]+bytes([cand]) if len(ctx+bytes(F0))>=2 else bytes([cand])
    # ctx empty for first bytes, tail len<3 initially, ok
    if len(tail)==3 and tail in seen: continue
    F0.append(cand)
    if len(tail)==3: seen.add(tail)
    break
full=bytes(F0)
# add P0 trips
for i in range(len(P)):
  w=(full+P[:i+1])[-3:]
  if len(w)==3: seen.add(w)
full+=P  # P0
gaps=[]
for gi,Dd in enumerate(Ds):
  gl=Dd-L
  g=bytearray()
  for k in range(gl):
    base=((gi*131+k*41+7))%256
    placed=False
    for i in range(0x100):
      cand=(base+i)%0x100
      if cand in forb: continue
      tail=(full+bytes(g))[-2:]+bytes([cand])
      if len(tail)==3 and tail in seen: continue
      g.append(cand)
      if len(tail)==3: seen.add(tail)
      placed=True; break
    if not placed: raise Exception(f"gap{gi} stuck {k}/{gl}")
  gaps.append(bytes(g))
  full+=bytes(g)
  # P_{gi+1} (intentional repeat, don't check, but add its trailing trips? P trips already in seen (from P0). New trips overlapping gap+P? e.g., gap[-2:]+P[0], gap[-1:]+P[:2]. These are new (gap bytes≠P). Add them to seen to prevent future gaps recreating.
  # Add 2 overlapping trips + P internal (already seen, skip)
  for t in [full[-L-2:-L+1], full[-L-1:-L+2]]:  # gap tail + P head? full currently ends with gap (before P). After appending P below, compute.
    pass
  # append P
  # before append, record overlapping trips that will form
  # trip1: gap[-2:]+P[0], trip2: gap[-1:]+P[:2]
  t1=bytes(g)[-2:]+P[:1] if len(g)>=2 else (full+bytes(g))[-2:]+P[:1]
  t2=bytes(g)[-1:]+P[:2] if len(g)>=1 else P[:2]
  # these should be new (gap bytes not P). Add.
  seen.add(t1); seen.add(t2)
  full+=P
# full ends at P35 end, no S. n=10+36*16+sum(gl). sum gl = sum(Ds)-35*16 = (57+65+73+81+89)*7 -560 =365*7-560=2555-560=1995. n=10+576+1995=2581.
print(f"built n={len(full)} gaps={len(gaps)}")
# verify x3: P internal trips 14 (16-2) appear 36x each? P=50..5F distinct bytes, internal trips 14 distinct, each appears 36x (once per P). Overlapping trips (gap+P, P+gap) should be unique (once each). All other trips once. AAA? No A run, so no AAA (unless filler contains AAA? Filler avoids P bytes (50..5F), but allows 0x41 ('A'). Could filler contain AAA? Possibly (3 A's). That would be a 3B repeat if appears twice. Our greedy prevents repeats (seen check), so AAA appears at most once. Good. No intentional AAA.
d=defaultdict(list)
for i in range(len(full)-2): d[full[i:i+3]].append(i)
ptrips=set(P[i:i+3] for i in range(len(P)-2))
bad=[]
for tri,pl in d.items():
  if tri in ptrips:
    if len(pl)!=36: bad.append((tri.hex(),len(pl),"P"))
  else:
    if len(pl)>1: bad.append((tri.hex(),len(pl),pl[:4]))
print(f"x3 check bad={len(bad)}")
for b in bad[:5]: print(b)
open(f"{D}/u2_35.bin","wb").write(full)
print(run([U,"enc",f"{D}/u2_35.bin",f"{D}/u2_35.enc","e05"]))
print(run([U,"walk",f"{D}/u2_35.enc",str(len(full))]))
