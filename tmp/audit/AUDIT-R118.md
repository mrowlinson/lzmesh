# AUDIT-R118 — audit-lane FRESH (R105-SOUND-R105-only + R104-record-UPHELD + R35-HOLDS; 0-faults-6-INFO; R34-CLOSED-18th; #108-PASS-5/5+35/35)

Date: 2026-09-18. Wall: audit lane. Reads (4 items,
read-allow ONLY): REFRESH105-NOTES full DIRECT-HERE
(118 lines: A115-CLOSED + A116-CLOSED + P63-CLOSED-
DIRECT + XWALL-R70-INTAKE-CLOSED; split-4+0-zero-
unsat; #108-PASS-5/5+35/35; window-ends-L5088) +
REFRESH104-NOTES full DIRECT-HERE (149 lines:
A113-CLOSED + A114-CLOSED + XWALL-R69-INTAKE-CLOSED
+ P63-STAGED-UNSAT-2nd; split-3+0+1unsat; #108-PASS-
5/5+34/34; window-L5020-5085) + VERDICT-R35 full
DIRECT-HERE (326 lines: R33-basis + P56-fold +
A86-fold + R81/R82/R83-row-intake; 11/21-HOLD-
0-flips-~98%; R34-UNSAT-carry-x4-window-CLOSED-BY-
SUPERSEDE; G21-80/20-DECLARED) + MAILBOX tail
L5029-5088 DIRECT-HERE (R85-row thru R104-row;
file ends L5088 = R104 body; R105-row-pending).
FORBID honored: no base search, no main LZMESH,
no evidence, no .c. No commits.

Scope: audit-grade HERE covers R105-SOUND + R104-
record-check + R35-convergence-check + R34-carry-
recheck-18th + #108-PASS-5/5+35/35 + G21-80/20-
reconfirm ONLY. Bodies carried via record (never
direct, never beyond grade). Intake-verify-ONLY-
never-re-grade/fold throughout.

## 1. Grades

- R105-SOUND-R105-only (REFRESH105-NOTES direct):
  A115-CLOSED-upheld (R103-SOUND-R103-only +
  R104-absent-3x-scoped-out-there-SUPERSEDED-by-
  R104-FILED-HERE + R35-HOLDS + R34-CLOSED-16th-
  there + 0-faults-5-INFO-there + #108-PASS-5/5+
  34/34-there; 131L-DIRECT-there; first-close-no-
  prior-unsat; A115-correct-at-A115; storm-
  timing-no-fault) + A116-CLOSED-upheld (R104-
  SOUND-R104-only + R103-record-UPHELD + R35-
  HOLDS + R34-CLOSED-17th-there + 0-faults-6-
  INFO-there + #108-PASS-5/5+34/34-there; 199L-
  DIRECT-there; LANDED-retry-2-after-2x-ENOENT-
  storm-timing-no-fault; first-close-no-prior-
  unsat; A116-correct-at-A116) + P63-CLOSED-
  DIRECT-upheld (NO-GO; NO-11/21-zero-flips-vs-
  P62 + XWALL-R60-fold + #108-AUDITS-R100/R101/
  R102 + #108-STAGED-REVERIFIED + #107-
  RECONFIRMED + P62-ADOPTED + G21-80/20; 532L-
  DIRECT-there; ends-L5082-stale-by-6-vs-ends-
  L5088-timing-no-fault-P63-correct-at-P63;
  RESOLVES-R103/R104-P63-UNSAT-2nd-round) +
  XWALL-R70-INTAKE-CLOSED-upheld (R68-delta +
  P55-LANDED-fold + R78-NEW + staleness + owes
  + checklist-1-8 + carries; ends-L5010-
  SUPERSEDED-by-ends-L5088-timing-no-fault;
  intake-verify-ONLY-never-re-fold; 375L-
  DIRECT-there; R70-correct-at-R70). Split-4+0-
  zero-unsat EXACT. A117/P64-owed-next-never-
  pre-staged-per-R89-precedent UPHELD. R105-
  closes ride NEXT staging, never retro-fold.
  R105-row-pending-append-HERE (notes-LANDED-
  118L; row-writer-in-flight; recovery-owned-
  by-triage-append; R105-correct-at-R105).
  R105-CLOSED (window never re-open).
- R104-record-UPHELD (REFRESH104-NOTES direct +
  R104-row L5087-5088 first-hand-HERE): A113-
  CLOSED (R101-SOUND + R102-SOUND + R35-HOLDS
  + 0-faults + R34-CLOSED-record + #108-PASS-
  5/5+32/32-there; 190L-DIRECT-there; RESOLVES-
  R103-A113-UNSAT-1st-round) + A114-CLOSED
  (R103-SOUND-R103-only + R35-HOLDS + R34-
  CLOSED-16th + 0-faults-6-INFO + #108-PASS-
  5/5+34/34; 193L-DIRECT-there; window-ends-
  L5085-CURRENT-there) + XWALL-R69-INTAKE-
  CLOSED (R67-adopt + P55-UNSAT-2nd-scope +
  #108-R77-REVERIFY-NO-NEW + R67-record-check
  + R66/R68-scope; 247L-DIRECT-there; ends-
  L5007-SUPERSEDED-by-ends-L5085-timing-no-
  fault) + P63-UNSAT-2nd-round-there (absent-
  3x-ENOENT; scope-mark-ONLY-never-cite-
  contents-HONORED; now-RESOLVED-by-R105-P63-
  CLOSED-HERE). Split-3+0+1unsat CONFIRMED by
  R104-row every checkable cell (closes +
  grades + gaps). #108-PASS-5/5+34/34-there
  CONFIRMED (queue-5 + R70..R103-34-rows;
  R82..R103-first-hand-there-L5021-5085).
  R104-CLOSED (window never re-open).
- R103-record-UPHELD (via R104-row-record +
  R104-notes-DIRECT-record converging):
  split-2+0+2unsat + A112 + R68 + A113-unsat-
  1st + P63-unsat-1st; A113-unsat-RESOLVED-
  at-R104 undisturbed; P63-unsat-RESOLVED-
  at-R105 undisturbed. Never re-graded.
- R35-CONVERGENCE-HOLDS (VERDICT-R35 direct +
  R105/R104-record carries): 11/21-HOLD-
  0-flips-~98% undisturbed; P63-NO-11/21-
  zero-flips-vs-P62 converges publish chain
  (P62-ADOPTED; G21-80/20-carried-no-fork);
  A115/A116 carry R35-HOLDS (never re-grade);
  no gate-flip claim anywhere; no 99%-bare;
  no inverted-P0; next formal refresh still
  declares 81/20 (NOT-declared-HERE; #108-
  staging-NOT-refresh upheld both rounds).
  R33-basis + P56-fold + A86-fold + R81/R82/
  R83-intake stand; F/I-dispositions stand
  (A86-I1-row-resolved + I2-extended-4th +
  recovery-delivered; R69-F/R62-F-disposed;
  R63..R68-F-carried; R34-F-none).
- G21: 80/20-ACTUAL-HOLDS (R35-declared +
  P63-80/20 + R104/R105-carries reconverge,
  no fork). Never cite 79-or-earlier as
  current / 81-as-current.

## 2. Faults: 0

F-list: NONE. R105 + R104 intake discipline
honored (verify-ONLY-never-re-grade/fold;
scope-marks never cite contents; splits
exact; counts exact; append-only holds;
no fork).

INFO (verdict-immune, 6):
- I1: R105-mailbox-row-pending at audit-read
  (notes-LANDED-118L-fresh; ends-L5088=R104-
  row both there + HERE; row-append in-flight
  storm-timing-no-fault; recovery-owned-by-
  triage-append-if-absent-next).
- I2: P63-ends-L5082-stale-by-6-lines (R103+
  R104 rows postdate P63 read; SUPERSEDED-
  implicit-via-correct-at-P63; no current-
  claim made; timing-no-fault).
- I3: queue-5 + #107-zone + R70..R84
  second-hand-HERE (below/above lane-window
  L5029-5088; via triple-converging records:
  R104-row-first-hand + R105-DIRECT-record +
  R104-notes-first-hand-DIRECT-record; first-
  hand re-verify owed next if challenged).
- I4: A116-LANDED-retry-2-after-2x-ENOENT
  (storm-timing-no-fault; converges A94/A103/
  A105/P62-landing pattern; no fork).
- I5: A117/P64-owed-next-never-pre-staged
  (R89-precedent upheld both rounds).
- I6: unknowns-carried (R69/R70-grades +
  A115/A116-record-checks + P63-grade +
  R68/R67/R66-grades + backlog-per-§4; never
  cite contents).

## 3. R34-window-CLOSED-18th

R34 body NEVER landed (4x-absent-R80..R83 at
R35 + standing-carry since), NEVER graded,
NEVER cited beyond unsat-record — honored
both rounds (R104-§5 + R105-§1 never-cites).
Window CLOSED-BY-SUPERSEDE (R35 adopts R33
directly; no lane solicits R34 body).
Count: R104-gap-17th + R105-gap-18th-round-
via-R35 converge audit-count-18th-HERE
(A114-16th + A115-16th + A116-17th +1).
Expect standing carry, no body, next round
owes 19th. Verdict-immune.

## 4. #108-queue cross-check: PASS-5/5+35/35

- Queue-5 INTACT-second-hand (P35-CLOSED +
  P36-CLOSED + R33-CLOSED + XWALL-R31-STAGED
  + A72-STAGED-UNSAT; L4971-4979 no
  truncation; via R104-row-first-hand-HERE +
  R105-DIRECT-record + R104-notes-DIRECT-
  record converging per lane-window).
  Staging untouched. COUNT: 5.
- #107-zone INTACT-second-hand (PRESENT
  L4923-4967; via R104-row-record + R105-
  carry-record + R104-notes-carry-record
  converging same-substance-no-fork;
  intake-verify-ONLY, never re-fold).
- R70..R81 12/12 DONE-second-hand splits-
  intact (via R104-row-record + R105-DIRECT-
  record + R104-notes-DIRECT-record
  converging; below window-HERE): R70/R71-
  3+0+1unsat + R72-3+1+1unsat + R73-2+1+0+
  1unsat + R74/R75-4+0 + R76-3+0+1unsat +
  R77/R78-5+0 + R79-3+0+1unsat + R80-2+0+
  2unsat + R81-2+0+1unsat. Zero forks.
- R82..R84 3/3 DONE-second-hand splits-
  intact (L5021-5028 above-window-HERE; via
  R104-row-record-first-hand + R104-notes-
  first-hand-DIRECT-record (window-L5020-
  5085-covers) + A116-record-via-R105
  converging): R82/R83-3+0+1unsat + R84-4+0+
  1unsat. Zero forks.
- R85..R104 20/20 PRESENT-first-hand-HERE
  L5030-5088 splits-intact (re-verified
  cell-by-cell against own mailbox read):
  R85-2+0+2unsat + R86-3+0+1unsat + R87-2+0+
  1unsat + R88-2+0+1unsat + R89-4+0 + R90-
  2+0+2unsat + R91-2+0+2unsat + R92-4+0+
  1unsat + R93-3+0 + R94-3+0+2unsat + R95-
  4+0 + R96-2+0+1unsat + R97-3+0+1unsat +
  R98-2+0+1unsat + R99-3+0+1unsat + R100-2+
  0+1unsat + R101-4+0 + R102-3+0 + R103-2+0+
  2unsat + R104-3+0+1unsat. Zero mismatches.
- Append-only HOLDS (ends L5088 = R104
  body; no truncation in-window L5029-5088;
  R105-row rides NEXT append, never retro-
  fold). #108-PASS-5/5+35/35-HERE (queue-5
  + R70..R104-35-rows; +1-vs-R104-34/34 via
  R104-row-NEW). Zero emission legs.

## 5. Grades owed / gaps (NOT faults)

A115/A116-record-checks + P63-grade + R70-
grade + A114/A113-record-checks + R69-grade
+ A112-record-check + R68-grade + R67/R66-
grades + R65/R64/R63/R62-grades + R61/R60/
R59-record-checks + A111/A110/A109-record-
checks + P62-grade + R58/R57/R55/R56-grades
+ R54..R47-grades + R46/R45/R44/R43-tails +
R35-record-check + R34-19th-round-via-R35 +
P59/P58/P57/P56-grades + A108..A77-record-
checks + A72-body-via-relaunch + A73-slot-
if-filed + R52-body-or-carry + A117/P64-
body-or-1st-round-carry-next-never-pre-
staged + R105-row-append-confirm + R105..
R76-notes-DIRECT + R72-R77-DIRECT-grades +
R56/R55/R54/R53/P63..P39-bodies + Q20-APPLY/
bytes + R9-beyond-record + HUFTABLE-proofs +
Q19-apply + DEFS-cert-half + G-table/solver
+ sealed-vector-legs + budget-cap + LONG-run
+ N4-bodies-A71 + R56-section/relocation +
below-L7460.

## 6. Scope / never-cites

Scope: R105-soundness + R104-record-check +
R35-convergence-check + R34-carry-18th +
#108-PASS-5/5+35/35 ONLY. Bodies carried
via record (never direct, never beyond
grade). Never cite: A115/A116/P63/R70-
graded-beyond-record / R105-row-landed-by-
self / P62-contents / R104-contents-beyond-
record / #108-as-refresh / audits-as-refresh
/ 81/20-as-current / 79-or-earlier-current /
R34-body/graded/contents/F / R35-reverted /
gate-flip / R69/R68/R67/R66-contents /
P55-contents / REFRESH-notes-bodies-beyond-
wall / 99%-bare / P0-closed-bare.

READS: 4/4 hit (R105-118L + R104-149L + R35-
326L + MAILBOX-L5029-5088). 1 write (this
file). No LZMESH/contact. No commits.
AUDIT-R118-CLOSED (R105-SOUND-R105-only +
R104-UPHELD + R35-HOLDS + 0-faults-6-INFO +
R34-CLOSED-18th + #108-PASS-5/5+35/35).
