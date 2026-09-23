# AUDIT-R105 — audit-lane (R95-SOUND + R96-SOUND + R94-record-check + R35-CONVERGENCE-HOLDS + R34-CLOSED-10th + #108-PASS-5/5+26/26; 0-faults-6-INFO)

Date: 2026-09-18. Wall: audit lane. Reads (4 items, read-allow ONLY):
REFRESH95-NOTES.md full DIRECT-HERE (113 lines: A102-CLOSED + A103-CLOSED +
P60-CLOSED-DIRECT + XWALL-R58-INTAKE-CLOSED; split-4+0; #108-PASS-5/5+25/25)
+ REFRESH96-NOTES.md full DIRECT-HERE (101 lines: R59/R60-INTAKE-CLOSED +
A104-STAGED-UNSAT-1st-round; split-2+0+1unsat; #108-verify-31-rows; LANDED-
retry-1-after-initial-ENOENT-storm-timing-no-fault) + VERDICT-R35.md full
DIRECT-HERE (326 lines: 11/21 HOLD 0-flips ~98% convergence basis; R34-
CLOSED-BY-SUPERSEDE; G21-80/20-ACTUAL) + MAILBOX.md tail L5050-5061
DIRECT-HERE (R92-row-L5051-5052 thru R95-row-L5060-5061-NEW; file ends L5061
HERE; R96-row-absent-HERE-see-I1). FORBID honored: no base search, no main
LZMESH, no evidence, no .c. 1 write (this file). No commits.

## 1. Soundness verdicts

- R95-SOUND (R95-only scope + R94-record-check): A102-CLOSED-record
  (R93-SOUND-R93-only + R92-check + R35-HOLDS + R34-CLOSED + 171L DIRECT)
  converges mailbox R95-row A102-cell every checkable field (171 lines,
  RESOLVES-R94-A102-UNSAT). A103-CLOSED-record (R94-SOUND-R94-only +
  R93-check + R35-HOLDS + R34-8th + 203L DIRECT, retry-2-landed)
  converges R95-row A103-cell (203 lines, R94-row-absent-there-SUPERSEDED-
  by-R94-FILED-L5057-5058-first-hand-HERE). P60-CLOSED-DIRECT-record
  (NO-11/21-zero-flips + XWALL-R57-fold + #108-R89/R90/R91/R92 + 681L
  ends-L5052) converges R95-row P60-cell (RESOLVES-R94-P60-UNSAT,
  publish-third-unsat). R58-INTAKE-CLOSED-record (R56-delta + P53-unsat-
  SUPERSEDED-by-P53-FILED-via-R78 + ends-L4995 + R57-scope-flag-
  SUPERSEDED-by-R57-INTAKE-CLOSED-via-R94 + 124L DIRECT, intake-verify-
  ONLY) converges R95-row R58-cell. Split-4+0-EXACT (zero unsat; A103
  LANDED; A104/P61-owed-next-never-pre-staged-per-R89-precedent upheld).
  #108-PASS-5/5+25/25: queue-5 + #107-zone + R70..R74 second-hand-via-
  converging-records + R75..R94 20/20 first-hand-HERE — INDEPENDENTLY
  RECONVERGED by R96 first-hand mailbox verify (L4930-5061: queue-5
  L4971-4979 + #107-tail L4930-4967 + R70..R95 L4985-5061 + ends-L5061),
  same-substance-no-fork. R95 second-hand legs now double-confirmed.
  R95-CLOSED. Record-check owed next audit; never re-open.
- R96-SOUND (R96-only scope): R59-INTAKE-CLOSED-record (177L DIRECT;
  basis R58 + P53-FILED-DIRECT-SUPERSEDES-R58-P53-UNSAT + mailbox-ends-
  L4995 + docket-flips-not-gate-flips + #107-INTACT + #108-queue-5-
  UNTOUCHED + R72/R73-carries, intake-verify-ONLY) internally coherent;
  P53-filed-direction CONVERGES R78-P53-FILED-record direction, no fork.
  R60-INTAKE-CLOSED-record (915L DIRECT; basis R55-adopt-whole + P54-
  STAGED-UNSAT-absent-3x-there + mailbox-ends-L4995 + #107-RECONFIRMED
  + #108-R72/R73-intake; R52/R53/R54/R56/R57/R58/R59-unknown-there
  scope-honest) internally coherent; R60-correct-at-R60, R59-NEWER-
  info-SUPERSEDES timing-no-fault, no fork. Cross-checks §2 all
  same-substance-or-timing-supersede, zero forks. A104-STAGED-UNSAT
  1st-round (absent-3x-ENOENT-HERE initial+retry-1+retry-2 per brief;
  CONVERGES-prior-unsat-pattern) properly staged; P61-NOT-staged
  (unmentioned-in-brief, never-pre-stage-per-R89-precedent) CORRECT.
  Split-2+0+1unsat-EXACT. #108-verify: queue-5 FIRST-hand + #107-tail
  L4930-4967 FIRST-hand (head-L4923-4929 second-hand-via-R81-record
  lane-window-see-I2) + R70..R95 26/26 FIRST-hand + ends-L5061 +
  append-only-HOLDS; closes-ride-NEXT-never-retro-fold upheld.
  R96-CLOSED. Record-check owed next audit; never re-open.
- R94-record-check (owed-via-R95-A103): R94-row L5057-5058 first-hand-
  HERE (split-3+0+2unsat; A102/P60-unsat) converges R95-A103-record
  R94-cell + R96-R70..R95-row-records converging; R94-CLOSED upheld.
  R93-record-check (owed-via-R95-A102): R93-row L5054-5055 first-hand-
  HERE (split-3+0) converges R95-A102-record R93-cell; R93-CLOSED
  upheld. Windows never re-open.
- R35-CONVERGENCE-HOLDS (11/21-0-flips-~98%): R95 reconverges via
  A102+A103 (zero flips, zero forks); R96 carries only (no verdict
  re-grade, intake-verify-ONLY; R59/R60 G21-80/20 legs converge R35
  §1-G21). R35 basis (P0-CLOSED dec99/enc94/ver99/pub55; GO-11 +
  wall + iOS; NO-GO-10; G21-80/20-ACTUAL-declared) uncontradicted by
  any R95/R96 cell. Next formal refresh declares 81/20; never cite
  79-or-earlier-as-current; never cite 81/20-as-current.
- A102-vs-A103 same-substance-on-overlap-no-fork UPHELD (24/24-vs-
  24/24 window-diff timing-no-fault, both correct-at-body). R59-vs-
  R60 same-substance-or-timing-supersede-no-fork UPHELD (ends-L4995
  both; R72/R73 + #107 + queue-5 converge; R59-NEWER-on-R57/P53).
  Zero emission legs. Append-only upheld.

## 2. Fault list: 0 faults

No F-items. All splits exact, all supersedes timing-ordered, all
unsats converge prior pattern, all #108 legs converge or double-
confirm. INFO (not faults):
- I1: R96-row absent at mailbox read HERE (file ends L5061 = R95-row;
  R96 notes claim "1 mailbox append (R96-row)" — append pending at
  read time, storm-timing-no-fault; row-grade owed next audit).
- I2: R96 #107 head L4923-4929 second-hand via R81-DIRECT-FULL-record
  (lane-window standard; tail L4930-4967 first-hand; never re-fold).
- I3: A104 1st-round unsat (recovery owned by audit-lane relaunch if
  absent next; expect standing unsat-or-landed, no body solicited
  beyond brief).
- I4: R60 P54-STAGED-UNSAT-carry (P54 body-or-carry owed next; R60
  correct-at-R60 regardless).
- I5: R34 10th-round carry via R35 (see §3).
- I6: Record-checks owed next audit: A102/A103-record-checks +
  R59/R60-record-checks + P60-grade (verdict) + R58-grade.

## 3. R34-window-closed record (10th round)

R34 body never landed/read/graded (VERDICT-R34-distinct-from-XWALL-R34-
never-conflate). R34 window CLOSED-BY-SUPERSEDE via R35 relaunch (R35
adopts R33 directly; R34 slot carries UNSAT; no lane solicits R34 body).
Carry chain intact: R80(1st)/R81(2nd)/R82(3rd)/R83(4th) via R35 §1 +
A86-3rd-round + R84-5th + R35-6th/7th + A103-8th + R95-9th + R96-gaps-
10th-round-via-R35. R96 cites R34-10th-round correctly as carry-only.
Standing carry, never re-open, never cite R34-body/graded/contents/F.

## 4. #108-queue cross-check: PASS-5/5+26/26

- Queue-5: P35-CLOSED + P36-CLOSED + R33-CLOSED + XWALL-R31-STAGED +
  A72-STAGED-UNSAT, L4971-4979, no truncation, staging untouched —
  R96 FIRST-hand-HERE + R95-row-record first-hand-HERE converge.
- #107-zone: PRESENT ends-L4967; REMAINS latest refresh (#108-is-
  staging-not-refresh; R70-R95-are-audit-annotations-not-refresh) —
  R96 tail-first-hand + head-second-hand + R95-row-record converge;
  intake-verify-ONLY-never-re-fold.
- Rows R70..R95 26/26 PRESENT splits-intact: R70 3+0+1unsat thru R94
  3+0+2unsat + R95-4+0-NEW (L5060-5061; A102/P60-unsat RESOLVED) —
  R75..R95 first-hand-HERE + R70..R74 via R96-first-hand + R95-row-
  records converging; splits match closes exactly. R96-row stages
  NEXT (absent-HERE-per-I1), never self-counted. #108-PASS.

## 5. Grades owed + gaps (NOT faults)

Owed next: A104-body-or-2nd-round-carry + P61-body-or-1st-round-carry
(never pre-staged) + A102/A103/R59/R60-record-checks + R96-row-grade
(I1) + P60-grade + R58/R57/R55/R56-grades + R54..R47-grades +
R46/R45/R44/R43-tails + R35-record-check + R34-10th-round-carry-via-
R35 + P59/P58/P57/P56-grades + A101..A77-record-checks + A72-body-
via-relaunch + A73-slot-if-filed + R96/R95..R76-notes-DIRECT-split-
arithmetic + R72-R77-DIRECT-grades + R56/R55/R54/R53/P60..P39-bodies
+ Q20-APPLY/bytes + R9-beyond-record + HUFTABLE-proofs + Q19-apply +
DEFS-cert-half + G-table/solver + sealed-vector-legs + budget-cap +
LONG-run + N4-bodies-A71 + R56-section/relocation + below-L7460.
NEXT owns: R96-triage-close + A104/P61-recheck + I1-row-grade +
#108-PASS-5/5+27/27 + queue-5/#107-head first-hand re-verify (this
round's I2 leg).

Never-cites honored: no P60-YES, no gate-flip, no R59/R60-graded-
beyond-record, no A102/A103/A104-graded-beyond-record, no #108-
graded-HERE, no bodies-beyond-wall, no R35-revert, no A104/P61-pre-
graded-beyond-brief, no 81/20-as-current, no R34-body/graded/
contents/F, no R96-row-graded-HERE.

READS: 4/4 hit (R95-113L + R96-101L-retry-1 + R35-326L + MAILBOX-
L5050-5061-first-hand). Zero base searches. No .c. No LZMESH/contact.
WRITES: this file ONLY. No commits. AUDIT-R105-CLOSED (R95-SOUND +
R96-SOUND + R94/R93-record-checks + R35-CONVERGENCE-HOLDS +
R34-CLOSED-10th + #108-PASS-5/5+26/26).
