# AUDIT-R128 — R109-SOUND + R110-SOUND (full scope, both filed) + R35-convergence + R34-window-closed + #108-queue cross-check

Date: 2026-09-18. Lane: audit. Reads (4 items, read-allow ONLY):
REFRESH109-NOTES.md full DIRECT-HERE (195 lines: A122-CLOSED + P64-CLOSED-DIRECT +
XWALL-R75-INTAKE-CLOSED + A123/P65-STAGED-UNSAT-1st + split-3+0+2unsat + R34-21st +
#108-PASS-5/5+39/39) + REFRESH110-NOTES.md full DIRECT-HERE (215 lines: A123-CLOSED +
A124-CLOSED + XWALL-R76-INTAKE-CLOSED + P65-CLOSED-DIRECT + split-4+0 + #108-PASS-5/5+
40/40 + 0-faults-6-INFO) + VERDICT-R35.md full DIRECT-HERE (326 lines: 11/21 HOLD
0-flips ~98% + R34-CLOSED-BY-SUPERSEDE + #108-PASS-5/5+14/14 + G21-80/20) + MAILBOX
tail DIRECT-HERE (L5080-5106: R102..R110 rows first-hand; R109-row L5102-5103 +
R110-row L5105-5106; file ends L5106 = R110 body). FORBID honored: no base search,
no main LZMESH, no evidence, no .c. No commits.

Scope: R109-grade + R110-grade + R35-convergence-recheck + R34-window-closed-record +
#108-queue-cross-check ONLY. Intake/record-verify-ONLY-never-re-grade bodies beyond
record. R109/R110 windows CLOSE HERE (never re-open); R108-window CLOSED (never
re-grade).

## 1. Verdicts

- R109-SOUND-R109-only (A122-close + P64-close + R75-intake + A123/P65-stage-1st +
  R108-row-NEW-verify + #108-PASS-5/5+39/39; split-3+0+2unsat EXACT; R109-row
  L5102-5103 first-hand-HERE converges notes every checkable cell: A122-190L +
  P64-513L-ends-L5091-superseded-by-L5100 + R75-306L-ends-L5016-superseded-by-L5100
  + A123/P65-absent-3x-1st + R108-P64-unsat-RESOLVED + gaps-chain. Zero forks.
  R109-CLOSED (window never re-open)).
- R110-SOUND-R110-only (A123-close + A124-close + R76-intake + P65-close; split-4+0
  EXACT-never-bare-4; R110-row L5105-5106 first-hand-HERE converges notes every
  checkable cell: A123-203L-resolves-R109-unsat + A124-290L-first-close-R109-absent-
  3x-there-superseded-by-R109-filed + R76-493L + P65-700L-retry-2-resolves-R109-
  unsat-sibling-not-recovery + R109-row-reverified-L5102-5103 + gaps-chain. Zero
  forks. R110-CLOSED (window never re-open)).
- R35-CONVERGENCE-HOLDS (11/21 HOLD 0-flips ~98% + G21-80/20 + #107-carry + #108-
  staging-not-refresh; R109 carries via A122-record + P64-NO-11/21-zero-flips-vs-
  P63 + R108-row; R110 carries via A123/A124-records + P65-NO-11/21-zero-flips-vs-
  P63 + R109-row. Zero gate flips either round. Verdict-immune).

## 2. Faults: 0 + INFO

- F1..Fn: NONE. Zero faults.
- I1 (R34-count-pair R109-21st vs R110-22nd-owed): R109 records R34-21st-round-HERE
  (R108-gaps-owed-21st + A122-19th converging via R35-carry; A-lag-no-fork); R110
  gaps carry R34-22nd-round-via-R35. Sequential advance, no fork. Convention-check
  rides next audit.
- I2 (A123-R34-21st-vs-A124-R34-20th inverted pair, R110-carried): UPHELD-as-flagged-
  no-fault either side (A123 advances 20th->21st; A124 upholds 20th-HERE 21st-owed-
  next). No fault. Convention-check rides next audit.
- I3 (P65-R34-list-slip 20th-skipped + 532-vs->1772 COUNT-TENSION, R110-carried):
  INFO-no-fault; P65-correct-at-P65 otherwise. Count-check rides next-verdict
  (merger owns).
- I4 (A119-count-tension + R73-P55-line-tension, R110-carried): UPHELD-as-flagged-
  no-fork via A123/A124 converging. Grades ride next with R73-body.
- I5 (lane-read-window HERE): queue-5 + #107-zone second-hand via R109/R110-row-
  records + R109/R110-notes-DIRECT-records converging; R102..R110 rows first-hand
  HERE. Zero forks either leg.
- I6 (unknowns): A125/P66-bodies + A122/A123/A124-record-checks + P64/P65-grades +
  R75/R76-grades + below-L5080-bodies; never cite contents.

## 3. R34-window-closed record: 22nd-round-owed-via-R35

- R34 body NEVER landed, NEVER graded, NEVER cited beyond unsat-record — honored
  both rounds. Window CLOSED-BY-SUPERSEDE (R35 adopts R33 directly; no lane
  solicits R34 body) upheld via R35-DIRECT + R109-record (21st-HERE) + R110-record
  + R109/R110-row-records converging. Count: 22nd-round-owed-next-via-R35.
  Expect standing carry, no body. Verdict-immune.

## 4. #108-queue cross-check: PASS-5/5+40/40-HERE

- Queue-5 INTACT-second-hand (P35-CLOSED + P36-CLOSED + R33-CLOSED + XWALL-R31-
  STAGED + A72-STAGED-UNSAT; L4971-4979 no truncation; via R109/R110-row-records-
  first-hand-HERE + R109/R110-notes-DIRECT-records converging per lane-read-
  window). COUNT: 5. Staging untouched.
- #107-zone INTACT-second-hand (PRESENT L4923-4967; via R109/R110-row-records +
  notes-carry-records converging same-substance-no-fork; intake-verify-ONLY,
  never re-fold).
- R70..R88 19/19 splits-intact-second-hand (via R109/R110-row-records + notes-
  DIRECT-records; zero forks): R70/R71-3+0+1unsat + R72-3+1+1unsat + R73-2+1+0+
  1unsat + R74/R75-4+0 + R76-3+0+1unsat + R77/R78-5+0 + R79-3+0+1unsat + R80-2+0+
  2unsat + R81-2+0+1unsat + R82/R83-3+0+1unsat + R84-4+0+1unsat + R85-2+0+2unsat +
  R86-3+0+1unsat + R87/R88-2+0+1unsat.
- R89..R110 22/22 PRESENT-first-hand-HERE L5042-5106 splits-intact (re-verified
  cell-by-cell against own reads): R89-4+0 + R90/R91-2+0+2unsat + R92-4+0+1unsat
  + R93-3+0 + R94-3+0+2unsat + R95-4+0 + R96-2+0+1unsat + R97-3+0+1unsat + R98-2+
  0+1unsat + R99-3+0+1unsat + R100-2+0+1unsat + R101-4+0 + R102-3+0 + R103-2+0+
  2unsat + R104-3+0+1unsat + R105-4+0 + R106/R107/R108-3+0+1unsat + R109-3+0+
  2unsat + R110-4+0-NEW. Zero mismatches.
- R109-row-confirm: PRESENT L5102-5103 first-hand-HERE, split-3+0+2unsat intact;
  A123-unsat + P65-unsat RESOLVED-at-R110. R109-CLOSED-first-hand.
- R110-row-confirm: PRESENT L5105-5106 first-hand-HERE (file ends L5106 = R110
  body), split-4+0 intact. R110-CLOSED-first-hand.
- #108-PASS-5/5+40/40-HERE (queue-5 + R70..R109-40-rows; R110-row is the closer,
  not a queued audit row; +0-vs-R110-40/40 same-count-reverified-HERE). Zero
  emission legs. R110-closes ride NEXT staging, never retro-fold into #108-
  queue-5.
- Append-only HOLDS (ends L5106 = R110 body; no truncation in-window L5080-
  5106).

## 5. Grades owed / gaps (NOT faults)

A125/P66-body-or-1st-round-carry-next-never-pre-staged + A122/A123/A124-record-
checks + P64/P65-grades + R75/R76-grades + R74-grade + A121/A120-record-checks +
R73-grade + A119/A118-record-checks + R72/R71-grades + R70-grade + P63-grade +
A116/A115-record-checks + R69-grade + A114/A113-record-checks + R68-grade +
R67/R66-grades + R65/R64/R63/R62-grades + R61/R60/R59-record-checks + A111/A110/
A109-record-checks + P62-grade + R58/R57/R55/R56-grades + R54..R47-grades + R46/
R45/R44/R43-tails + R35-record-check + R34-22nd-round-via-R35 + P59/P58/P57/P56-
grades + A108..A77-record-checks + A72-body-via-relaunch + A73-slot-if-filed +
R52-body-or-carry + R110..R76-notes-DIRECT + R72-R77-DIRECT-grades + R56/R55/R54/
R53/P66..P39-bodies + Q20-APPLY/Q20-bytes + R9-beyond-record + HUFTABLE-proofs +
Q19-apply + DEFS-cert-half + G-table/solver + sealed-vector-legs + budget-cap +
LONG-run + N4-bodies-A71 + R56-section/relocation + below-L7460.

## 6. Scope / never-cites

Scope: R109-grade + R110-grade + R35-convergence + R34-closed-record + #108-PASS-
5/5+40/40 ONLY. Bodies carried via record (never direct, never beyond grade).
Never cite: R109/R110-graded-beyond-record / A122/A123/A124-contents / P64/P65-
reverted / R75/R76-graded / R34-body/graded/contents/F / R35-reverted / gate-flip
/ 99%-bare / P0-closed-bare / audits-as-refresh / #108-as-refresh / 81/20-as-
current / 79-or-earlier-current.

READS: 4/4 hit (R109-195L + R110-215L + R35-326L + MAILBOX-L5080-5106). 1 write
(this file). No LZMESH/contact. No commits. AUDIT-R128-CLOSED (R109-SOUND +
R110-SOUND + R35-HOLDS + R34-22nd-owed + #108-PASS-5/5+40/40 + 0-faults-6-INFO).
