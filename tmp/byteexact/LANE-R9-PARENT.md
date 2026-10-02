# LANE-R9-PARENT (R9 land: SHIP union mix1+text1, L1s; RANKED; PROGRESS)

verdict: PROGRESS (union SHIP 2 flagships + fresh R9 ranking, fully-gated) | base: lanes/lane-4 @da1ecef95
branch: lanes/r9-land | worktree: tmp/wt-r9-land
style: caveman. fragments. numbers-first.

## 0. HEADLINE

- SHIP: union(mix1 4a353691e F6-PRE + text1 2febb40d6 E-stack) = 41ec58b7.
  0-conflict merge (disjoint hunks, rc=0). 1 file enc.c (+132/-30).
- ranking: fresh 24-cell tip n=70 R9 RANKED (23 SEP / 1 OV, same OV cell
  zeros-L0-dec; EXACT-24/24 recompute first-hand) + PGO 9/15 re-measured
  (SAME 9 cells as R7, EXACT first-hand). oracle green cc1e7e4b.
- R8 re-confirm: 6/6 CONFIRM (bands disjoint-above R7, both conventions;
  S25 predictions within 0.1pp). no unship. details sec2d.
- narrowed: mix1 mL1 +10.9 SEP (1/17, 0 slower) SHIP; text1 tL1 +8.0 SEP
  ab2 + OV ab1 same-point (3/15 x2, 0 slower) SHIP. L5-neutrality HOLDS
  both (no SEP-slower; text1 L5s SEP-faster x2). cmp EXACT x3 first-hand.
- union Air 951 n=25 (land-run, prescreen remote): mL1 +17.4 SEP
  (135.28->158.83), tL1 +17.8 OV (102.88->121.24, run1-cold both sides,
  suspect-opt), 1 SEP / 17 OV, 0 slower, pins 18/18. stacking =
  independent time-add again (+17.2 pred vs +17.4 obs mL1, res 0.2pp).
- bytes first-hand: union FULL 12784/0 + HOLD 3008/0 + FRESH 3008/0 =
  18800 DIV=0. units 1076/0 x2 both trees (default + scalar EXACT).
  smoke 10 PASS both, rc 0. builds warn 0.
- gap-share vs R9 ranking: mL1 +5.1pp (-70.7->-65.6), tL1 +5.4pp
  (-68.1->-62.7). L5/L9 +0.5..+0.8pp OV (directional, NO-CLAIM).
- Q/A: 3Q/3A paired, all consumed, diff 0. memo HINT-SUPERADD landed.
- SKIPPED: S25 CLOSED (L1s shipped). S26 opened (post-R9 residual).
- README: R9 fold (R9 tables + ships + PGO, CURRENT numbers only).
- public: export.sh x2-identical + push (SHA in land reply).
- CORRECTION (land-found): text1 LANE headline "+8.0% SEP x2" wrong;
  reality SEP x1 (ab2 clean) + OV x1 (ab1 run1-cold). verdict stands
  (rule needs >=5 SEP flagship cell: ab2 satisfies; ab1 same point).

## 1. COLLECTION (committed-only; 4/4 tips, drift 0)

| lane | SHA | verdict | port delta |
|---|---|---|---|
| r9-matrix | 2e0524789 | RANKED + PGO + R8-CONFIRM | air_matrix.sh pins ONLY |
| r9-mix1 | 4a353691e | SHIP-CANDIDATE -> SHIP (union) | enc.c F6-PRE +23/-0 |
| r9-text1 | 2febb40d6 | SHIP-CANDIDATE -> SHIP (union) | enc.c E-stack +109/-30 |
| r9-memo | 195ceda00 | RESIDENT + SUPERADD-WHY closed | zero-diff |

- merge-base all == da1ecef95. md5s match claims (8dd60984/49ee9409/155d258a).
- worktrees: all 4 clean (0 uncommitted). no lane carries.
- mailbox (main tmp, uncommitted by design): 3Q + 3A, all paired, landed.
- main dirt untouched (bulk-delete in flight by other party + unrelated
  port/src WIP 437e7f7d; left strictly alone).
- claims at land: CLAIM-r9-memo.md (memo DONE) + CLAIM-air-slot.md (land
  union run) + CLAIM-r9-land.md. all removed at end.

## 2. GATES (narrowed: 0 slower + >=5 rel-pts SEP flagship; union: 0 slower)

Both pp conventions: rel% = (opt-base)/base x100 (within-run A/B);
gap-pp = port-vs-Apple gap delta vs R9 ranking apple medians.

### 2a. mix1 SHIP-CANDIDATE (green, flagship mixed-L1)

- ab1 EXACT first-hand (project cmp.py byte-identical): mL1 +10.9 SEP
  (135.43->150.24, bands 132.00-137.24 vs 148.00-152.03), 1 SEP / 17 OV,
  0 slower. strict full-min/max re-check: still SEP, still 0 slower.
- L5s: mL5 -0.1 OV / tL5 -0.6 OV, centered. L1-only by construction
  (u35m6 callers gate level==1; verified in union source).
- bytes/units/smoke: lane 18800/0 + 1076/0 x2; land re-runs union sec2c.
- gap: mL1 narrowed +3.3pp (-70.7->-67.4); union +5.1pp (sec2c).

### 2b. text1 SHIP-CANDIDATE (green, flagship text-L1)

- ab1 EXACT: tL1 +8.0 OV (103.35->111.66, suspect-opt run1 cold);
  3 SEP all faster (tL9e +2.2, mL1e +4.5, mL5e +2.3) / 15 OV, 0 slower.
- ab2 EXACT: tL1 +8.0 SEP (103.18->111.46, 101.87-104.34 vs
  109.81-113.02, clean, no suspect); 3 SEP all faster (tL1e, mL1e
  +5.1, mL5e +2.4) / 15 OV, 0 slower. strict re-check: SEP holds.
- L5 KILL-rule (shared emit touched): HOLDS. tL5e +2.3/+2.0 OV,
  mL5e +2.3/+2.4 SEP-faster x2. 0 SEP-slower anywhere x2 runs.
- base repro: base bin == R8 union Air bin bit-identical (lane).
- gap: tL1 narrowed +2.4pp (-68.1->-65.7); union +5.4pp (sec2c).

### 2c. union SHIP (land-built 490c01573, land-gated)

- sources: mix1 + text1 hunks disjoint (10200 vs 8983-19569), applied
  rc=0, union md5 41ec58b7. reviewed: inline/split refactors +
  E6 precheck (same-ln) + F6-PRE (sound prefilter). E3 reverses R8
  noinline (codegen-only).
- bytes first-hand: FULL 12784/0 (437s) + HOLD 3008/0 + FRESH 3008/0,
  selectors e00/e01/e05/e09, verdict PASS x3. findings.jsonl empty x3.
- units first-hand: default 1076/0 == 1076/0; scalar 1076/0 == 1076/0
  (EXACT parity both; 1067-without-port_cli artifact reproduced +
  resolved per mix1 LANE note). warn 0 all builds.
- smoke first-hand: ROOT-TEST-GREEN both, 10 PASS each, rc 0.
- union Air 951 n=25 (land job, prescreen remote, load1 1.02 flat,
  bzfilelist 1 proc 0% CPU noted, pin taskpolicy-t0l0, clang 21):
  base bin 13203f1f / new 1e00173a; mL1 +17.4 SEP (135.28->158.83);
  tL1 +17.8 OV (102.88->121.24, cold run1 both sides); L5s +1.5/+1.6
  OV; L9s +2.2/+2.3 OV; dec -1.4..+1.5 OV; zeros OV floor.
  1 SEP / 17 OV, 0 slower (strict too). pins 18/18.
 cmp-local EXACT (project cmp.py on pulled TSVs).
- stacking: mL1 time-add predict +17.2 (from +10.9/+5.1 legs) vs +17.4
  obs, res 0.2pp => INDEPENDENT (HINT-SUPERADD model re-confirmed).
  tL1 +19.3 pred vs +17.8 OV obs (cold noise, consistent).
- no mirror: R8 precedent = single union gate; narrowed SEPs already
  prove both mechanisms; union proves 0-interference + ship levels.
- remote surgical-rm verified (bins/libs/objs/staged/log gone; tree at
  union source; sibling bench/* untouched).

### 2d. R8 re-confirm (R9 n=70 vs R7 n=70; CONFIRM x6, no unship)

- tL1e: R9 103.52 (102.48-104.31) vs R7 94.11 (92.70-95.02): disj,
  rel +10.0%, gap +2.9pp. CONFIRM.
- tL5e: R9 95.71 (94.73-96.19) vs R7 86.13 (85.32-86.51): disj,
  rel +11.1%, gap +3.9pp. CONFIRM.
- tL9e: R9 77.08 (76.17-77.35) vs R7 61.27 (60.43-61.55): disj,
  rel +25.8%, gap +7.0pp. CONFIRM.
- mL1e: R9 135.28 (132.14-137.67) vs R7 115.96 (112.69-117.84): disj,
  rel +16.7%, gap +4.1pp. CONFIRM.
- mL5e: R9 117.48 (115.52-118.37) vs R7 107.85 (105.93-109.08): disj,
  rel +8.9%, gap +2.9pp. CONFIRM.
- mL9e: R9 96.08 (90.63-97.21) vs R7 76.31 (73.05-77.26): disj,
  rel +25.9%, gap +6.4pp. CONFIRM.
- R9 numbers verified: recompute-out.txt IDENTICAL first-hand;
  RANKING.md matches recompute lines exactly. R7 bands from committed
  tmp/matrix-r7/RANKING.md. S25 cross-run predictions within 0.1pp.

### 2e. matrix + PGO (RANKED, first-hand)

- matrix: recompute9.py on committed ev/ IDENTICAL (24/24 medians/bands/
  verdicts/n + EXACT uplifts). 23 SEP / 1 OV (zeros-L0-dec n=67/70,
  same floor cell as R7). oracle-now == oracle-air.pinned cc1e7e4b.
- top-5: text-L9-dec -72.1 (#1), text-L5-dec -71.7 (#2), mixed-L1-enc
  -70.7 (#3), text-L1-dec -70.4 (#4), mixed-L0-enc -70.1 (#5).
- PGO: project cmp.py on gated-pgoab IDENTICAL (9 SEP / 15 OV, SAME 9
  cells as R7: 7 faster + 2 slower L0-enc -16.0/-12.9). uplifts grow on
  R8 code (mL5e +11.5 vs +3.0, tL1e +10.4 vs +5.6). PGO-IDENT 12/12.
  2 void runs excluded with forensics (enc_base dup-symbols; pgo no-op).

## 3. MAILBOX (3Q/3A paired, consumed, diff 0)

- Q-r9-mix1-1 (oracle prescan?) -> A1 FLAT (orc 157k vs 160k OV n=50;
  port cliff 3.83x port-only; restructure freely). consumed by mix1
  (prefilter+fallback shape). beds tmp/r9memo/q-r9-mix1-1/.
- Q-r9-mix1-2 (NEEDS-b PMU + NEEDS-a accept) -> A2 re-bed (A -34.7%
  disjoint, B floor +0.1% flat; loop closed). beds q-r9-mix1-2/.
- Q-r9-text1-1 (take hist) -> A1 (len<=8 80.8% GREEN -> E6 built;
  J4 WEAK killed). beds q-r9-text1-1/.
- memo: HINT-SUPERADD (+15.8 = independence, time-add +15.63 vs +15.81,
  PMU/branch/layout proof; ROBUST). R9 union re-confirms the model.
- global Q/A still paired (no drift; no other lanes owed).

## 4. LAND COMMITS (lanes/r9-land, then FF lanes/lane-4)

1. union sources (enc.c +132/-30, 41ec58b7).
2. union gates evidence (tmp/r9land/: u-full/hold/fresh + prescreen-union
   TSVs/GATE/cmp + builds/units/smoke logs).
3. lane docs (matrix-r9 + r9mix1 + r9text1 + r9memo + 4 LANEs + HINT +
   air_matrix.sh pins) + Q/A (3Q+3A).
4. LANE-R9-PARENT + SKIPPED (S25 closed, S26) + README R9 fold.
5. FF lanes/lane-4 -> r9-land tip (update-ref; main worktree mid-flight
   by other party, ref-only move, dirt untouched).

## 5. PUBLIC + CLEANUP

- export: port/release/export.sh @ lane-4 tip, twice-identical
  (tree-sha256 in reply) -> gh clone/cp/commit/push ->
  clone-verify TREES-IDENTICAL.
- public SHA: in land reply.
- cleanup: CLAIM-r9-memo.md + CLAIM-air-slot.md + CLAIM-r9-land.md
  removed. remote artifacts surgical-rm'd (verified). worktrees kept.
  main dirt kept. /tmp scratch (base tree, logs, cmp scripts) kept
  for review, out-of-tree.

## 6. CARRIES (R10 seeds)

1. S26 post-R9 residual: mL1 -65.6 / tL1 -62.7 (union A/B vs R9 apple;
   matrix refresh for strict ranking).
2. text-L1 union OV (cold run1): narrowed SEP ab2 stands; next matrix
   re-confirms at n=70 (R8 precedent).
3. memo HINT-SUPERADD NEEDS (b) asm CSE proof / (c) text-L1 PMU (beds hot).
4. mix1 h3split note (text-L1 #2 11.23%, shared-risk) + B-path fallback
   scan still full-cost on fresh6-free inputs (A2: B floor unchanged).
5. text1 PMU discarded (kperf races under load); verdicts rest on Air x2.
