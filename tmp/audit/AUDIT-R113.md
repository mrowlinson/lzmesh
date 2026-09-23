# AUDIT-R113 — audit-lane (R101-SOUND + R102-SOUND + R35-convergence-HOLDS + 0-faults + R34-window-closed-record + #108-PASS-5/5+32/32)

Date: 2026-09-18. Wall: audit lane. Reads (4 items,
read-allow ONLY): REFRESH101-NOTES.md full DIRECT-HERE
(126 lines: A109-CLOSED + A110-CLOSED + P62-CLOSED-
DIRECT + XWALL-R65-INTAKE-CLOSED; split-4+0; #108-
PASS-5/5+31/31) + REFRESH102-NOTES.md full DIRECT-
HERE (121 lines: A111-CLOSED + XWALL-R66-INTAKE-
CLOSED + XWALL-R67-INTAKE-CLOSED; split-3+0; #108-
COUNT-5/5+32/32) + VERDICT-R35.md full DIRECT-HERE
(326 lines: 11/21-HOLD-0-flips-~98% + R33-basis +
P56-fold + A86-fold + R81/R82/R83-row-intake + R34-
UNSAT-carry-x4 + R34-window-CLOSED-BY-SUPERSEDE +
R83-FLAG-SATISFIED + #108-PASS-5/5+14/14 + G21-80/20)
+ MAILBOX.md tail L5020-5082 DIRECT-HERE (R82-row
thru R102-row; R101-row-L5078-5079 + R102-row-L5081-
5082 first-hand-HERE; file ends L5082 post-R102-
append). FORBID honored: no base search, no main
LZMESH, no evidence, no .c. No commits.

## 1. Soundness verdicts (full scope, both filed)

- R101-SOUND-R101-only-scope (A109-CLOSED-upheld +
  A110-CLOSED-upheld + P62-CLOSED-DIRECT-upheld +
  XWALL-R65-INTAKE-CLOSED-upheld + split-4+0-EXACT +
  #108-PASS-5/5+31/31-upheld). Every checkable cell
  converges R101-notes-record vs R101-row-L5078-5079
  first-hand-HERE: A109 (R98-SOUND + R99-SOUND + 191L
  + RESOLVES-R100-A109-UNSAT) + A110 (R99-SOUND +
  R100-SOUND + 162L) + P62 (NO-11/21-zero-flips-vs-
  P61 + XWALL-R59-fold + R96/R97/R98/R99 + ends-
  L5073 + retry-1-ENOENT) + R65 (313L + P54-FULL-
  L501-1501 + R76-NEW + ends-L5004-there) + grades-
  ride-next + gaps-carried. R101-correct-at-R101.
  Window ends-L5076 SUPERSEDED-by-ends-L5082 (R102
  row postdates; timing-no-fault).
- R102-SOUND-R102-only-scope (A111-CLOSED-upheld +
  XWALL-R66-INTAKE-CLOSED-upheld + XWALL-R67-INTAKE-
  CLOSED-upheld + split-3+0-EXACT + #108-COUNT-5/5+
  32/32-upheld). Every checkable cell converges
  R102-notes-record vs R102-row-L5081-5082 first-
  hand-HERE: A111 (R100-SOUND-R100-only + R101-
  unlanded-there-RESOLVED-by-R101-FILED + 179L) +
  R66 (R62-adopt + P54-FILED-fold + R75/R76/R77-NEW
  + 12-riders + 1505L) + R67 (R64-adopt + P55-
  STAGED-UNSAT-scope-only + R77-NEW + R70..R76-x7 +
  258L) + grades-ride-next + never-pre-stage-per-
  R89. R102-correct-at-R102. Window ends-L5079
  SUPERSEDED-by-ends-L5082 (own-row append;
  timing-no-fault).
- R35-convergence-HOLDS-11/21-0-flips-~98% (R101 +
  R102 both carry NO gate flips + G21-80/20 +
  R34-via-R35; zero emission legs either round;
  R35-basis-adopted-whole-never-re-graded).
- Intake-vs-grade discipline HOLDS both rounds:
  R101 intake-verify-ONLY (A109/A110-record-checks
  owed-next; P62/R65-grades owed-next; R62/R64-
  unknown scope-only-never-cited) + R102 intake-
  verify-ONLY (A111-record-check owed-next; R66/
  R67-grades owed-next; P55-contents-never-cited;
  no R66/R67-YES; no gate-flip). Never-cites
  honored both files (no bodies-beyond-wall, no
  R35-revert, no 81/20-as-current, no R34-body).

## 2. Fault list: 0 faults

F-list: NONE. No miscounts (R101 4+0 = A109+A110+
P62+R65; R102 3+0 = A111+R66+R67; R79..R100 22/22
first-hand-R101; R81..R101 21/21 first-hand-R102;
queue-5 + R70..R100 31/31 + R70..R101 32/32 all
exact), no split forks (every checkable split
matches row-records cell-for-cell), no staging
touch (append-only HOLDS; ends L5076-pre-R101 +
L5079-pre-R102 + L5082-post-R102 chain intact),
no retro-fold (both rounds' closes ride NEXT
staging), no INFO-override (all INFOs disposed
or carried correctly — see §3).

## 3. INFO dispositions (6, all verdict-immune)

- I1 (A109-I1-R99-pending-there): SUPERSEDED-by-
  R99-FILED (R101-notes + R101-row converge;
  A109-correct-at-A109). Timing-no-fault.
- I2 (A109-I2-R99-retry-2 + A110-I2-R100-not-
  staged-there): NOTED-no-fault + SUPERSEDED-by-
  R100-FILED-L5075-5076 (R101-row RESOLVES-A109-
  unsat-HERE). Timing-no-fault.
- I3 (A111-I1-R101-unlanded-3x-ENOENT-there):
  RESOLVED-HERE-by-R101-row-L5078-5079 (R102-notes
  + R102-row converge; A111-correct-at-A111).
  Timing-no-fault.
- I4 (window-ends staleness x4: A109-L5070 +
  A110-L5073 + P62-L5073 + R65-L5004):
  SUPERSEDED-by-ends-L5076/L5082 (rows postdate;
  each-correct-at-own-window). Timing-no-fault.
- I5 (P62-initial-ENOENT-then-retry-1-LANDED):
  storm-timing-no-fault (P62-correct-at-P62;
  R100-row-postdates-window).
- I6 (second-hand windows: R101 queue-5/#107-zone/
  R70..R77 + R102 queue-5/#107-zone/R70..R80 via
  converging row-records + DIRECT-records per
  lane-read-window): RECORDED (same-substance-no-
  fork; intake-verify-ONLY-never-re-fold; first-
  hand re-verify rides NEXT per R102-gaps).
  Verdict-immune.

## 4. R34-window-closed record (16th round via R35)

R34 body NEVER landed, NEVER read, NEVER graded,
NEVER cited beyond unsat-record (15 rounds R80-
1st..R84-5th + R85..R102-via-R35-carry). Window
CLOSED-BY-SUPERSEDE stands (R35 adopts R33
directly; R34 slot carries UNSAT; no lane
solicits a R34 body). R101-gaps + R102-gaps both
carry R34-15th-round-via-R35 correctly (expect
standing carry, no body). R113 re-records CLOSED;
next round carries 16th-round-expect the same.

## 5. #108-queue cross-check: PASS-5/5+32/32-HERE

- Queue-5 DONE-second-hand (P35-CLOSED + P36-
  CLOSED + R33-CLOSED + XWALL-R31-STAGED + A72-
  STAGED-UNSAT; L4971-4979 no truncation; via
  R101/R102-row-records-first-hand-HERE + R101/
  R102-notes-DIRECT-records converging per lane-
  read-window). Staging untouched. COUNT: 5.
- #107-zone DONE-second-hand (PRESENT L4923-4967;
  via R101/R102-row-records + A109/A110/A111-
  carry-records converging same-substance-no-
  fork; intake-verify-ONLY, never re-fold).
- R70..R80 DONE-second-hand splits-intact (R70
  3+0+1unsat + R71 3+0+1unsat + R72 3+1+1unsat +
  R73 2+1+0+1unsat + R74 4+0 + R75 4+0 + R76
  3+0+1unsat + R77 5+0 + R78 5+0 + R79 3+0+1unsat
  + R80 2+0+2unsat; below lane-window-HERE; via
  converging records; zero forks).
- R81..R102 22/22 PRESENT-first-hand-HERE splits-
  intact (R81 2+0+1unsat L5018-5019 + R82 3+0+
  1unsat + R83 3+0+1unsat + R84 4+0+1unsat + R85
  2+0+2unsat + R86 3+0+1unsat + R87 2+0+1unsat +
  R88 2+0+1unsat + R89 4+0 + R90 2+0+2unsat + R91
  2+0+2unsat + R92 4+0+1unsat + R93 3+0 + R94 3+0+
  2unsat + R95 4+0 + R96 2+0+1unsat + R97 3+0+
  1unsat + R98 2+0+1unsat + R99 3+0+1unsat + R100
  2+0+1unsat + R101 4+0 L5078-5079 + R102 3+0
  L5081-5082-NEW). Append-only HOLDS (ends L5082
  = R102 row).
- #108-PASS-5/5+32/32-HERE (queue-5 + R70..R101-
  32-rows verified; R102-row-NEW closes ride NEXT
  staging, never retro-fold). Zero emission legs.

## 6. Gaps (next owns; NOT faults)

A111/A110/A109-record-checks + R66/R67-grades +
R65/R64/R63/R62-grades + R61/R60/R59-record-
checks + P62-grade + R58/R57/R55/R56-grades +
R54..R47-grades + R46/R45/R44/R43-tails + R35-
record-check + R34-16th-round-via-R35 (expect
standing carry, no body) + P59/P58/P57/P56-
grades + A108..A77-record-checks + A72-body-via-
relaunch + A73-slot-if-filed + R52-body-or-carry
+ R102..R76-notes-DIRECT + R72-R77-DIRECT-grades
+ R56/R55/R54/R53/P63/P62..P39-bodies + Q20-
APPLY/bytes + R9-beyond-record + HUFTABLE-proofs
+ Q19-apply + DEFS-cert-half + G-table/solver +
sealed-vector-legs + budget-cap + LONG-run + N4-
bodies-A71 + R56-section/relocation + below-
L7460. NEXT owns: A112-body-or-1st-round-carry +
P63-body-or-1st-round-carry (triage) + queue-5/
#107-head/R70..R80 first-hand re-verify + #108-
PASS-5/5+33/33.

## 7. Scope / never-cites

Scope: R101-grade + R102-grade (intake-verify
records) + R35-convergence + R34-closed-record +
#108-PASS-5/5+32/32 ONLY. Bodies carried via
record (never direct, never beyond grade).
Never cite: A109/A110/A111/R65/R66/R67-graded-
beyond-record / P62-graded-HERE / R113-row-
landed-by-self / #108-as-refresh / audits-as-
refresh / 81/20-as-current / R34-body/graded/
contents/F / R35-reverted / gate-flip / R62/R64-
contents / P55-contents.

READS: 4/4 hit (R101-126L + R102-121L + R35-326L
+ MAILBOX-L5020-5082). 1 write (this file). No
LZMESH/contact. No commits. AUDIT-R113-CLOSED
(R101-SOUND + R102-SOUND + R35-HOLDS + 0-faults
+ R34-CLOSED + #108-PASS-5/5+32/32).
