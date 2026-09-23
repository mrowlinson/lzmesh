#!/usr/bin/env python3
# U2 ternary low-entropy HUFFMAN lits (no rollback, no stale) D12 L7
import subprocess,struct
from collections import defaultdict
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ucloser"
U=D+"/ucloser"
def run(a): return subprocess.run(a,capture_output=True,text=True).stdout.strip()
L=7; Dd=12
A=b"A"*100
alpha=[0x00,0x01,0x02,0x03]
# P0 7B over alpha, internal 3B unique? P0 trips 5, need unique within P0? P0 internal 3B repeats <7? 3B repeats length3, could cause len3? Len3 threshold? To avoid len3, need P0 internal 3B unique (5 unique). And P0 7B unique (not in filler). Greedy.
seen=set()
# A trips: 41*7? A run 41*100, trips all 414141 (same). Add to seen (intentional, allow many).
seen.add(b"AAA")
# F0 10B over alpha, 3B unique (8 trips unique, not in seen? Seen has AAA (414141), alpha 00/01/02 distinct, no AAA. Good. F0 trips 8 unique.
F0=bytearray()
for k in range(10):
  for cand in alpha:
    tail=(A+bytes(F0))[-2:]+bytes([cand]) if len(A+bytes(F0))>=2 else bytes([cand])
    if len(tail)==3 and tail in seen: continue
    # also check 7B unique? F0 10B, 7B substrings 4, need unique + not AAA? AAA=41414141? 7B AAA... 41*7. Alpha 00/01/02 distinct, no AAA. F0 internal 7B unique? Check after full F0 built (4 substrings unique). For greedy, check incrementally? 7B ending at cand (need last 6 + cand). If len>=7 and 7B in seen7? Maintain seen7.
    F0.append(cand)
    if len(tail)==3: seen.add(tail)
    break
# This greedy picks smallest (00) repeatedly? 00,00,00? Trips 000? First 00: tail AA+00? A=41, tail 414100? 41 41 00 (new). Good. Second 00: tail 41 00 00 (new). Third 00: tail 00 00 00 (000, new, first 000). Fourth 00: tail 00 00 00 (000 seen) → reject 00, pick 01: tail 00 00 01 (new). Good. Continues. Should succeed (3 values, 27 3B, 8 trips).
# Check F0 built 10B? If stuck (all 3 reject), need backtrack. Simple greedy may stuck? 3 values, 27 possibilities, 8 trips, unlikely stuck. Continue.
print(f"F0 len={len(F0)} {bytes(F0).hex()}")
# P0 7B over alpha, 3B new (not in seen, except intentional? P0 trips will appear twice (P0+P1). For P0 (first), trips must be new (not in seen). 5 trips new. Greedy.
P0=bytearray()
for k in range(L):
  placed=False
  for cand in alpha:
    tail=(A+bytes(F0)+bytes(P0))[-2:]+bytes([cand])
    if tail in seen: continue
    P0.append(cand); seen.add(tail); placed=True; break
  if not placed: raise Exception(f"P0 stuck {k}")
print(f"P0 {bytes(P0).hex()}")
# F1 5B (Dd-L=5) over alpha, 3B new, F1[0]!=S[0] later, F0[-1]!=F1[-1]. Greedy, with F1[-1] constraint? Generate all 5, then check F1[-1], retry if same.
for retry in range(10):
  F1=bytearray(); seen2=set(seen)
  ok=True
  for k in range(Dd-L):
    placed=False
    for cand in alpha:
      # if last byte (k==4), avoid F0[-1]
      if k==Dd-L-1 and cand==F0[-1]: continue
      tail=(A+bytes(F0)+bytes(P0)+bytes(F1))[-2:]+bytes([cand])
      if tail in seen2: continue
      F1.append(cand); seen2.add(tail); placed=True; break
    if not placed: ok=False; break
  if ok: break
else: raise Exception("F1 stuck")
print(f"F1 {bytes(F1).hex()}")
# S 2B over alpha, S[0]!=F1[0], 3B new? S trips: P tail + S? P1 (second P) + S. P1 same as P0 (intentional repeat, trips same as P0, already in seen? P0 trips in seen (added). P1 trips same (repeat, allowed? Our seen has P0 trips. P1 trips same (intentional, don't check). S trips: last2 of P1 + S[0] (new? P tail + S[0]. P tail 2B + S[0]. Since S[0] alpha (00/01/02), P tail alpha, trip alpha (00..02). Could collide with existing alpha trips (F0/P0/F1). Need new. Greedy.
S=bytearray()
for cand in alpha:
  if cand==F1[0]: continue
  tail=bytes(P0)[-2:]+bytes([cand])
  if tail in seen2: continue
  S.append(cand); seen2.add(tail); break
for cand in alpha:
  tail=(bytes(P0)+bytes(S))[-2:]+bytes([cand]) if len(bytes(P0)+bytes(S))>=2 else bytes([cand])
  # actually full tail: P1 (same as P0) + S[0] + cand. Last2 = S[0] + cand? No, last2 before cand = P1[-1:]+S[0]? P1[-1] (last byte P0) + S[0]. +cand forms trip. Compute: (P1+S[:1])[-2:]+cand.
  tail2=(bytes(P0)+bytes(S))[-2:]+bytes([cand])
  if tail2 in seen2: continue
  S.append(cand); seen2.add(tail2); break
print(f"S {bytes(S).hex()}")
full=A+bytes(F0)+bytes(P0)+bytes(F1)+bytes(P0)+bytes(S)
print(f"n={len(full)}")
# verify 3B: P0 trips (5) appear twice? (P0+P1). All other trips once. AAA 94x.
d=defaultdict(list)
for i in range(len(full)-2): d[full[i:i+3]].append(i)
ptrips=set(bytes(P0)[i:i+3] for i in range(len(P0)-2))
bad=[]
for tri,pl in d.items():
  if tri==b"AAA":
    if any(p>97 for p in pl): bad.append((tri.hex(),pl))
  elif tri in ptrips:
    if len(pl)!=2: bad.append((tri.hex(),len(pl),"P"))
  else:
    if len(pl)>1: bad.append((tri.hex(),len(pl),pl[:3]))
print(f"x3 bad={len(bad)}")
for b in bad[:5]: print(b)
open(f"{D}/u2_tern.bin","wb").write(full)
print(run([U,"enc",f"{D}/u2_tern.bin",f"{D}/u2_tern.enc","e05"]))
print(run([U,"walk",f"{D}/u2_tern.enc",str(len(full))]))
