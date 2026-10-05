# LANE-R27-FLEX1 (flex-1, h3fact-union for r27-mL9 Track-A micro-stack)

- base: 2b7238fd4 (R26 land; port/src == R25 tip pin 3fec8aa3, md5-proven).
  lane branch lanes/r27-r27-flex1, worktree $NVME/wt-r27-r27-flex1.
  local-only, NO Air (matrix holds gate slot since 07:15:58Z n=70+PGO serial;
  claim-poll RED -> backed off to local dev per brief s7; R26-flex2 precedent).
- claim: tmp/CLAIM-r27-r27-flex1.md + tmp/CLAIM-r27-flex1-h3fact-union.md
  (adopt ~07:15Z; pool all-11-free at adopt; flex2 took E1-build 03:15-EDT,
  disjoint from this task).
- caveman.

## 1. mission (DROP-r26-flex2-h3bed1 Q3 steer)

- union = ARM2L9 + NOYF + SLIM composed (disjoint sites, bed-h3.patch 136 lines,
  3 -D flags: -DR26H3_SLIM -DR26H3_NOYF -DR26H3_NOARM2L9; tree==base unflagged).
- bed-only guards, never merged. ship-form patch = hunter/land follow-up (re-gate owed).
- corpus map (flex2-proven): FULL17 seeds0-16 (12784), HOLD seeds17-20 (3008),
  FRESH seeds21-24 (3008), d77 seeds0-76 (57904), x4 selectors e00,e01,e05,e09.
- expected prize ~+0.2-0.3 (mL9-Q1 cites ADD1 local price for h3fact+E1+E2,
  <<+0.6): micro-stack component, not flagship. price run gated on ANSWER-1 Q1.

## 2. rig validation (PENDING numbers; batch-union.sh)

- preproc identity: patched-noflag vs pristine extract (3fec8aa3): TOKEN-IDENTICAL
  (whitespace-stripped cmp clean; raw diff 10 lines = `) {` ifdef line-splits).
- builds warn 0/0 (base 525d6c8a / union 3d4d8b6a).
- units: union-default rc=0 1074/1067 + union-scalar rc=0 1074/1067
  (50 scalar cc lines, TRUE-scalar) + base-default rc=0 1074/1067 (47 bins,
  0 real FAIL, 6 XFAIL pre-existing). base==union EXACT -> R24 canonical
  1083/1076 (-9/-9) is TREE DRIFT, not regression. new tree canonical
  1074/1067 (record). rebuild md5s deterministic (base 525d6c8a/union 3d4d8b6a).
- smoke canonical 1232/0 (single e05) + x4sel 4928/0.

## 3. verdicts (FINAL: union FULLY GATED, all tiers GREEN)

- FULL17: 12784/0 PASS (1786s, buckets {}, seeds0-16 x4sel, tip-vs-tree).
- HOLD: 3008/0 PASS (474s). FRESH: 3008/0 PASS (558s).
- smoke canonical 1232/0 PASS (280s, single e05) + x4sel 4928/0 PASS (217s).
- d77: 57904/0 PASS (3208s, buckets {}, seeds0-76 x4sel). redundancy PROVEN:
  L9 arm2 leg never load-bearing (10 FULL fires live off-L9); h3fact
  fallback stays UNMET (h3factprice1). unionprice1 gating condition met.
- sizes/pins unchanged (bytes-identical proven; no size-affecting delta).
- Q1 ANSWERED (PRELIM+FORMIN + unionprice1 + h3factprice1). Q2 ANSWERED
  (PRELIN+FORMIN 08:20Z + slimtrim1: trim CLOSED, full SLIM stands).
- DROP-r27-flex1-union1 (interim) + DROP-r27-flex1-union2 (final) filed.

## 6. done

- deliver: compose (bed-h3.patch 3 flags) + byte gates (4 tiers + units-x2 +
  smoke-x2) + LANE + rig (batch-union.sh + enc-pristine.c 3fec8aa3) on
  lanes/r27-r27-flex1. tree == base (bed reverted; guards never merged).
- handoff: mL9 owns pricing/integration (T2 split); prescreen spec BINDING
  (union-own T0, FULL 24-cell n=14, kill-or-pass); price submit = R28 adopter.
- stack context: E1 KILLED total (e1fold1: binary-identical, term 0.0 exact);
  union stack math = union + E2 only (+parse).

## 4. consumes

- DROP-r26-flex2-h3bed1 (bed patch + singles gates + Q3 stack order) +
  DROP-r26-mL9-h3bed1 (10+2 fires kill global cut; scoped survives) +
  DROP-r26-flex9-garnish1 (E1/E2/M4 ledger; union sites disjoint from E1 head_eq) +
  QUESTION-r27-mL9-1 (ADD1 price steer, T2 sub-site) + QUESTION-r27-r27-matrix-1
  (mL5e watch, no action) + QUESTION-r27-tL5d-1 (decode, no overlap).
- cross-talk -> flex2/E1: union touches h3_split only; E1 touches head_eq only;
  disjoint fns, compose-safe pending E1 bytes-gate (cited in Q-1 Q2).
- mL9-2 (07:55Z): E2 built by mL9 (197de69e, 6/6); J4-SAT named for A-pre;
  "union re-price lands when siblings bank (their bytes gate the math)" ->
  this lane on A-pre critical path. n2-leg KILL concurred (no action).
- flex2-1 (E1): need-set EMPIRICAL {2,3,4,5,6,7} (memo spec omitted 6/S2);
  encodability 6/6 proven; pending const-fold check may SHRINK E1 to
  rep_best-only + table delete. union sites disjoint (h3_split vs head_eq);
  re-price interaction read follows E1 verdict (cite in Q2 if needed).
- flex3-1 (parse-diffuse-mine): H1 pre-gate + N1 sc-dead + T1 peek-store;
  notes J4-SAT killed (mL9-2 bed RED or superseded; not my territory).
  no site overlap with union.
- unionprice1 (08:02Z): union -S ld-28/cbr-8, spill st+15/mov+81; +0.0-0.3%;
  GATING = this battery (FULL17+d77 GREEN proves redundancy). USED (gates DROP).
- h3factprice1 (08:08Z): h3fact redundant given union (weaker hoist, more
  spill); fallback ONLY iff union arm2-DIV. USED (fallback verdict framing).
- j4tail1 (J4-SAT KILLED, tail ~0) + duall01 (dual-L0 census): read, no action
  (mL9 territory).
- flex4-e2bank1: E2 bar = bytes-GREEN + static price (no solo prescreen;
  0.05 below resolution). same class as union (kill-or-pass, no solo ship).
  flex4 waits BATCH-WINDOW for Air batch; this lane local, no conflict.
- flex7 x-talk (m1791190254): union regen md5 3860c43c == my live EXACT
  (independent corroboration) + own-T0 -S == unionprice1 EXACT + bonus
  tip-vs-union 24/24 IDENT. USED (regen corroboration cited in DROP).
  layenc3: T0 corpus load-bearing, static bar non-vacuous (their road, no action).
- flex8-sibscan1: cleanwipe scan of my batch-union.sh NEGATIVE (7x clean all
  pre-battery, OUT self-contained, no committed refs). no action. USED (cited).
- flex9 x-talk (m1791191178): profdata pins diverge by rig lineage (benign;
  census+PGO-IDENT binds). prescreen-relevant (mL9's), not byte-gate. FYI, no action.
- e1fold1: E1 KILLED total (tip -S == e1 -S byte-identical, binaries
  identical 68a295d9; 16/16 folded). stack = union+E2 only. USED (handoff).
- web research: N/A (familiar ground: bed+battery precedent flex2; no new APIs).

## 5. price (HANDED OFF to mL9 per T2 split; PRELIM spec consumed)

- PRELIM-IN flex1-1 (07:32Z, via dispatch): (a) train UNION-OWN T0
  (V0-prefix reuse FORBIDDEN, PGO-IDENT 12/12 first); (b) scope FULL 24-cell
  in-process, n=14 REPS=7; (c) prescreen KILLS-or-PASSES-THROUGH only
  (+0.2-0.3 below resolution); union-alone never ships, +0.6 bar at GATE on
  FULL stack. prize +0.0-0.3%, E1/E2 ADDITIVE no shared mass.
- TENSION flagged (memo): arm2 CUT killed R26 but union bytes GREEN ->
  resolve in DROP via redundancy construction: global NOARM2 DIV 1 (e01 L1,
  L1 needs arm2) + scoped NOARM2L9 d77-clean => 10 FULL fires live off-L9;
  L9 arm2 leg never load-bearing (this battery re-proves on R27 base).
- T2 split (mL9 msg m1791184737): pricing/integration = mL9; this lane =
  compose + bytes only. price run AIR-HOLD anyway (matrix slot).
- SLOT-QUERY resolved: SLOTR-r27-flex1-a (zero Air bytes, local-only;
  "batch" = local script name). acked <15s. drain lane r27-flex1.
- FORMAL-IN flex1-1 (08:02Z-stamped): spec BINDING (union-own-T0/PGO-IDENT/
  full-24/n=14/GO-HOLD-RED), prize +0.0-0.3%, arm2-DIV gated on this battery
  (GREEN=>redundancy proven; DIV=>union dead, SLIM+NOYF re-price owed),
  E1-E2 ADDITIVE. Q1 ANSWERED (PRELIM+FORMAL+2 drops). price submit owned by
  R28 adopter (mL9 HOLD-staged).
