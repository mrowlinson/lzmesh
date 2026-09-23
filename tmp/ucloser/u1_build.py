#!/usr/bin/env python3
# U1 structured thresh: deterministic filler, no random. Own construction.
import subprocess,struct
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ucloser"
U=D+"/ucloser"
def run(a): return subprocess.run(a,capture_output=True,text=True).stdout.strip()
def tripset(b):
  s=set()
  for i in range(len(b)-2): s.add(b[i:i+3])
  return s
def build(Dd,L):
  A=b"A"*100
  P=bytes([0x50+i for i in range(L)])  # 50..59 distinct
  forb={0x41}|set(P)  # exclude A + P bytes from filler
  # F0 10B greedy
  ctx=A; seen=tripset(ctx)
  # also forbid P trips? P not placed yet, but forb bytes already exclude P bytes, so P trips can't form.
  F0=bytearray()
  for k in range(10):
    placed=False
    for cand in range(0x00,0x100):
      if cand in forb: continue
      nb=bytes(F0)+bytes([cand])
      # check new trips ending at cand (need last 2 of ctx+F0 + cand)
      tail=(ctx+bytes(F0))[-2:]+bytes([cand]) if len(ctx+bytes(F0))>=2 else bytes([cand])
      if len(tail)==3 and tail in seen: continue
      # also check trips within F0? covered (seen includes ctx trips, new trip checked)
      F0.append(cand)
      if len(tail)==3: seen.add(tail)
      placed=True; break
    if not placed: raise Exception("F0 stuck")
  ctx=A+bytes(F0)
  # first P (allow its internal trips; check P internal unique + not in seen except intentional?)
  # P bytes distinct from ctx, so P trips (which include P bytes) are new. But P's first trip overlaps F0 tail + P[0..]: e.g., F0[-2:]+P[0]. Since P[0] forbidden in filler, this trip is new. Good. Add P trips to seen (first occurrence).
  for i in range(len(P)):
    # trip ending at P[i] (with ctx)
    window=(ctx+P[:i+1])[-3:]
    if len(window)==3: seen.add(window)
  ctx1=ctx+P
  # F1 D-L bytes greedy, avoiding seen (no new repeats), forb bytes
  F1len=Dd-L
  F1=bytearray()
  for k in range(F1len):
    placed=False
    base=(k*41+11)%256
    for i in range(0x100):
      cand=(base+i)%0x100
      if cand in forb: continue
      tail=(ctx1+bytes(F1))[-2:]+bytes([cand])
      if len(tail)==3 and tail in seen: continue
      F1.append(cand)
      if len(tail)==3: seen.add(tail)
      placed=True; break
    if not placed: raise Exception(f"F1 stuck at {k}/{F1len} D={Dd} L={L}")
  # check backward-ext guard: F0[-1] != F1[-1] (if F1 nonempty) else F0[-1]!=P[-1] (true since forb)
  if F1len>0 and F0[-1]==F1[-1]:
    # tweak last byte: find alt
    old=F1[-1]
    # remove last trip from seen
    lasttrip=(ctx1+bytes(F1))[-3:]
    seen.discard(lasttrip)
    F1=F1[:-1]
    for cand in range(0x100):
      if cand in forb or cand==F0[-1]: continue
      tail=(ctx1+bytes(F1))[-2:]+bytes([cand])
      if len(tail)==3 and tail in seen: continue
      F1.append(cand)
      if len(tail)==3: seen.add(tail)
      break
  ctx2=ctx1+bytes(F1)
  # second P (intentional repeat, do NOT add to seen check; but verify exactly L match: F1[0]!=S[0] later, F0[-1]!=F1[-1] done)
  # S 2B: S0 != (F1[0] if F1len>0 else P[0]), S bytes not in forb? allow? To keep unique, pick S0,S1 greedy avoiding seen, with S0 constraint.
  need_ne = bytes(F1)[:1] if F1len>0 else P[:1]
  S=bytearray()
  # S0
  for cand in range(0x100):
    if cand in forb: continue
    if bytes([cand])==need_ne: continue
    # trip: last2 of (ctx2+P) + cand. ctx2+P ends with P. Last2 = P[-2:]. +cand forms trip. Must be new (not in seen). Since cand not in forb (not P bytes, not A), and P[-2:] contains P bytes, trip is new? Check anyway.
    tail=P[-2:]+bytes([cand]) if len(P)>=2 else (ctx2+P)[-2:]+bytes([cand])
    if len(tail)==3 and tail in seen: continue
    S.append(cand)
    if len(tail)==3: seen.add(tail)
    break
  # S1
  for cand in range(0x100):
    if cand in forb: continue
    tail=(ctx2+P+bytes(S))[-2:]+bytes([cand])
    if len(tail)==3 and tail in seen: continue
    S.append(cand)
    if len(tail)==3: seen.add(tail)
    break
  full=A+bytes(F0)+P+bytes(F1)+P+bytes(S)
  # verify: find all repeats >=3 (brute) except A-run + P-match
  # check P match exactly L: byte after first P (F1[0] or P[0] if F1 empty) != S[0]; byte before first P (F0[-1]) != byte before second P (F1[-1] or P[-1])
  b_after_first = bytes(F1)[:1] if F1len>0 else P[:1]
  b_after_second = bytes(S)[:1]
  b_before_first = bytes(F0)[-1:]
  b_before_second = bytes(F1)[-1:] if F1len>0 else P[-1:]
  cap_ok = (b_after_first!=b_after_second) and (b_before_first!=b_before_second)
  # check no other >=7 matches: brute force all pairs? For n~1100, O(n^2*L) okay.
  # Find longest match at each pos (naive) excluding A-run region (0..99) internal? Actually A-run internal matches expected (D1). And P-match expected.
  # We'll just report max match lengths outside those.
  n=len(full)
  # quick: build dict of 3B -> positions
  from collections import defaultdict
  d=defaultdict(list)
  for i in range(n-2): d[full[i:i+3]].append(i)
  # intentional: AAA (0x41*3) appears many times in A region (0..99). P's 3B's appear twice (first+second P). All other 3B should appear once.
  extras=[]
  for tri,poslist in d.items():
    if tri==b"AAA":
      # expect all in 0..99 (A run) + possibly F0[0]? F0[0]!=A, so only 0..97 (98 occurrences). Check.
      bad=[p for p in poslist if p>97]
      if bad: extras.append((tri,poslist))
    elif tri in [P[i:i+3] for i in range(len(P)-2)]:
      # P internal trips: expect exactly 2 (first+second). Positions: first at 110+i, second at 110+D+i.
      if len(poslist)!=2: extras.append((tri,poslist))
    else:
      if len(poslist)>1: extras.append((tri,poslist))
  return full,cap_ok,extras
# test build for all D,L
for Dd in [8,12,40,200,1000]:
  for L in [5,6,7,8]:
    if Dd<L: continue
    try:
      full,cap_ok,extras=build(Dd,L)
      print(f"D{Dd} L{L} n={len(full)} cap_ok={cap_ok} extras3={len(extras)}"+("" if not extras else f" EG={extras[0]}"))
      open(f"{D}/u1_D{Dd}L{L}.bin","wb").write(full)
    except Exception as e:
      print(f"D{Dd} L{L} BUILD-FAIL {e}")
