# AUDIT-R129 — audit-lane (R110-closes + R111-closes; R110-SOUND-R110-only + R111-SOUND-R111-only; R35-CONVERGENCE-HOLDS; R34-CLOSED-22nd; 0-faults-6-INFO; #108-PASS-5/5+42/42)

Date: 2026-09-18. Wall: audit lane. Reads (4
items, read-allow ONLY): REFRESH110-NOTES full
DIRECT-HERE (215 lines: A123-CLOSED + A124-
CLOSED + XWALL-R76-INTAKE-CLOSED + P65-CLOSED-
DIRECT; split-4+0; #108-PASS-5/5+40/40) +
REFRESH111-NOTES full DIRECT-HERE (166 lines:
A125-CLOSED + A126-CLOSED + A127-CLOSED +
XWALL-R77-INTAKE-CLOSED; split-4+0; R34-22nd-
HERE; #108-PASS-5/5+41/41; LANDED-first-read-
no-retry-scope-FULL) + VERDICT-R35 full
DIRECT-HERE (326 lines: 11/21-HOLD-0-flips-
~98% + R33-basis + P56-fold + A86-fold +
R81/R82/R83-row-intake + R34-UNSAT-carry-x4 +
R34-window-CLOSED-BY-SUPERSEDE + R83-FLAG-
SATISFIED + #108-PASS-5/5+14/14 + G21-80/20)
+ MAILBOX tail DIRECT-HERE (L5030-5109:
R85..R111 rows first-hand; file ends L5109 =
R111 body; EOF-confirmed). FORBID honored:
no base search, no main LZMESH, no evidence,
no .c. No commits.

## 1. Soundness verdicts (R110 + R111 closes + R35)

- R110-SOUND-R110-only. A123-close UPHELD
  (record-carried): R108-SOUND-R108-only +
  R107-record-UPHELD + R35-HOLDS + R34-
  CLOSED-21st + 0-faults-6-INFO + #108-PASS-
  5/5+38/38-there; RESOLVES-R109-A123-UNSAT-
  1st-round. Converges R109-row (L5102-5103:
  A123-STAGED-UNSAT-carry-1st-round) + R110-
  row (L5105-5106: A123-CLOSED) every
  checkable cell. Window never re-open.
- A124-close UPHELD (record-carried): R108-
  SOUND + R109-absent-3x-1st-round-there-
  SUPERSEDED-by-R109-FILED-HERE timing-no-
  fault + R35-HOLDS + R34-CLOSED-20th + 0-
  faults-6-INFO + #108-PASS-5/5+39/39-there;
  first-close-no-prior-unsat-never-pre-
  staged-per-R89; ends-L5100-there-
  SUPERSEDED-by-ends-L5103 timing-no-fault;
  A124-correct-at-A124. Converges R110-row
  every checkable cell.
- R76-intake-close UPHELD (verify-ONLY-
  never-re-fold): R73-delta + P56-STAGED-
  UNSAT + R81-NEW + R41-label-correction +
  #107-INTACT-VERIFY-UPGRADED + #108-queue-
  5-UNTOUCHED + R70..R80-carries + P55/P54-
  postdated + H-queue + refresh-R68..R76-
  absent + staleness + owes + checklist-1-8
  + carries; ends-L5019-SUPERSEDED-by-ends-
  L5103 timing-no-fault; 493 lines DIRECT-
  there. R76-grade rides next-verdict/audit/
  probe.
- P65-close UPHELD (record-carried; NO-
  grade-carried-never-derived): NO-11/21-
  zero-flips-vs-P63 + XWALL-R62-fold +
  #108-AUDITS-R103/R104/R105/R106/R107/R108
  + #108-STAGED-REVERIFIED + #107-
  RECONFIRMED + P64-UNSAT-carry-1st-there-
  SUPERSEDED-by-P64-CLOSED-via-R109 timing-
  ordered-no-fault + P63-ADOPTED + G21-80/
  20; RESOLVES-R109-P65-UNSAT-1st-round;
  LANDED-retry-2-after-2x-ENOENT-HERE; P64-
  recovery-MOOTED-by-P64-landing-at-R109
  (P65-converges-as-sibling-publish-round);
  700 lines DIRECT-there; ends-L5100-
  SUPERSEDED-by-ends-L5103 timing-no-fault;
  P65-correct-at-P65. P65-grade rides next-
  verdict.
- R110 split 4+0 EXACT (A123 + A124 + R76-
  intake + P65; zero unsat). R110-row
  PRESENT L5105-5106 first-hand-HERE,
  split-4+0 intact; A123/P65-unsat
  RESOLVED-at-R110. R110-WINDOW-CLOSED
  (never re-open). A123/A124-record-checks
  ride next audit (need DIRECT reads).
- R111-SOUND-R111-only. A125/A126/A127-
  closes UPHELD (record-carried): each
  R109-SOUND-R109-only + R110-absent-
  scoped-out-there-SUPERSEDED-by-R110-
  FILED-HERE timing-no-fault + R35-HOLDS +
  R34-21st/22nd/21st-there + 0-faults (+6-
  INFO A125/A127) + #108-PASS-5/5+39/39,
  40/40, 39/39-there; first-close-no-prior-
  unsat-never-pre-staged-per-R89; correct-
  at-write. Converge R111-row every
  checkable cell. R109-window CLOSED
  (never re-open). Record-checks ride next
  audit.
- R77-intake-close UPHELD (verify-ONLY-
  never-re-fold): R75-adopt-whole + P56-
  LANDED-fold-DIRECT-NEW + R81/R82-NEW-
  intake + R34-scope-absent-3x-3rd-round +
  R74/R76-filed-or-flight-scope + R75-
  record-check + R73/R66/R70/R65/R68-carry;
  ends-L5022-SUPERSEDED-by-ends-L5106
  timing-no-fault; 448 lines DIRECT-there;
  R77-correct-at-R77; R81/R82-closes rode
  NEXT-staging-never-retro-fold; R83+-NOT-
  in-R77-scope honored. R77-grade rides
  next.
- R111 split 4+0 EXACT (3 audit closes +
  1 intake close; zero unsat — all LANDED;
  A128/P66-owed-next-never-pre-staged-per-
  R89). R111-row PRESENT L5108-5109 first-
  hand-HERE (file ends L5109 = R111 body),
  split-4+0 intact. R111-closes ride NEXT
  staging. R110-notes-body carried via row-
  record (never direct, never beyond
  grade).
- R35-CONVERGENCE-HOLDS (11/21, 0 flips,
  ~98%): R35-basis-DIRECT (R33-11/21-
  adopted + P56-fold + A86-fold + R81/R82/
  R83-row-intake + R34-carry-x4 + #108-
  PASS-14/14 + G21-80/20) + R110-leg
  (A123/A124-R35-HOLDS + P65-NO-11/21-zero-
  flips-vs-P63) + R111-leg (A125/A126/
  A127-R35-HOLDS). Zero gate flips claimed
  anywhere (docket flips recorded-there-
  are-NOT-gate-flips). Headline ~98%
  HOLDS (NOT 99%: R34-carry + A128/P66-
  bodies + R76/R77-grades still owed).
  Never re-derived HERE; verdict-graded
  legs carried via record.

## 2. #108-queue cross-check: PASS-5/5+42/42

- Queue-5 INTACT-second-hand (P35-CLOSED +
  P36-CLOSED + R33-CLOSED + XWALL-R31-
  STAGED + A72-STAGED-UNSAT; L4971-4979 no
  truncation; via R110/R111-row-records-
  first-hand-HERE + R110/R111-notes-
  DIRECT-records-converging per lane-read-
  window). COUNT: 5. Staging untouched.
- #107-zone INTACT-second-hand (PRESENT
  L4923-4967; via R110/R111-row-records +
  R110/R111-carry-records converging same-
  substance-no-fork; intake-verify-ONLY,
  never re-fold).
- R70..R87 18/18 splits-intact-second-hand
  (via R110/R111-row-records + R110/R111-
  notes-DIRECT-records; zero mismatches):
  R70/R71-3+0+1unsat + R72-3+1+1unsat +
  R73-2+1+0+1unsat + R74/R75-4+0 + R76-3+0+
  1unsat + R77/R78-5+0 + R79-3+0+1unsat +
  R80-2+0+2unsat + R81-2+0+1unsat + R82/
  R83-3+0+1unsat + R84-4+0+1unsat + R85-2+0+
  2unsat + R86-3+0+1unsat + R87-2+0+1unsat.
- R88..R111 24/24 PRESENT-first-hand-HERE
  L5039-5109 splits-intact: R88-2+0+1unsat
  + R89-4+0 + R90/R91-2+0+2unsat + R92-4+0+
  1unsat + R93-3+0 + R94-3+0+2unsat + R95-
  4+0 + R96-2+0+1unsat + R97-3+0+1unsat +
  R98-2+0+1unsat + R99-3+0+1unsat + R100-2+
  0+1unsat + R101-4+0 + R102-3+0 + R103-2+0+
  2unsat + R104-3+0+1unsat + R105-4+0 +
  R106/R107/R108-3+0+1unsat + R109-3+0+
  2unsat + R110-4+0 + R111-4+0-NEW
  (A125-CLOSED + A126-CLOSED + A127-CLOSED
  + R77-INTAKE; SUPERSEDES-A125/A126/A127-
  R110-scoped-out timing-no-fault). Zero
  mismatches.
- Count-check: 18 + 24 = 42 rows R70..
  R111 EXACT (111-70+1=42). #108-PASS-5/5+
  42/42-HERE (+1-vs-R111-41/41 via R111-
  row-NEW-first-hand). Zero emission legs.
  R111-closes ride NEXT staging, never
  retro-fold into #108-queue-5.
- Append-only HOLDS (ends L5109 = R111
  body, EOF-confirmed; no truncation in-
  window L5030-5109).

## 3. R34-window: CLOSED-record, 22nd-HERE

- R34 body NEVER landed, NEVER graded,
  NEVER cited beyond unsat-record —
  honored every leg. CLOSED-BY-SUPERSEDE
  (R35 adopts R33 directly; no lane
  solicits R34 body) upheld.
- Count: 22nd-round-HERE (R111-notes-§4 +
  R111-row-gaps-owed-23rd-next converging;
  A126-22nd-there + R110-row-gaps-owed-
  22nd converge HERE; A125/A127-21st +
  A123-21st/A124-20th correct-at-write
  SUPERSEDED-by-carry timing-no-fault; A-
  numbers lag-window-no-fork). Chain
  20th→21st→22nd→23rd-owed intact, no
  skip, no fork.
- Next: 23rd-round-carry via R112-row-gaps
  (owed, never pre-staged). Expect
  standing carry, no body. Verdict-immune.

## 4. Faults: 0 + INFO

- F1..Fn: NONE. Zero faults.
- I1 (R34 inverted-pair numbering: A123-
  21st-vs-A124-20th + A125/A127-21st-vs-
  A126-22nd): carried UPHELD-as-flagged-
  no-fork; convention-check SATISFIED-HERE
  (A-numbers lag window by ~1; carry
  advances via row-gaps). No fault either
  side.
- I2 (P65-R34-list-slip, 20th skipped):
  INFO-no-fault; count-check SATISFIED-
  HERE via 22nd-chain (slip leaves no gap
  in HERE-count); P65-correct-at-P65
  otherwise.
- I3 (P65-P63-COUNT-TENSION 532-vs->1772):
  flagged-there-no-fork; same-substance-
  on-overlap holds; count-convention-check
  rides next, merger owns (not audit).
- I4 (A119-count-tension + R73-P55-line-
  tension): carried UPHELD-as-flagged-no-
  fork via R110/R111-notes converging;
  grades ride next with R73-body.
- I5 (lane-read-window HERE): queue-5 +
  #107-zone + R70..R87 second-hand via
  R110/R111-row-records + R110/R111-notes-
  DIRECT-records converging; R88..R111
  first-hand HERE. Zero forks either leg.
- I6 (unknowns): A128/P66-bodies +
  A123..A127-record-checks + P65/R76/R77-
  grades + below-L5030-bodies; never cite
  contents.

## 5. Grades owed / gaps (NOT faults)

A125/A126/A127-record-checks + R77-grade +
P65-grade + R76-grade + A123/A124-record-
checks + A122-record-check + P64-grade +
R75-grade + R74-grade + A121/A120-record-
checks + R73-grade + A119/A118-record-
checks + R72/R71-grades + R70-grade + P63-
grade + A116/A115-record-checks + R69-grade
+ A114/A113-record-checks + R68-grade +
R67/R66-grades + R65/R64/R63/R62-grades +
R61/R60/R59-record-checks + A111/A110/A109-
record-checks + P62-grade + R58/R57/R55/
R56-grades + R54..R47-grades + R46/R45/R44/
R43-tails + R35-record-check + R34-23rd-
round-via-R35 + P59/P58/P57/P56-grades +
A108..A77-record-checks + A72-body-via-
relaunch + A73-slot-if-filed + R52-body-or-
carry + A128/P66-body-or-1st-round-carry-
next-never-pre-staged + R111..R76-notes-
DIRECT + R72-R77-DIRECT-grades + R56/R55/
R54/R53/P66..P39-bodies + Q20-APPLY/Q20-
bytes + R9-beyond-record + HUFTABLE-proofs
+ Q19-apply + DEFS-cert-half + G-table/
solver + sealed-vector-legs + budget-cap +
LONG-run + N4-bodies-A71 + R56-section/
relocation + below-L7460.

## 6. Scope / never-cites

Scope: R110-close-grade + R111-close-grade
+ #108-PASS-5/5+42/42 ONLY. R110/R111-
notes carried via close-grade (never
beyond grade/close/intake). R35 carried as
convergence-basis (never re-graded).
Never cite: A123..A127-graded-beyond-
record / R76/R77-graded / P65-graded-
beyond-NO-11/21 / R34-body/graded/
contents/F / R35-reverted / gate-flip /
#108-as-refresh / audits-as-refresh / 81/
20-as-current / 99%-bare / P0-closed-bare
/ REFRESH-notes-bodies-beyond-wall / R77-
on-later-rows.

READS: 4/4 hit (R110-215L + R111-166L +
R35-326L + MAILBOX-L5030-5109-EOF).
1 write (this file). No LZMESH/contact.
No commits. AUDIT-R129-CLOSED (R110-SOUND
+ R111-SOUND + R35-HOLDS + R34-22nd +
#108-PASS-5/5+42/42).
