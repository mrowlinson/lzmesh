# AUDIT-R131 — audit-lane (R111-SOUND + R112-SOUND + R35-HOLDS + R34-24th + #108-PASS-5/5+42/42; 0 faults)

Date: 2026-09-18. Wall: audit lane. Reads (4 items,
read-allow ONLY): REFRESH111-NOTES full DIRECT-HERE
(166 lines: A125/A126/A127-CLOSE + XWALL-R77-INTAKE-
CLOSE + R110-row-NEW-verify + #108-PASS-5/5+41/41 +
R35-HOLDS + R34-22nd) + REFRESH112-NOTES full DIRECT-
HERE (138 lines: A128-CLOSE + XWALL-R78-INTAKE-CLOSE
+ A129/P66-STAGE-1st + R111-verify + #108-PASS-5/5+
41/41 + R35-HOLDS + R34-23rd) + VERDICT-R35 full
DIRECT-HERE (326 lines: 11/21 HOLD 0-flips ~98%
convergence basis + R34-CLOSED-BY-SUPERSEDE + G21-
80/20) + MAILBOX tail DIRECT-HERE (L5050-5112: R92..
R112 rows first-hand; R110-row L5105-5106 + R111-row
L5108-5109 + R112-row L5111-5112; file ends L5112 =
R112 body; queue-L4971-4979 + #107-zone-L4923-4967 +
R70..R91 second-hand via R111/R112-row-records-first-
hand-HERE + R111/R112-notes-DIRECT-records converging
per lane-read-window). FORBID honored: no base
search, no main LZMESH, no evidence, no .c. No
commits.

Scope: R111-grade + R112-grade + A125/A126/A127/A128-
record-checks + R77/R78-intake-record-checks + R35-
convergence-recheck + R34-window-recheck + #108-
queue-cross-check ONLY. Record-verify-ONLY-never-re-
grade bodies beyond record (audit bodies A125..A128
+ XWALL R77/R78 out-of-wall; grades carried via
close-records). R111-window GRADED-HERE + R112-
window GRADED-HERE (never re-open either); R110-
window CLOSED (never re-grade).

## 1. Grades: R111-SOUND-R111-only + R112-SOUND-R112-only

- R111-row (L5108-5109 first-hand HERE, split-4+0
  intact): A125-close-record UPHELD (R109-SOUND-R109-
  only + R110-absent-3x-scoped-out-1st-there-
  SUPERSEDED-by-R110-FILED timing-no-fault + R35-
  HOLDS + R34-21st-there + 0-faults-6-INFO + 39/39-
  there; 231L DIRECT-there; correct-at-A125) +
  A126-close-record UPHELD (same shape; R34-22nd;
  40/40; 219L; correct-at-A126) + A127-close-record
  UPHELD (R110-absent-staged-there-SUPERSEDED-by-
  R110-FILED timing-no-fault; R34-21st; 39/39; 179L;
  correct-at-A127) + R77-intake-record UPHELD (R75-
  adopt-whole + P56-LANDED-fold + R81/R82-NEW-intake
  + R34-3rd-round + R74/R76-filed-or-flight-scope +
  R75-record-check; 448L; ends-L5022 superseded
  timing-no-fault; R83+-out-of-scope honored) +
  R110-row-NEW-verify UPHELD (L5105-5106 first-hand
  HERE split-4+0 intact; A123/P65-unsat RESOLVED-at-
  R110; supersedes A125/A126/A127-R110-scoped-out
  timing-no-fault; converges R110-row every
  checkable cell). Notes-§1 + R111-row converge
  every checkable cell. Split 4+0 EXACT. R111-SOUND-
  R111-only.
- R112-row (L5111-5112 first-hand HERE, split-2+0+
  2unsat intact): A128-close-record UPHELD (R109-
  SOUND + R110-SOUND + R35-HOLDS-11/21-0-flips-~98%
  + R34-22nd + 40/40 + 0-faults-6-INFO; 124L DIRECT-
  there) + R78-intake-record UPHELD (R74-adopt-whole
  + P56-in-flight-prefix-record + R34-3rd-round +
  #107-tail + R81/R82-intake + 12-riders + twin-pack
  + C1-C13 + checklist-32; 1225L; 3 timing
  supersedes documented no-fault: ends-L5022 +
  P56-prefix-record-SUPERSEDED-by-P56-landed-via-
  R111-row + R74-record-SUPERSEDED-by-R74-INTAKE-
  CLOSED-via-R108) + A129-STAGED-UNSAT-1st UPHELD
  (absent-3x-ENOENT-there; converges prior-unsat-
  pattern-no-fork; recovery-owned-by-audit-lane) +
  P66-STAGED-UNSAT-1st UPHELD (absent-3x-ENOENT-
  there; publish-eighth chain 7-priors-verified:
  R85-P57 + R90/R91-P59 + R94-P60 + R97-P61 + R103/
  R104-P63 + R108-P64 + R109-P65; recovery-owned-by-
  publish-lane) + R111-row-verify UPHELD (L5108-
  5109 first-hand HERE split-4+0 intact; closer-at-
  R112 → queued-HERE sequential advance). Notes-§1
  + R112-row converge every checkable cell. Split
  2+0+2unsat EXACT. R112-SOUND-R112-only.

## 2. Faults: 0 + INFO (6)

- F1..Fn: NONE. Zero faults.
- I1 (closer-count convention): R111 counted file-
  end closer R110 in 41/41; R112 excluded closer
  R111 from 41/41 (documented-there). Substance
  intact both rounds (every row verified splits-
  intact, zero mismatches either way). HERE adopts
  closer-excluded (R112-row closer) → 42/42;
  convention-check rides next triage. Audit-immune.
- I2 (lane-read-window HERE): queue-5 + #107-zone +
  R70..R91 second-hand via R111/R112-row-records-
  first-hand-HERE + R111/R112-notes-DIRECT-records
  converging, zero forks; R92..R112 rows first-hand
  HERE. No fork.
- I3 (R78-P56-prefix-vs-landed): record-vs-record
  timing disjunct carried from R112-I3, merger-
  owns-converge; never adjudicate-HERE. Audit-
  immune.
- I4 (A129/P66-dual-unsat-1st): CONVERGES R109-
  dual-unsat precedent (A123/P65-1st-there-
  RESOLVED-at-R110); no fork. 2nd-round-carry-or-
  body rides next triage; recovery lanes own.
- I5 (A-number lag): A125/A127-21st vs A126/A128-
  22nd vs R111-gaps-23rd vs R112-gaps-24th =
  sequential advance via R35-carry, correct-at-
  write each, no fork. HERE records 24th.
- I6 (unknowns): A125..A128 bodies (record-only,
  never beyond grade) + R77/R78 grades (owed next
  verdict/audit/probe) + A129/P66 bodies + below-
  L5050 bodies; never cite contents.

## 3. R35-convergence: HOLDS (11/21, 0 flips, ~98%)

- Basis VERDICT-R35 DIRECT-HERE (11/21 HOLD 0-flips
  ~98% + R34-CLOSED-BY-SUPERSEDE + G21-80/20 +
  P0-blocker-CLEARED-carry). R111-record (A123/
  A124-R35-HOLDS + P65-NO-11/21-zero-flips-vs-P63)
  + R112-record (A128-R35-HOLDS + P64-NO-11/21)
  converge, zero gate flips claimed anywhere.
  Headline ~98% HOLDS (NOT 99%: R34-carry + R112-
  row + A129/P66-bodies still owed). Never re-
  derived HERE.

## 4. R34-window-closed record: 24th-round-HERE-25th-owed-via-R35

- R34 body NEVER landed, NEVER graded, NEVER cited
  beyond unsat-record — honored. CLOSED-BY-
  SUPERSEDE (R35 adopts R33 directly; no lane
  solicits R34 body) upheld via R35-DIRECT + R111/
  R112-row-records + R111/R112-notes-DIRECT
  converging. Count: 24th-round-HERE (R112-notes-
  23rd + R112-row-gaps-owed-24th converging via
  R35-carry sequential advance); 25th-owed-next-
  via-R35. Expect standing carry, no body.
  Verdict-immune.

## 5. #108-queue cross-check: PASS-5/5+42/42-HERE

- Queue-5 INTACT-second-hand (P35-CLOSED + P36-
  CLOSED + R33-CLOSED + XWALL-R31-STAGED + A72-
  STAGED-UNSAT; L4971-4979 no truncation; via
  R111/R112-row-records-first-hand-HERE + R111/
  R112-notes-DIRECT-records converging per lane-
  read-window). COUNT: 5. Staging untouched.
- #107-zone INTACT-second-hand (PRESENT L4923-
  4967; converging same-substance-no-fork; intake-
  verify-ONLY, never re-fold).
- R70..R91 22/22 splits-intact-second-hand (via
  R111/R112-row-records + R111/R112-notes-DIRECT-
  records; zero forks): R70/R71-3+0+1unsat + R72-
  3+1+1unsat + R73-2+1+0+1unsat + R74/R75-4+0 +
  R76-3+0+1unsat + R77/R78-5+0 + R79-3+0+1unsat +
  R80-2+0+2unsat + R81-2+0+1unsat + R82/R83-3+0+
  1unsat + R84-4+0+1unsat + R85-2+0+2unsat + R86-
  3+0+1unsat + R87/R88-2+0+1unsat + R89-4+0 + R90/
  R91-2+0+2unsat.
- R92..R112 21/21 PRESENT-first-hand-HERE L5051-
  5112 splits-intact: R92-4+0+1unsat + R93-3+0 +
  R94-3+0+2unsat + R95-4+0 + R96-2+0+1unsat + R97-
  3+0+1unsat + R98-2+0+1unsat + R99-3+0+1unsat +
  R100-2+0+1unsat + R101-4+0 + R102-3+0 + R103-2+
  0+2unsat + R104-3+0+1unsat + R105-4+0 + R106/
  R107/R108-3+0+1unsat + R109-3+0+2unsat + R110-
  4+0 + R111-4+0 + R112-2+0+2unsat-NEW-closer.
  Zero mismatches.
- #108-PASS-5/5+42/42-HERE (queue-5 + R70..R111-
  42-rows; R112-row is the closer, grade-delivered-
  HERE, count-advance rides next triage per closer-
  excluded convention; +1-vs-R112-41/41 via R111-
  closer-to-queued sequential advance). Zero
  emission legs. Append-only HOLDS (ends L5112 =
  R112 body; no truncation in-window L5050-5112).
- R111-closes + R112-closes ride NEXT staging,
  never retro-fold into #108-queue-5.

## 6. Grades owed / gaps (NOT faults)

A129-body-or-2nd-round-carry + P66-body-or-2nd-
round-carry + A130/P67-body-or-1st-round-carry-
next-never-pre-staged + R78/R77-grades + P65-grade
+ R76-grade + A124/A123-record-checks + A122-
record-check + P64-grade + R75-grade + R74-grade +
A121/A120-record-checks + R73-grade + A119/A118-
record-checks + R72/R71-grades + R70-grade + P63-
grade + A116/A115-record-checks + R69-grade +
A114/A113-record-checks + R68-grade + R67/R66-
grades + R65/R64/R63/R62-grades + R61/R60/R59-
record-checks + A111/A110/A109-record-checks +
P62-grade + R58/R57/R55/R56-grades + R54..R47-
grades + R46/R45/R44/R43-tails + R35-record-check
+ R34-25th-round-via-R35 + P59/P58/P57/P56-grades
+ A108..A77-record-checks + A72-body-via-relaunch
+ A73-slot-if-filed + R52-body-or-carry + R112..
R76-notes-DIRECT + R72-R77-DIRECT-grades + R56/
R55/R54/R53/P66..P39-bodies + Q20-APPLY/Q20-bytes
+ R9-beyond-record + HUFTABLE-proofs + Q19-apply +
DEFS-cert-half + G-table/solver + sealed-vector-
legs + budget-cap + LONG-run + N4-bodies-A71 +
R56-section/relocation + below-L7460. (A125/A126/
A127/A128-record-checks + R111/R112-row-grades
SATISFIED-HERE, struck from gaps.)

## 7. Scope / never-cites

Scope: R111-grade + R112-grade + A125/A126/A127/
A128-record-checks + R77/R78-intake-record-checks
+ R35-recheck + R34-recheck + #108-PASS-5/5+42/42
ONLY. Bodies carried via record (never direct,
never beyond grade). Never cite: audit-bodies-
beyond-record / R77/R78-graded / A129/P66-contents
/ R34-body/graded/contents/F / R35-reverted / gate-
flip / 99%-bare / P0-closed-bare / audits-as-
refresh / #108-as-refresh / 81/20-as-current /
79-or-earlier-current.

READS: 4/4 hit (R111-166L + R112-138L + R35-326L +
MAILBOX-L5050-5112). 1 write (this file). No
LZMESH/contact. No commits. AUDIT-R131-CLOSED
(R111-SOUND + R112-SOUND + R35-HOLDS + R34-24th +
#108-PASS-5/5+42/42 + 0-faults-6-INFO).
