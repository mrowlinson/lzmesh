# T5-RIDERS-R9 — clerk re-grade (v12-PASS + Q41-UNTESTED folded; R3/R4/R5/R6 open)

Basis: T5-RIDERS-R8 (R1/R2-struck, u34-CLOSED, R3/R4/R5/R6-open) + SPEC-VERIFY-R9
(v12-PASS dual-closed: SPECFINAL-v12 + V2-V3-MAP-v12 PASS, S3.11 S-curve READY
lane-side) + U34-Q41-LOG (Q41 S3.11 6-UNTESTED) + MAILBOX tail (#107-refresh +
#108 R157..R166 rows; file ends L5307; #110-staging T5-RIDERS-R5-NEW +
#111-staging T5-RIDERS-R7-NEW carried).
Wall: read-allow 4 inputs only. No main-LZMESH. No evidence. No .c. No commits.

## Fold-ins (new this round, net-0 on strikes)

- F1 v12-PASS (SPECV9): spec-final lane closes S3.11 S-curve READY (dual-PASS
  v12 + map-v12). ZERO T5 execution legs — theory/bytes-filed, no runs. Lifts
  no rider bar by itself. R3/R4/R5/R6 bars all demand run bytes or port bytes;
  v12 supplies neither. Recorded, never cited as rider evidence.
- F2 Q41-UNTESTED (S3.11 status): u34 probe lane reports Q41 S3.11 6-UNTESTED.
  No contradiction with F1 (spec-READY-lane-side vs probe-unverified = distinct
  lanes, both-stand). Folds as S3.11-incomplete corroboration of R6
  fallback-only posture. Lifts nothing; sharpens R6 lift item.
- F3 mailbox tail: #110-staging carries T5-RIDERS-R5-NEW; #111-staging carries
  T5-RIDERS-R7-NEW. Both converge (staging-not-grade, no fork). R9 is latest
  clerk record; R5/R7 staging carries stand as filed. Mailbox adds zero T5
  run legs (triage/audit/publish/derivation rows only). #53/#58 STANDS (no wrap
  probes anywhere in-window; credit ONLY M23-T6-7/7).

## Grades (R1/R2-struck hold; R3/R4/R5/R6 open — evidence allows zero strikes)

- R1 R-U18S — STRUCK (HOLDS). TWIN 194/194 identical + 934/0/20/6 EXACT both
  vendors (R8 basis). F1/F2/F3 add zero T5 legs; no reopen. Never re-grade.
- R2 R-COMP — STRUCK (HOLDS). COMP-R8 45.2% EXACT + no-drift (R8 basis).
  F1/F2/F3 add zero T5 legs; no reopen. Never re-grade.
- R3 R-HUFTABLE — OPEN N3-BLOCKED (HOLDS). F1 no-lift (S3.11 S-curve ≠ S52-port
  HUFTABLE proof). F2 no-lift (untested ≠ bytes). Lift: S52-port vent bytes
  (single concrete run evidencing port-shape acceptance).
- R4 R-ORACLE — OPEN S52-BLOCKED (HOLDS). F1 no-lift (spec-only, no T5 run).
  F2 no-lift. Lift: S52-port bytes + spec-leg-ADOPTED (one port-shape run tied
  to adopted spec text).
- R5 R-LONG — OPEN N4-CLOSED (HOLDS). F1 no-lift (S-curve theory ≠ tile-128
  1MiB run). F2 no-lift. Lift: tile-128 1MiB T5FULL FROZEN-witnessed run
  (single concrete execution under freeze).
- R6 R-Q15R — OPEN N6-BLOCKED (HOLDS, sharpened by F2). Q41-UNTESTED confirms
  S3.11 probe work incomplete → fallback-only posture CORRECT, never primary.
  Lift: standalone Q15-preferred probe first; Q15R fires ONLY-if-still-unrun
  (single gating decision, not a run).

## Gaps (owed next)

- G1 T5 execution legs: zero runs in-window (R3/R4/R5 bars all need bytes).
- G2 Q41 S3.11 6-UNTESTED → probe lane owns (u34; never a T5 leg).
- G3 v12 verdict-grade fold rides next-verdict (SPECV9-owed: verdict + map
  double-check + no-stale-cite sweep).
- G4 R-Q15R gating decision rides Q15-standalone outcome (R6 lift).
- G5 #53/#58 + L0 posture carries (e00 LANE-OUT; M23-T6-7/7 only credit).

READS: 4/4 hit (T5-R8, SPECV9, Q41-LOG, MAILBOX tail L5278-5307 + #107-zone/
#110/#111-staging via tail carries). Zero other reads. 1 write (this file).
No LZMESH/ contact. No commits.
