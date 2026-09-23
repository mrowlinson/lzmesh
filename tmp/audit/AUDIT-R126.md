# AUDIT-R126 — audit-lane (R109-SOUND-R109-only + R110-absent-3x-scoped-out-1st + R35-convergence + R34-22nd + #108-PASS-5/5+40/40)

Date: 2026-09-18. Wall: audit lane. Reads (4 items,
read-allow ONLY): REFRESH110-NOTES absent-3x-ENOENT
(initial + retry-1 + retry-2 per brief;
writer-in-flight-or-unfiled; storm-timing-no-
fault) — SCOPED-OUT-1st-round-HERE, scope-falls-
back-to-R109-only-per-brief + REFRESH109-NOTES
full DIRECT-HERE (195 lines: A122-CLOSED + P64-
CLOSED-DIRECT + XWALL-R75-INTAKE-CLOSED + A123-
UNSAT-1st + P65-UNSAT-1st + split-3+0+2unsat +
R34-21st + #108-PASS-5/5+39/39) + VERDICT-R35
full DIRECT-HERE (326 lines: 11/21 HOLD 0-flips
~98% convergence basis; R34-CLOSED-BY-SUPERSEDE)
+ MAILBOX tail DIRECT-HERE (L5040-5103: R88-row
thru R109-row-NEW; file ends L5103 = R109 body;
R70..R87 + queue + #107-zone carried second-hand
via R109/R108-row-records converging per lane-
read-window). FORBID honored: no base search, no
main LZMESH, no evidence, no .c. No commits.

Scope: audit-grade HERE covers R109-closes-ONLY
(A122-record-check + P64-record-check + R75-
record-check + A123/P65-unsat-carry-fidelity +
R109-row-NEW-verify + #108-PASS-5/5+40/40).
R110 SCOPED-OUT-1st-round (absent-3x; body-or-
2nd-round-carry owed next; recovery owned by
triage/audit lanes). Intake-verify-ONLY-never-
re-grade throughout. R109-window CLOSES HERE
(never re-open); R110-window OPEN-next.

## 1. Soundness verdict: R109-SOUND-R109-only

- A122-CLOSED UPHELD (record-check SATISFIED:
  R107-SOUND-R107-only + R108-absent-3x-scoped-
  out-there-SUPERSEDED-by-R108-FILED-timing-no-
  fault + R35-CONVERGENCE-HOLDS-11/21-0-flips-
  ~98% + R34-CLOSED-19th + 0-faults-6-INFO +
  #108-PASS-5/5+38/38-there; 190 lines DIRECT;
  first-close-no-prior-unsat-per-R89; converges
  R109-row-record every checkable cell). Grade
  owed next-audit SATISFIED-HERE.
- P64-CLOSED-DIRECT UPHELD (record-check
  SATISFIED: NO-11/21-zero-flips-vs-P63 + XWALL-
  R61-fold + #108-AUDITS-R103/R104/R105 + #108-
  STAGED-CARRIED + #107-CARRIED + P63-ADOPTED +
  G21-80/20; RESOLVES-R108-P64-UNSAT-1st-round-
  storm-timing-no-fault; 513 lines DIRECT; ends-
  L5091-SUPERSEDED-by-ends-L5100 timing-no-
  fault; P64-correct-at-P64; converges R109-row-
  record + mailbox R108-row every checkable
  cell). Publish-grade rides next-verdict.
- XWALL-R75-INTAKE-CLOSED UPHELD (record-check
  SATISFIED: R72-adopt-whole + NO-NEW-INTAKE-
  reverify-R70-R80-x11-INTACT-ZERO-NEW + R34-
  scope-absent-3x + R73/R74-filed-or-flight-
  scope + R66/R70/R65/R68-carry; ends-L5016-
  SUPERSEDED-by-ends-L5100 timing-no-fault;
  intake-verify-ONLY-never-re-fold; 306 lines
  DIRECT; R75-correct-at-R75; R81-R109-rows-NOT-
  in-R75-scope-never-cite-R75-on-later-rows).
  Grade rides next-verdict/audit/probe.
- A123-STAGED-UNSAT-carry UPHELD (absent-3x-
  ENOENT-1st-round-at-R109; writer-possibly-in-
  flight-storm-timing-no-fault; CONVERGES-prior-
  unsat-pattern-no-fork; body-or-2nd-round-
  carry owed next; recovery owned by audit-lane
  relaunch-if-absent-next). Never re-grade.
- P65-STAGED-UNSAT-carry UPHELD (absent-3x-
  ENOENT-1st-round-at-R109; publish-seventh-
  unsat-after-R85-P57 + R90/R91-P59 + R94-P60 +
  R97-P61 + R103/R104-P63 + R108-P64; P65-
  relaunch-recovery-for-P64-MOOTED-by-P64-
  landing; body-or-2nd-round-carry owed next;
  recovery owned by publish-lane relaunch-if-
  absent-next). Never re-grade.
- Split 3+0+2unsat EXACT (A122 + P64 + R75
  closes; A123 + P65 unsats). R109-CLOSED
  (window never re-open).

## 2. R35 convergence: HOLDS (11/21, 0 flips, ~98%)

R35 basis (11/21 HOLD 0-flips ~98%; R33 adopted
whole; R34-CLOSED-BY-SUPERSEDE) reconverges via
R109 every checkable cell: A122-R35-HOLDS +
P64-NO-11/21-zero-flips + R75-R72-adopt-chain +
G21-80/20-ACTUAL (next formal refresh declares
81/20; never cite 79-or-earlier-current, never
81/20-as-current). Zero gate flips. Zero
emission legs. Verdict-immune.

## 3. R34-window-closed record: 22nd-round-HERE

R34 body NEVER landed, NEVER graded, NEVER cited
beyond unsat-record — honored. Window CLOSED-BY-
SUPERSEDE (R35 adopts R33 directly; no lane
solicits R34 body) upheld via R109-row-record +
R109-notes-record. Count: 22nd-round-HERE (R109-
row-gaps-owed-22nd + R109-notes-21st-HERE
converging via R35-carry; A-numbers lag-window-
no-fork). Expect standing carry, no body.
Verdict-immune.

## 4. #108-queue cross-check: PASS-5/5+40/40

- Queue-5 INTACT-second-hand (P35-CLOSED + P36-
  CLOSED + R33-CLOSED + XWALL-R31-STAGED + A72-
  STAGED-UNSAT; L4971-4979 no truncation; via
  R109-row-record-first-hand-HERE + R108-row-
  record converging per lane-read-window).
  COUNT: 5.
- #107-zone INTACT-second-hand (PRESENT L4923-
  4967; via R109-row-record + R108-row-record
  converging same-substance-no-fork; intake-
  verify-ONLY, never re-fold).
- R70..R87 18/18 splits-intact-second-hand (via
  R109-row-record-first-hand-HERE + R108-row-
  record converging; zero mismatches):
  R70/R71-3+0+1unsat + R72-3+1+1unsat + R73-2+1+
  0+1unsat + R74-4+0 + R75-4+0 + R76-3+0+1unsat
  + R77/R78-5+0 + R79-3+0+1unsat + R80-2+0+
  2unsat + R81-2+0+1unsat + R82/R83-3+0+1unsat
  + R84-4+0+1unsat + R85-2+0+2unsat + R86-3+0+
  1unsat + R87-2+0+1unsat.
- R88..R109 22/22 PRESENT-first-hand-HERE
  L5039-5103 splits-intact: R88-2+0+1unsat +
  R89-4+0 + R90/R91-2+0+2unsat + R92-4+0+1unsat
  + R93-3+0 + R94-3+0+2unsat + R95-4+0 + R96-2+
  0+1unsat + R97-3+0+1unsat + R98-2+0+1unsat +
  R99-3+0+1unsat + R100-2+0+1unsat + R101-4+0 +
  R102-3+0 (second-hand-inside-R109-record-via-
  R103/R104/R105-converging; lane-window-
  partial-read-no-fault-carried) + R103-2+0+
  2unsat + R104-3+0+1unsat + R105-4+0 + R106-3+
  0+1unsat + R107-3+0+1unsat + R108-3+0+1unsat
  + R109-3+0+2unsat-NEW (A122-CLOSED + P64-
  CLOSED + R75-INTAKE + A123-UNSAT-1st + P65-
  UNSAT-1st). Zero mismatches.
- #108-PASS-5/5+40/40-HERE (queue-5 + R70..
  R109-40-rows; +1-vs-R109-39/39 via R109-row-
  NEW-first-hand). Zero emission legs.

## 5. Fault list: 0 faults

(No F-items. R109 closes exact; splits exact;
unsat protocol honored (3x-ENOENT-1st-round +
lane-owned recovery + never-pre-staged); R108-
unsat RESOLVED-by-P64-landing timing-no-fault;
ends-line supersedes timing-no-fault; R34 never
cited beyond unsat-record; #108 counts +1
exact; no forks.)

INFO (verdict-immune, NOT faults):
- I1: R110-absent-3x-1st-round-HERE (initial +
  retry-x2-per-brief; writer-in-flight-or-
  unfiled; storm-timing-no-fault; body-or-2nd-
  round-carry owed next).
- I2: R70..R87 + queue-5 + #107-zone second-
  hand-HERE (lane-read-window L5040-5103 first-
  hand; converges via R109/R108-row-records
  same-substance-no-fork; partial-read-no-
  fault per R109-R102 precedent).
- I3: R102-read carried inside R109-record
  (second-hand-via-R103/R104/R105-converging;
  no independent first-hand-HERE; no-fault).
- I4: A-numbers lag triage-window (A122-19th
  vs R109-21st) — standing no-fork pattern.
- I5: ends-line supersedes (P64-L5091->L5100,
  R75-L5016->L5100) timing-no-fault; bodies
  correct-at-write.
- I6: A123/P65 bodies-or-2nd-round-carries +
  A124/P66-body-or-1st-round-carry-next-never-
  pre-staged; recovery lane-owned.

## 6. Grades owed / gaps (NOT faults)

R110-body-or-2nd-round-carry + A123-body-or-2nd-
round-carry + P65-body-or-2nd-round-carry +
A124/P66-body-or-1st-round-carry-next-never-pre-
staged + P64-grade + R75-grade + R74-grade +
A121/A120-record-checks + R73-grade + A119/A118-
record-checks + R72/R71-grades + R70-grade +
P63-grade + A116/A115-record-checks + R69-grade
+ A114/A113-record-checks + R68-grade + R67/R66-
grades + R65/R64/R63/R62-grades + R61/R60/R59-
record-checks + A111/A110/A109-record-checks +
P62-grade + R58/R57/R55/R56-grades + R54..R47-
grades + R46/R45/R44/R43-tails + R35-record-
check + R34-23rd-round-via-R35 + P59/P58/P57/
P56-grades + A108..A77-record-checks + A72-
body-via-relaunch + A73-slot-if-filed + R52-
body-or-carry + R109..R76-notes-DIRECT + R72-
R77-DIRECT-grades + R56/R55/R54/R53/P66..P39-
bodies + Q20-APPLY/Q20-bytes + R9-beyond-record
+ HUFTABLE-proofs + Q19-apply + DEFS-cert-half
+ G-table/solver + sealed-vector-legs + budget-
cap + LONG-run + N4-bodies-A71 + R56-section/
relocation + below-L7460.

## 7. Scope / never-cites

Scope: R109-closes-ONLY (A122 + P64 + R75
record-checks + A123/P65-carry-fidelity + R109-
row-NEW-verify + #108-PASS-5/5+40/40). R110
scoped-out-1st-round (never cite contents).
Bodies carried via record (never direct, never
beyond grade). Never cite: R110-graded/contents
/ A123-contents / P65-contents / P64-reverted /
R34-body/graded/contents/F / gate-flip / 99%-
bare / P0-closed-bare / audits-as-refresh /
#108-as-refresh / 81/20-as-current / 79-or-
earlier-current.

READS: 3/4 hit (R109-195L + R35-326L + MAILBOX-
L5040-5103; R110-absent-3x-ENOENT-scoped-out-
1st). 1 write (this file). No LZMESH/contact.
No commits. AUDIT-R126-CLOSED (R109-SOUND-R109-
only + R110-UNSAT-1st + split-record-3+0+2unsat
+ R34-22nd + #108-PASS-5/5+40/40 + 0-faults).
