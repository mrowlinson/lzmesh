# LANE-R8-PARENT (R8 land: SHIP union l9new+mix1neutral, 6 enc cells; PROGRESS)

verdict: PROGRESS (1 union SHIP, 2 flagships, fully-gated) | base: lanes/lane-4 @22665c5d8
branch: lanes/r8-land | worktree: tmp/wt-r8-land
style: caveman. fragments. numbers-first.

## 0. HEADLINE

- SHIP: union(l9new df932e81 + mix1neutral 0cd1b97a) = 155d258a.
  0-conflict merge (rc=0, 0 shared functions). 1 file enc.c (+467/-130).
- union Air 0159 n=25 (job 7669): 24/24 cells, 6 SEP / 18 OV, 0 slower.
  text enc L1 +9.7 L5 +11.1 L9 +25.9 SEP; mixed enc L1 +15.8 L5 +8.8
  L9 +25.2 SEP. L0 enc OV both. mixed-L1 SUPERADDITIVE (+15.8 vs
  +7.4/+7.1 solo). gap vs R7: tL9 -73.0->-66.0 (+6.94pp),
  mL9 -74.0->-67.5 (+6.51pp), mL1 -74.8->-70.8 (+4.01pp).
- bytes first-hand: per-side 18800 DIV=0 + union 18800/0 + NOWIN0
  12784/0. units 1076/0 x2 all 4 trees (base/l9/m1/union). smoke
  PASS x3 + pins 12/12 x4. base bin Air-IDENT 9d9051e9 (lane repro).
- timing recompute 5/5 EXACT from committed TSVs (ab4 mirror-mapped).
- Q/A: 0/0 in-wave, diff 0 all 3 lanes. global still paired.
- SKIPPED: S23 CLOSED (L5 cured, shipped), S24 CLOSED (IRA subsumed,
  shipped). S25 opened (post-R8 residual).
- README: R8 delta paragraph + pins (CURRENT union numbers only).
  public: export.sh x2-identical + push (SHA in land reply).

## 1. COLLECTION (committed-only; 3/3 tips, drift 0)

| lane | SHA | verdict | port delta |
|---|---|---|---|
| r8-l9new | af9bbefe8 | SHIP-CANDIDATE -> SHIP (union) | enc.c IRA+C1/C2/C3+R |
| r8-mix1neutral | 5d1b8dbfa | SHIP-CANDIDATE -> SHIP (union) | enc.c E2-stockorder+D1 |
| r8-memo | 5d12df87a | RESIDENT beds | zero-diff |

- merge-base all == 22665c5d8. md5s match claims (df932e81/0cd1b97a/ac44f320).
- uncommitted: mix1 port/results/smoke only (carry, untracked). rest clean.
- main dirt untouched. claims at land: CLAIM-r8-memo.md + air-slot (mine).

## 2. GATES (narrowed: 0 slower affected + >=5 rel-pts SEP flagship)

Both pp conventions: rel% = (opt-base)/base x100 (within-run);
gap-pp = port-vs-Apple gap delta vs R7 matrix apple medians.

### 2a. l9new SHIP-CANDIDATE (green, flagship L9s)

- bytes/units/smoke first-hand sec0 (18800/0, 1076/0 x2, 12/12).
- ab1 EXACT: text-L9 +25.2 SEP (61.38->76.85), mixed-L9 +25.7 SEP,
  4 SEP/14 OV, 0 slower. ab2 EXACT: 6/6 enc SEP (L9 +25.1/+25.3,
  L5 +10.8/+8.6, L1 +6.2/+7.1), 0 slower. 2/2 agree.
- gap: text-L9 +6.9pp, mixed-L9 +6.7/+6.8pp. bases within 1% of R7.
- coverage 951 (18 cells). L0 hole closed by union 0159 gate (2c).

### 2b. mix1neutral SHIP-CANDIDATE (green, flagship mixed-L1)

- bytes 18800/0 + NOWIN0 12784/0 (leg live: 34181 vs 34184) + units
  1076/0 x2 + smoke/pins. try-3 tip 0cd1b97a.
- ab3 EXACT: mixed-L1 +7.4 SEP (116.93->125.63) | gap +2.10pp.
  ab4 EXACT mirror-mapped: +7.8 SEP | gap +2.00pp. order-bias OUT.
  ab2 (try-2 alternate): +6.8 SEP | gap +1.97pp.
- L5 MUST-OV-or-better: PASS. mixed-L5 -0.2/-0.2/-0.3 OV,
  text-L5 +0.1/+0.1/-0.1 OV, x3 runs. 0 SEP-slower anywhere.
- S23 cure complete: E2-order attribution + stock-order fix + mirror.

### 2c. union SHIP (first-hand Air 0159, this land)

- job 7669 exit 0. builds: base ac44f320 + dec 5fa2dea5, warn 0/0;
  base bin 9d9051e9 BIT-IDENTICAL to lane Air base (repro proof;
  remote enc_base.c leftover provably inert). union bin 92cb5bbe.
- gate 10/10 PASS load1 1.31, rows 120 x10, pin taskpolicy-t0l0.
  outlens 12/12 pins on Air (byte-correct remotely too).
- cmp-union.txt (local recompute of pulled TSVs): 6 SEP / 18 OV,
  0 slower. SEP: tL1 +9.7 (93.91->103.01) | +2.74pp;
  tL5 +11.1 | +3.88pp; tL9 +25.9 (61.15->76.99) | +6.94pp;
  mL1 +15.8 (116.06->134.41) | +4.01pp; mL5 +8.8 | +2.66pp;
  mL9 +25.2 (76.22->95.42) | +6.51pp. L0 enc -0.2/+1.0 OV.
- bases within 0.2% of R7 (61.15/76.22/116.06/93.91/86.09/107.67).
- zeros-dec L1 -50% OV = timer-floor quantum (bands touch, NO-CLAIM
  per R7). mixed-dec L9 -4.7 OV wide-band noise.
- stacking: mL1 +15.8 > +7.4 & +7.1 solo (mechanisms multiply);
  L9s hold solo levels (+25.9/+25.2 vs +25.1/+25.3). no interference.

### 2d. memo RESIDENT (beds only)

- Q/A diff 0 at all polls + exit (0 Q filed all wave).
- rigs: r7 carry EXACT + NEW mki58 i5 census 9/9 IDENT.
- S23 L5-WHY bedded (S7 all-0, u37_best sole touch, layout QED).
- 2 proactive HINTs (L5WHY + L9STACK) landed per R7 precedent.

## 3. MERGE (disjoint union, verified)

- merge-file rc=0, 0 regions. hunk counts 14+32=46 = union.
  0 shared functions (sec lists in GATE.log). mix1 EOF = pure
  addition (post-u38_emit). union 155d258a.
- merged: enc.c union + 188 evidence files (3 LANEs + tmp/r8l9new +
  tmp/r8mix1neutral + tmp/r8memo + 2 HINTs + tmp/r8land incl
  prescreen-union TSVs + cmp + GATE.log). port/ delta = enc.c only.
- union gate sec2c (bytes + units + smoke + Air). bin repro IDENT.
- ship commit 628980675 (green FIRST, before docs).

## 4. Q/A + SKIPPED + README

- Q/A: 0 filed, 0 owed, 0 landed. global paired (no drift).
- SKIPPED: S23 CLOSED (cured + shipped, mirror + union proof).
  S24 CLOSED (IRA subsumed into shipped stack). S25 opened.
- README: R8 paragraph (union opt levels + both conventions + pins
  155d258a/5fa2dea5, byte-note +R8). R7 tables stay labeled.

## 5. PUBLIC + CLEANUP

- export: port/release/export.sh @ lane-4 tip, twice-identical
  (tree-sha256 in reply) -> gh clone/cp/commit/push ->
  clone-verify TREES-IDENTICAL.
- public SHA: in land reply.
- cleanup: CLAIM-r8-memo.md + CLAIM-air-slot.md removed. remote
  artifacts surgical-rm'd (tree at union source). worktrees kept.
  main dirt kept. mix1 port/results/smoke carry noted (untracked).

## 6. CARRIES (R9 seeds)

1. S25 post-R8 residual: mL1 -70.8 / tL1 -68.2 / mL9 -67.5 top gaps
   (cross-run vs R7 apple; matrix refresh for strict ranking).
2. mix1 try-2 (+6.8) alternate kept on branch (hoist variant).
3. memo e2s1 cold-split sketch (-2484B parse, 6/6 IDENT) unshipped.
4. full-matrix refresh (R8 union absolutes + PGO re-measure).
