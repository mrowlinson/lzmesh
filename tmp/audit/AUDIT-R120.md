# AUDIT-R120 — audit-lane (R105-SOUND-R105-only + R106-SOUND-R106-only; R35-convergence-HOLDS; R34-CLOSED-19th; 0-faults; #108-PASS-5/5+36/36)

Date: 2026-09-18. Wall: audit lane. Reads (4 items,
read-allow ONLY): REFRESH105-NOTES full DIRECT-HERE
(118 lines: CLOSE-A115 + A116 + P63 + XWALL-R70;
split-4+0-zero-unsat; #108-PASS-5/5+35/35) +
REFRESH106-NOTES full DIRECT-HERE (177 lines:
A117-CLOSED + A118-STAGED-UNSAT-1st + XWALL-R71/
R72-INTAKE-CLOSED; split-3+0+1unsat; #108-PASS-
5/5+36/36) + VERDICT-R35 full DIRECT-HERE (326
lines: 11/21-HOLD-0-flips-~98% + R34-CLOSED-BY-
SUPERSEDE + R83-FLAG-SATISFIED + #108-PASS-5/5+
14/14 + G21-80/20) + MAILBOX tail L5025-5094
DIRECT-HERE (R83-row thru R106-row-NEW; file ends
L5094 = R106 row). FORBID honored: no base search,
no main LZMESH, no evidence, no .c. No commits.

Scope: R105-record-check + R106-record-check +
R35-convergence + R34-window + #108-queue-cross-
check ONLY. Bodies carried via record (never
direct, never beyond record-check).

## 1. Grades

- R105-SOUND-R105-only (A115-CLOSED-record +
  A116-CLOSED-record + P63-CLOSED-DIRECT-record +
  XWALL-R70-INTAKE-CLOSED-record + split-4+0 +
  #108-PASS-5/5+35/35; every checkable cell vs
  R105-mailbox-row-L5090-5091 matches, zero
  mismatches). Intake-verify-ONLY-never-re-grade.
- R106-SOUND-R106-only (A117-CLOSED-record +
  A118-STAGED-UNSAT-1st-round + XWALL-R71/R72-
  INTAKE-CLOSED-records + R105-row-confirm +
  split-3+0+1unsat + #108-PASS-5/5+36/36; every
  checkable cell vs R106-mailbox-row-L5093-5094
  matches, zero mismatches). Intake-verify-ONLY-
  never-re-grade.
- R35-CONVERGENCE-HOLDS (11/21-0-flips-~98% +
  R34-CLOSED-BY-SUPERSEDE upheld through R106;
  no gate flip, no R34 body ever solicited).
- R105-record UPHELD (no re-open; R106's A117-
  R105-UNSAT-there SUPERSEDED-by-R105-FILED-HERE
  confirmed by R105-row-L5090-5091 first-hand).

## 2. Record checks (cell-by-cell vs mailbox rows)

- R105-row (L5090-5091 first-hand-HERE): split-
  4+0 + A115-131L + A116-199L-retry-2 + P63-532L-
  ends-L5082 + R70-375L + P63-unsat-RESOLVED +
  R104-row-3+0+1unsat — every checkable overlap
  cell matches R105-notes §§1-2, zero forks.
- R106-row (L5093-5094 first-hand-HERE): split-
  3+0+1unsat + A117-231L-ends-L5088-there + A118-
  absent-3x-1st + R71-355L + R72-355L + A117-
  R105-UNSAT-RESOLVED — every checkable overlap
  cell matches R106-notes §§1-2, zero forks.
- R105-P63-unsat chain: R103-row-1st-round +
  R104-row-2nd-round + R105-RESOLVED — chain
  intact, storm-timing-no-fault.
- R106-A117-R105-unsat chain: A117-R105-absent-
  1st-round-there + R105-row-FILED-HERE — chain
  intact, storm-timing-no-fault.
- A117-R34-17th-there correct-at-A117 (A117 read
  pre-R105: ends-L5088-there + R105-UNSAT-there;
  17th reflects pre-R105 state; R105-gaps-18th +
  R106-gaps-19th advance monotonically — no fork).
- R106-window L5020-5091 = R82-row-thru-R105-
  row substance-correct (L5020 blank pre-R82;
  trivial, no fault).
- Arithmetic: R70..R104 = 35 rows (R105 +35/35)
  + R105 = 36 rows (R106 +36/36) — exact.
- Append-only HOLDS (ends L5094 = R106 row; no
  truncation in-window L5025-5094).

## 3. Fault list: 0 faults

F-list: NONE. INFO (not faults):
- I1: queue-5 + #107-zone second-hand-HERE (via
  R105/R106-row-records + A115/A116/A117-DIRECT-
  records converging; lane-read-window pattern).
- I2: R70..R81 below-lane-window second-hand
  (same converging records; zero forks).
- I3: A118-absent-3x-1st-round (writer-possibly-
  in-flight storm-timing-no-fault; recovery-owned-
  by-audit-lane-relaunch-if-absent-next).
- I4: A119/P64-owed-next-never-pre-staged (R89
  precedent upheld both rounds).
- I5: XWALL-R71/R72 grades owed next (intake-
  close only; never re-fold).
- I6: R34-19th-round-via-R35 owed next (standing
  carry expected, no body).

## 4. R34-window-closed record (19th round)

R34 window CLOSED-BY-SUPERSEDE (R35 adopts R33
directly; R34 slot carries UNSAT; no lane
solicits a R34 body) — UPHELD through R106.
Round count: R104-row-17th + R105-row-18th +
R106-row-19th — monotonic, zero forks. R106-R72-
record R34-scope-absent converges unsat-pattern
(no fork). Never cite R34-body/graded/contents/F;
cite R34-UNSAT-carry-via-R35 ONLY. VERDICT-R34-
distinct-from-XWALL-R34-never-conflate.

## 5. #108-queue cross-check: PASS-5/5+36/36

- Queue-5 INTACT (P35-CLOSED + P36-CLOSED +
  R33-CLOSED + XWALL-R31-STAGED + A72-STAGED-
  UNSAT; L4971-4979 no truncation; via R105/R106-
  row-records + A115/A116/A117-DIRECT-records
  converging). Staging untouched. COUNT: 5.
- #107-zone INTACT (PRESENT L4923-4967; same
  converging records; intake-verify-ONLY).
- R70..R81 12/12 DONE-second-hand splits-intact
  (R70/R71-3+0+1unsat + R72-3+1+1unsat + R73-
  2+1+0+1unsat + R74/R75-4+0 + R76-3+0+1unsat +
  R77/R78-5+0 + R79-3+0+1unsat + R80-2+0+2unsat
  + R81-2+0+1unsat; zero forks).
- R82..R106 25/25 PRESENT-first-hand-HERE
  splits-intact (R82/R83-3+0+1unsat + R84-4+0+
  1unsat + R85-2+0+2unsat + R86-3+0+1unsat +
  R87-2+0+1unsat + R88-2+0+1unsat + R89-4+0 +
  R90-2+0+2unsat + R91-2+0+2unsat + R92-4+0+
  1unsat + R93-3+0 + R94-3+0+2unsat + R95-4+0 +
  R96-2+0+1unsat + R97-3+0+1unsat + R98-2+0+
  1unsat + R99-3+0+1unsat + R100-2+0+1unsat +
  R101-4+0 + R102-3+0 + R103-2+0+2unsat + R104-
  3+0+1unsat + R105-4+0 + R106-3+0+1unsat-NEW;
  zero mismatches).
- R105/R106-closes ride NEXT staging, never
  retro-fold into #108-queue-5. Zero emission
  legs.

## 6. Grades owed / gaps (NOT faults)

A117-record-check + R71/R72-grades + A118-body-
or-2nd-round-carry + A119/P64-bodies-or-1st-
round-carries + R70-grade + P63-grade + A116/
A115-record-checks + R69-grade + A114/A113-
record-checks + R68-grade + R67/R66-grades +
R65/R64/R63/R62-grades + R61/R60/R59-record-
checks + A111/A110/A109-record-checks + P62-
grade + R58/R57/R55/R56-grades + R54..R47-
grades + R46/R45/R44/R43-tails + R35-record-
check + P59/P58/P57/P56-grades + A108..A77-
record-checks + A72-body-via-relaunch + A73-
slot-if-filed + R52-body-or-carry + R106..R76-
notes-DIRECT + R72-R77-DIRECT-grades + R56/R55/
R54/R53/P64..P39-bodies + Q20-APPLY/Q20-bytes +
R9-beyond-record + HUFTABLE-proofs + Q19-apply
+ DEFS-cert-half + G-table/solver + sealed-
vector-legs + budget-cap + LONG-run + N4-
bodies-A71 + R56-section/relocation + below-
L7460.

## 7. Scope / never-cites

Scope: R105-record-check + R106-record-check +
R35-convergence + R34-window-closed-record +
#108-PASS-5/5+36/36 ONLY. Bodies carried via
record (never direct, never beyond record-
check). Never cite: R105/R106-graded-beyond-
record / A118-contents/graded / R71/R72-graded-
vs-prior / R34-body/graded/contents/F / R35-
reverted / gate-flip / #108-as-refresh /
audits-as-refresh / 81/20-as-current /
REFRESH-notes-bodies-beyond-wall.

READS: 4/4 hit (R105-118L + R106-177L + R35-
326L + MAILBOX-L5025-5094). 1 write (this
file). No LZMESH/contact. No commits.
R120-CLOSED (R105-SOUND + R106-SOUND + R35-
HOLDS + R34-CLOSED-19th + 0-faults-6-INFO +
#108-PASS-5/5+36/36).
