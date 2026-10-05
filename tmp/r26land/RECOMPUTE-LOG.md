# tmp/r26land/RECOMPUTE-LOG.md (r26-land: every landed number re-derived first-hand)

base: lanes/lane-4 @3acc740e6. tools: hunter-committed port/bench/cmp.py +
matrix tmp/matrix-r26/recompute26.py (md5 1c2551f3, R5/R7/R9-R25 verbatim) +
land python (gap-share/plateau). outputs in this dir + NVME waves/r26-land/
(recompute/, tiers/, bins/).

## tL5d 18/18 EXACT (diff-clean vs lanes/r26-tL5d cmp files)

- G1 std x3 (ab-gate/ab-{code,stack,stackW}): EXACT. code tL5d +4.9% SEP
  n=35 (827.81 [799.75-833.33] -> 868.06 [836.12-874.13]); stack +3.3% OV
  (889.68 [841.75-915.75] -> 919.12 [865.05-931.45]); warmed-primary +1.5%
  OV (905.80 [853.24-929.37] -> 919.12 [872.30-929.37]). tL0e -1.3% SEP-slower
  PRIMARY veto (477.10 [476.19-480.40] vs 483.56 [481.14-484.50], 0/35).
  L0 bank: tL0d +19.5% SEP (1315.79 -> 1572.33).
- G1 drop-1 x3: EXACT. same-cell (tL0e -1.1 SEP-slower persists n=30);
  falsifier clean.
- P1 std x6 (ab/ab-{code-d1,code-full,stack-d1,stack-d3,stack-full,stackW-d1}):
  EXACT. code-d1 +5.0 SEP / code-full -3.4 SEP-slower (FULL KILLED) /
  stack-d1 -0.5 OV / stack-d3 -4.3 OV (D3 RED) / stack-full +0.4 OV /
  stackW-d1 +2.8 OV. L0 +19.5 x5 d1/full arms.
- P1 drop-1 x6: EXACT. code-full-d1 -3.5 SEP-slower (same-cell kill).
- pp land (R26 apple tL5d 1524.39): code +4.9pts / +2.6pp; stack +3.3 /
  +1.9pp; warmed +1.5 / +0.9pp. ( hunter drop quotes +2.8/+2.0/+0.9;
  convention differs, immaterial: bar missed by ~3.5 rel-pts regardless.)
- bar (>=5 SEP flagship + 0 slower): flagship +1.5 OV + primary veto ->
  HOLD d1 stands.

## mL9 2/2 EXACT (diff-clean vs lanes/r26-mL9 cmp files)

- B-pre std+d1 (ab-pertpre-P3/): EXACT. mL9e DELTA +2.4 OV (mixed 112.31
  -> 115.06; text +2.6 OV); mL0e +5.5 SEP (373.73 -> 394.46); tL0e -1.0 OV
  wrong-way (469.04 -> 464.27, need +1.0). 0 SEP-slower (grep x2). RED:
  P3 KILLED (3rd locus lesson: mL0e/tL0e diverge).
- pp: rel-only (pert-vs-veh deltas; R26 anchor 296.21 N/A). no gate-eligible
  vehicle existed (A no-vehicle, C no-candidate) -> HOLD.

## matrix VALUES-IDENTICAL 24/24 + PGO IDENTICAL 24/24

- recompute26.py re-run on branch ev: MATRIX diff-clean (WARN path-prefix
  normalize) 23/1, top-6 enc order identical, 24/24 UNMOVED. PGO via land
  shim (matrix/{port,apple} -> bbase/bnew): diff-clean 5/19.
- cmp-pgo.txt read first-hand: 5 SEP all opt-faster (+10.2/+4.7/+4.1/
  +7.9/+8.2); negatives all OV (tL0e -1.3 / mL0e -2.5 / L0decs) ->
  0 SEP-slower (17th straight). mL5e OV +5.1 (141.31 < 142.21 overlap
  0.90, suspect-opt:run5; noise mirror of mL9e R24->R25 flip).
- DIV-lines (this dir): 30 datalines md5 5d68b09c == R12-R25 pin EXACT,
  file-identical to R25. d77 forensics findings md5 6aa36424 == R25 SAME 90.
- SHIP-CONFIRM: tL5d PGO bnew 896.06 (841.75-922.85) vs R24 gate 896.06
  (842.89-924.56): median EXACT, inside; rel +0.0% / gap-share +0.0pp.
  tL9d tip 825.08 (803.86-836.12) vs R25 818.33 (778.33-836.12): rel +0.8%
  / +0.4pp, median inside, bands overlap. ( rank-table delta column quotes
  +0.5pp = rounded-table arithmetic (-46.5 minus -47.0); full-precision
  +0.44pp; disclosed, immaterial.)
- HOLD reconfirm: B1B2a tip 827.81 vs R25 825.08: +0.3/+0.2pp UNMOVED
  (banked 925.93 > 833.33 band top, HOLD stands). V0 mL9e 112.56 vs R25
  112.01: +0.5/+0.2pp (banked V0-warmed 119.39 above tip band, HOLD stands).
  gap-share = dport/R26-apple (matrix LANE convention), verified x3.
- L5 tip: tL5e 105.91 (+0.2) / mL5e 140.37 (-0.1) / tL5d 827.81 (+0.3) /
  mL5d 1602.56 (+1.3) vs R25 RANKING — all UNMOVED, medians inside.
- drop-1: PGO 8/16 (tL0e -1.2 SEP-slower flagged NOT-veto per RULING rule 1,
  std primary clean); matrix 0 flips (23/1 both ways). plateau 119.31
  re-derived (rep-ramp 114.16 117.59 118.20 115.15 118.26 119.11 119.50,
  top-2 avg; R25 119.53).

## prereg/witness calls (land judges)

- witnesses (dispatcher sha256-8 of drop files): 643a6ac4 (mL9-prereg1) /
  0d50ad8c (tL5d-prereg1) / de17ab9d (tL5d-prereg2): ALL MATCH first-hand.
- mL9 v1: prospective PASS (filed 20:10EDT pre-data, B-pre NOT memo-gated,
  A/C gated; A no-vehicle + C no-candidate honored, 0 unauthorized burns).
- tL5d v1: prospective PASS (P1 selection rules pre-declared). v2 (filed on
  P1, BEFORE G1 bytes): ACCEPTED for HOLD/bank (disclosed, R25 precedent;
  G1 prospective at filing). selection compliant (full vetoed by own
  SEP-slower -> d1; warmed primary justified: 0-slower + lift).
- G1-admission "0 slower" reading: applies to selected-vehicle (d1) legs,
  all clean; outcome HOLD moots ship-path strictness. prescreen-REPS-match-
  gate HELD (REPS=7 P1 + G1 x2 hunters). L0 primary-veto APPLIED (warmed
  tL0e -1.3 -> HOLD). layout-perturb UNRUN with cause (0 ship claims).

## bytes (land tree = tip, zero src delta)

- pins enc 3fec8aa3 / dec 0dae2df4 EXACT (md5 lzmesh_enc.c / dec.c).
  port_cli land-built md5 525d6c8a == matrix TRUE-default pin prefix.
- -S: enc __text 234360 / insn 58590 / bl 1022 (== R23-R25); dec 21928 /
  5482 / 40; u37_parse 14572 / u37_build 2627 (== R24-R25). recipe: size -m
  + otool -tv tab-pattern + bl + per-fn spans.
- units default 1076 PASS / 6 XFAIL / 6 XPASS / 0 FAIL rc0 (port_cli built
  first; log land-unit-default.log). smoke default 1232/0 PASS vs
  land-built oracle_probe (log land-smoke.log).
- tiers (gate arm tip-vs-tip) + scalar set: summaries filed in this dir
  (land-*-summary.json) + logs NVME. (see LANE sec3 for verdicts)
- hunter bytes re-verified: mL9 P3 10/10 summaries PASS (branch
  port/results/r26mL9-p3/) + units 1076/0 x4 (branch logs, tallied); tL5d d1 10/10
  tiers div 0 (NVME, HOLD/FRESH/FULL/FULLEX/D77 x default+scalar) + units
  d1-vs-tip identical-logs 1067/0 (own harness scope; land scope 1076);
  matrix gate 0 NEW x4 (branch) + forensics byte-identical R25 (HOLD
  28e88582 / FRESH c67cba34 / d77 6aa36424 SAME 90, cmp-verified).

## L5-neutrality (load-bearing): HELD, 9th round

- G1 d1 legs: L5s OV-or-tied, 0 L5 SEP-slower (only veto tL0e, not L5).
  B-pre L5s all OV (-0.0/+2.1/+1.2/-0.7/+0.0/+0.0). matrix L5 UNMOVED.
  PGO L5 SEP/OV-faster (tL5e +4.7 SEP / mL5e +5.1 OV / tL5d +7.9 SEP /
  mL5d +9.3 OV). killed full-vehicle L5 SEP-slower disclosed (correctly
  HOLD, unmerged). layout-perturb UNRUN with cause (0 ship claims).
