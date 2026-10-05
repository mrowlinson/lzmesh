# PRE-REG-R27-ML9 v1 (flagship-B mL9e; T1 dual-L0 locus + T2 union/sub-site + T3 mL5e watch)

lane: r27-mL9 | filed: 2026-10-05T07:25Z | ZERO Air bytes (no push/submit).
base: 2b7238fd4 | branch: lanes/r27-r27-mL9.

## rules

- no re-gate (V0 banked n=35 both rigs R23/R25; tip == R26 tip; verify md5
  3fec8aa3/0dae2df4 pre-burn). runscan/scan-micro/P3/arm-cut/M2/diet-in-PGO/
  R1m/D1-add CLOSED-EVER (never rebuild).
- T1 B-pre: P2b unroll_count(2) then P2c unroll_count(4) on i+=8 emit loop
  (ADD1 rank-2 family "try 2, then 4"; count(1) killed-null does not kill
  2/4). warmed k=7 veh-vs-pert n=14 each, serial. GREEN iff mL9e-delta
  >=+0.3 + mL0e-delta >=+2.0 + tL0e-delta >=+1.0 + 0 other slower +
  falsifier clean (SAME v1 rule as R26 B-pre; single-L0 movers veto).
  new-locus burns (if memo Q1 names one): same rule, memo-gated.
- T2 A-pre: h3fact+E1+E2 union ONLY IF local re-price (counts/-S, ZERO Air)
  shows >=+0.6-plausible; EXPECTED fails (ADD1: <<+0.6) -> A = memo-steered
  parse-diffuse sub-site vehicle (Q-2, from M4 +2-wins-68 ledger), base-vs-A
  std n=14. GREEN iff mL9e >=+5.2 SEP + 0 slower + L5 held + falsifier clean.
  do NOT burn Air on a union priced below +0.6-plausible.
- GATE n=35 (best GREEN, A-tiebreak): full narrowed bar (>=5 SEP flagship +
  0 slower ALL affected cells + layout-perturb PASS + L5 + falsifier +
  bytes + both conventions quoted) -> SHIP. else HOLD.
- T3 mL5e watch: ZERO-burn data filing (run-level analysis of banked PGO
  TSVs + R27 matrix watch vs Q1-Q2 tripwire). never a burn.
- rigs: A std / B warmed k=7 (knob x4 pre-burn, pin 553c853d). REPS=7
  everywhere. primary + drop-1; L0 rule 1/2; falsifier armed; forbidden:
  drop-k, re-runs, swaps. pp rel+gap-share (R27 anchor via matrix).
- bytes: prescreen on IDENT+units+smoke+-S (tiers in flight disclosed);
  gate needs FULL/HOLD/FRESH/d77 NEW=0 + TRUE-scalar units on PGO binary.
  E1/E2/union: L0-inert proof COMPLETE (garnish1 G + ADD1). P2b/P2c locus
  carve-out (measured, never proof).
- cap 5 total burns. GATE on Air slot AFTER tL5d (queued behind).

## consumes

- RULING-L0-DROP1-ENCODE + RULING-PGO-SHIP + LANE-R26-ML9 + ADD1 (R26) +
  garnish1 + h3bed1/scanbed1 + matrix-1/matrix-2 (R26) + QUESTION-r27-mL9-1.
