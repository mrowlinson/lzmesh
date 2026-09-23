# AUDIT-R121 — audit-lane (R106-SOUND + R107-SOUND; R35-convergence-HOLDS; R34-CLOSED-19th; 0-faults; #108-PASS-5/5+37/37)

Date: 2026-09-18. Wall: audit lane. Reads (4 items,
read-allow ONLY): REFRESH106-NOTES full DIRECT-HERE
(177 lines: A117-CLOSED + A118-UNSAT-1st-stage +
XWALL-R71/R72-INTAKE-CLOSED + R105-row-confirm +
split-3+0+1unsat + #108-PASS-5/5+36/36) +
REFRESH107-NOTES full DIRECT-HERE (201 lines:
A118-CLOSED + A119-CLOSED + XWALL-R73-INTAKE-
CLOSED + A120-UNSAT-1st-stage + R106-row-verify +
R34-19th-carry + split-3+0+1unsat + #108-PASS-
5/5+37/37; LANDED-formal-no-scope-mark-needed) +
VERDICT-R35 full DIRECT-HERE (326 lines: 11/21-
HOLD-0-flips-~98% + R33-basis + P56-fold + A86-
fold + R81/R82/R83-row-intake + R34-UNSAT-carry-
x4 + R34-window-CLOSED-BY-SUPERSEDE + R83-FLAG-
SATISFIED + G21-80/20) + MAILBOX tail L5020-5097
DIRECT-HERE (R82-row thru R107-row-NEW; file ends
L5097 = R107 body; R105-row L5090-5091 + R106-row
L5093-5094 re-verified intact). FORBID honored: no
base search, no main LZMESH, no evidence, no .c.
No commits.

Scope: R106-grade + R107-grade + R35-convergence-
check + R34-window-record + #108-queue-cross-
check ONLY. Intake-verify-ONLY-never-re-grade/
fold throughout. Closes ride NEXT staging, never
retro-fold.

## 1. Soundness verdict

- R106-SOUND-R106-only (A117-CLOSED-record +
  A118-UNSAT-1st-stage + XWALL-R71/R72-INTAKE-
  CLOSED + R105-row-confirm + split-3+0+1unsat-
  EXACT + #108-PASS-5/5+36/36). Every checkable
  cell converges mailbox R106-row L5093-5094
  first-hand-HERE: A117-CLOSED (231L, R105-
  UNSAT-there-SUPERSEDED-by-R105-FILED) + R71
  (355L) + R72 (355L) + A118-unsat-1st; R105
  PRESENT L5090-5091 split-4+0 intact with
  RESOLVES-A117-R105-UNSAT. R106-correct-at-
  R106. Window never re-open.
- R107-SOUND-R107-only (A118-CLOSED + A119-
  CLOSED + XWALL-R73-INTAKE-CLOSED + A120-
  UNSAT-1st-stage + R106-row-verify + R34-
  19th-carry + split-3+0+1unsat-EXACT + #108-
  PASS-5/5+37/37). Every checkable cell
  converges mailbox R107-row L5096-5097 first-
  hand-HERE: A118-CLOSED (252L, RESOLVES-R106-
  A118-UNSAT) + A119-CLOSED (180L, R106-
  absent-there-SUPERSEDED-by-R106-FILED,
  count-tension-flagged-no-fork) + R73 (430L)
  + A120-unsat-1st; R106 PRESENT L5093-5094
  split-3+0+1unsat intact with A118-unsat
  RESOLVED-HERE. R107-correct-at-R107. Window
  never re-open.
- R35-CONVERGENCE-HOLDS-11/21-0-flips-~98%
  (R106-notes + R107-notes + R35-basis-DIRECT
  all converge; zero flips claimed anywhere;
  R33-basis + P56/A86-folds + G21-80/20-ACTUAL
  carried intact; no lane asserts a gate flip,
  no 99%-bare, no P0-closed-bare). Verdict-
  immune.
- A119-count-tension (R107-§4) UPHELD-as-
  scoped: A119 claims 35/35 yet lists 12+3+21
  = 36 rows; A118-35/35 (R70..R104) EXACT;
  R105-row-NEW implies 36 at A119. R107
  correctly records-no-fork, A119-correct-at-
  A119 otherwise, tension rides record-only.
  No fault either side; count-36-confirmed-at-
  R106, 37-at-R107.
- R73-P55-694-vs-346-tension (R107-§1)
  UPHELD-as-flagged-no-fork; grade rides next
  with R73-body. No fault.

## 2. Fault list

F: NONE. 0 faults.

INFO (verdict-immune, record-only):
- I1: A119-35/35-header-vs-36-listed-tension
  (see §1; no fork; A119-correct-at-A119).
- I2: R73-P55-line-count-tension-694-vs-346
  (flagged-no-fork; R73-grade-owed-next).
- I3: queue-5 + #107-zone + R70..R81 second-
  hand via converging R105/R106-row-records +
  A117/A118/A119-DIRECT-records (lane-window
  standard; intake-verify-ONLY; zero forks).
- I4: A118-UNSAT-1st-at-R106-RESOLVED-at-R107
  + A119-R106-absent-SUPERSEDED-by-R106-FILED
  (storm-timing-no-fault both).
- I5: ends-line supersedes (L5088→L5091→L5094
  →L5097) all timing-no-fault; append-only
  holds throughout.
- I6: A120-UNSAT-1st-round + A121/P64-owed-
  next-never-pre-staged (per-R89-precedent).

## 3. R34-window-CLOSED-19th record

- R34 body NEVER landed, NEVER graded, NEVER
  cited beyond unsat-record — honored all
  rounds including R106/R107 HERE. Window
  CLOSED-BY-SUPERSEDE (R35 adopts R33
  directly; no lane solicits R34 body).
- Count chain intact: R105-gaps-18th →
  R106-gaps-19th → R107-records-CLOSED-19th
  (A118-18th + A119-18th +1) → R107-row-gaps
  owe-20th-next. Expect standing carry, no
  body, next round records 20th. Verdict-
  immune.

## 4. #108-queue cross-check: PASS-5/5+37/37

- Queue-5 INTACT-second-hand (P35-CLOSED +
  P36-CLOSED + R33-CLOSED + XWALL-R31-STAGED
  + A72-STAGED-UNSAT; L4971-4979 no
  truncation; via R105/R106-row-records-
  first-hand-HERE + A117/A118/A119-DIRECT-
  records converging per lane-window).
  COUNT: 5. Staging untouched; append-only
  holds (ends L5097 = R107 body; no
  truncation in-window L5020-5097).
- #107-zone INTACT-second-hand (PRESENT
  L4923-4967; via R105/R106-row-records +
  A117/A118/A119-carry-records converging
  same-substance-no-fork; intake-verify-
  ONLY, never re-fold).
- R70..R81 12/12 DONE-second-hand splits-
  intact (via R105/R106-row-records + A117/
  A118/A119-DIRECT-records converging; below
  window-HERE): R70/R71-3+0+1unsat + R72-3+1+
  1unsat + R73-2+1+0+1unsat + R74/R75-4+0 +
  R76-3+0+1unsat + R77/R78-5+0 + R79-3+0+
  1unsat + R80-2+0+2unsat + R81-2+0+1unsat.
  Zero forks.
- R82..R107 26/26 PRESENT-first-hand-HERE
  L5021-5097 splits-intact (re-verified
  cell-by-cell against own reads): R82/R83-
  3+0+1unsat + R84-4+0+1unsat + R85-2+0+
  2unsat + R86-3+0+1unsat + R87-2+0+1unsat +
  R88-2+0+1unsat + R89-4+0 + R90-2+0+2unsat
  + R91-2+0+2unsat + R92-4+0+1unsat + R93-
  3+0 + R94-3+0+2unsat + R95-4+0 + R96-2+0+
  1unsat + R97-3+0+1unsat + R98-2+0+1unsat +
  R99-3+0+1unsat + R100-2+0+1unsat + R101-
  4+0 + R102-3+0 + R103-2+0+2unsat + R104-
  3+0+1unsat + R105-4+0 + R106-3+0+1unsat +
  R107-3+0+1unsat-NEW. Zero mismatches.
- Prior passes converge: R106-notes-36/36 +
  R107-notes-37/37 + R106-row + R105-row —
  every checkable overlap cell matches, zero
  forks. #108-PASS-5/5+37/37-HERE (queue-5 +
  R70..R106-37-rows per R107-notes-count;
  R82..R107-26-first-hand extends chain by
  R107-NEW). #108-is-staging-not-refresh;
  R70-R107-are-audit-annotations-not-
  refresh. Zero emission legs.

## 5. Grades owed / gaps (NOT faults)

A118/A119-record-checks + R73-grade (+P55-
tension-resolve) + A117-record-check + R71/
R72-grades + A120-body-or-2nd-round-carry +
A121/P64-body-or-1st-round-carry-next-never-
pre-staged + R70-grade + P63-grade + A116/
A115-record-checks + R69-grade + A114/A113-
record-checks + R68-grade + R67/R66-grades +
R65/R64/R63/R62-grades + R61/R60/R59-record-
checks + A111/A110/A109-record-checks + P62-
grade + R58/R57/R55/R56-grades + R54..R47-
grades + R46/R45/R44/R43-tails + R35-record-
check + R34-20th-round-via-R35 + P59/P58/P57/
P56-grades + A108..A77-record-checks + A72-
body-via-relaunch + A73-slot-if-filed + R52-
body-or-carry + R107..R76-notes-DIRECT +
R72-R77-DIRECT-grades + R56/R55/R54/R53/P64..
P39-bodies + Q20-APPLY/Q20-bytes + R9-beyond-
record + HUFTABLE-proofs + Q19-apply + DEFS-
cert-half + G-table/solver + sealed-vector-
legs + budget-cap + LONG-run + N4-bodies-A71
+ R56-section/relocation + below-L7460.

## 6. Scope / never-cites

Scope: R106-grade + R107-grade + R35-
convergence-check + R34-19th-record + #108-
PASS-5/5+37/37 ONLY. Bodies carried via
record (never direct, never beyond grade).
Never cite: R106/R107-graded-beyond-record /
A120-contents / #108-as-refresh / audits-as-
refresh / 81/20-as-current / 79-or-earlier-
current / R34-body/graded/contents/F / R35-
reverted / gate-flip / 99%-bare / P0-closed-
bare / R71/R72/R73-contents-beyond-record.

READS: 4/4 hit (R106-177L + R107-201L + R35-
326L + MAILBOX-L5020-5097). 1 write (this
file). No LZMESH/contact. No commits.
AUDIT-R121-CLOSED (R106-SOUND + R107-SOUND +
R35-HOLDS + R34-19th + 0-faults-6-INFO +
#108-PASS-5/5+37/37).
