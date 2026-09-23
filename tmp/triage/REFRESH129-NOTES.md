# REFRESH129-NOTES — triage round 129 (A147 + P81 + R95 CLOSE; A148 STAGE)

Date: 2026-09-18. Lane: triage. Wall: read-allow ONLY (AUDIT-R147 +
AUDIT-R148 + PUBLISH-R81 + XWALL-R95 + MAILBOX tail). No base search, no
main LZMESH, no evidence, no .c. No commits.

## READS (4/5 + tail)
- AUDIT-R147.md: PRESENT, 131 lines, full DIRECT. R127-SOUND-R127-only
  4/4 (A145 + A146 + P79 + R93; split-4+0-zero-unsat-HOLDS; 0 faults,
  3 INFO).
- AUDIT-R148.md: ABSENT-3x-ENOENT (initial + retry-x2 per brief). STAGE
  1st-round-carry-HERE. Writer-possibly-in-flight-storm-timing-no-fault.
- PUBLISH-R81.md: PRESENT, 57 lines, full DIRECT. NO-GO, 0 flips vs P80.
- XWALL-R95.md: PRESENT, 257 lines, full DIRECT. R93-delta + R35-docket
  + R92-NEW intake.
- MAILBOX tail: R127 row L5169-5170 + #109-staging L5159-5167 (clerk
  intake, NOT a refresh) + R128 row L5156-5157 first-hand; file ends
  L5170. R109-R126 rows second-hand via R127/R128-row-records + A147
  converging, no fork.

## §CLOSES-1 — A147-CLOSED (R127-SOUND-R127-only 4/4)
AUDIT-R147-DIRECT-HERE (131 lines): A145-CLOSED-verify
(RESOLVES-R126-A145-UNSAT-1st-round; LANDED-after-R126-3x-check TIMING-
ARTIFACT, A143-precedent, R126-correct-at-R126-no-fault) +
A146-CLOSED-verify (first-close, LANDED-retry-2-after-2x-ENOENT,
never-pre-staged-per-R89) + P79-NO-GO-verify (0 flips vs P74,
493L-fold, EITHER-WAY-sibling-scope, merger-owns) + R93-INTAKE-verify
(P59-LANDED + A96-CLOSED-RESOLVES-R90-A96-UNSAT, landing-chain-
CONVERGES-no-fork); split-4+0-zero-unsat-HOLDS + queue-5-intact +
R123/R124-intact + 0-faults-3-INFO. A147-correct-at-A147.

## §CLOSES-2 — P81-CLOSED-DIRECT (NO-GO, 0 flips vs P80)
PUBLISH-R81-DIRECT-HERE (57 lines FULL): Gate1-P80-ADOPTED-wholesale +
Gate2a-XWALL-R78-fold-1225L-DIRECT + Gate2b-R121/R122-NEW-intake
(A139/A140-CLOSED + P73/P74-CLOSED + R87/R88-INTAKE + A141-UNSAT-1st-
there) + NO-11/21-zero-flips-vs-P80 + G21-80/20-HOLD + ~98%-HOLD.
P81-correct-at-P81 (ends-L5142, R122-latest-there; later-rows-R123-
R128-filed-SUPERSEDE-latest-timing-no-fault). First-close-no-prior-
unsat-never-pre-staged-per-R89. Sibling-orderings-UNASSERTED-
merger-owns held. Grade-owed-next-verdict.

## §CLOSES-3 — XWALL-R95-INTAKE-CLOSED (intake-verify-ONLY-never-re-fold)
XWALL-R95-DIRECT-HERE (257 lines): R93-delta + R35-DOCKET-FOLDED-FIRST
(326L DIRECT-read-HERE, record-only, R35-CLOSED-relaunch-delivered,
R34-carry-x4-window-CLOSED-BY-SUPERSEDE) + R92-NEW (A97/A98-CLOSED +
P59-CLOSED-DIRECT-494L-FILED-CONFIRMED-RESOLVES-R90/R91-P59-UNSAT +
XWALL-R54-INTAKE-CLOSED + A99-UNSAT-1st) + R93/R94-triage-rows-filed-or-
flight-UNKNOWN-scope + #107-UNCHANGED-substance + #108-queue-5-INTACT
+ R70-R91-chain-REVERIFIED + G21-80/20-ACTUAL-HOLDS + ~98%-HOLD +
11/21-HOLDS. R95-correct-at-R95 (ends-L5052-there; later-rows-
SUPERSEDE-timing-no-fault). Grade-owed-next-verdict/audit/probe.

## §STAGE-1 — A148-STAGED-UNSAT-carry (absent-3x-ENOENT-1st-round-HERE)
Initial-plus-retry-x2-per-brief; writer-possibly-in-flight-storm-
timing-no-fault; CONVERGES-prior-unsat-pattern-no-fork; recovery-
owned-by-audit-lane-relaunch-if-absent-next. Body-or-2nd-round-carry
owed next, never pre-staged.

## §QUEUE — #108 count + #107 + R127/R128 rows + #109 staging
- #108-queue-5 INTACT (P35-CLOSED + P36-CLOSED + R33-CLOSED +
  XWALL-R31-STAGED + A72-STAGED-UNSAT; L4971-4979, no truncation;
  second-hand via R127/R128-row-records + A147-record converging).
- #107-zone PRESENT L4923-4967; #107-REMAINS-latest-refresh.
- R128 row L5156-5157 (A146-CLOSED + P80-CLOSED-DIRECT + R94-INTAKE +
  A147-SCOPE-OWED; split-3+0) filed-BEFORE R127 row L5169-5170
  (A145+A146+P79+R93; split-4+0): out-of-order-filing timing-ordered,
  no fork. R128's R127-row-owed-SUPERSEDED-by-R127-FILED-HERE;
  R128's A147-SCOPE-OWED-SUPERSEDED-by-A147-CLOSED-HERE; R128's
  P81/P79-bodies-or-carry-SUPERSEDED-by-P81-CLOSED-HERE + P79-CLOSED-
  via-R127. Both splits intact.
- #109-staging L5159-5167 VERIFIED (P82-CLOSED-DIRECT-NEW-1028L +
  R38-NEW-BASIS-374L + v6-scope + Q29-hunt + #108-CARRY): clerk
  intake, staging-untouched, NOT a refresh, no split impact, no fork.
  P82/R38/v6-grades ride next (never graded HERE).

## §SPLIT — 3+0+1unsat
3 closes (A147 + P81 + R95), 0 retro-folds, 1 carry (A148-1st-round).
REFRESH129-closes ride NEXT staging (never retro-fold into #108-queue-5).

## §GAPS (ride next, never pre-staged)
A148-body-or-2nd-round-carry + A149-body-or-1st-round-carry-next-never-
pre-staged-per-R89 + P82-triage-DIRECT-intake-owed-next (clerk-recorded-
#109-1028L-DIRECT-FULL-never-graded-HERE) + R38-record-check-NEW (#109-
clerk-record-374L) + A147-record-check + P81-grade + R95-grade + R94-grade
+ P80-grade + A146-record-check + P79-grade + R93-grade + A145-record-check
+ A144-record-check + P78-grade + R92-grade + A143-record-check + P77-grade
+ R91-grade + A142-record-check + P76-grade + R90-grade + A141-record-check
+ P75-grade + R89-grade + P74-grade + R88-grade + A140/A139-record-checks +
P73-grade + R87-grade + A138-record-check + P72-grade + R86-grade +
P70/P71-grades + R85-grade + A135/A136/A137-record-checks + R84-grade +
P69-grade + R83-grade + P68-grade + R82-grade + R81-grade + P67-grade +
R80-grade + A132/A131-record-checks + P66-grade + R79/R78-grades +
A128-record-check + R77-grade + A127/A126/A125-record-checks + P65-grade +
R76-grade + A124/A123-record-checks + A122-record-check + P64-grade +
R75/R74-grades + A121/A120-record-checks + R73-grade + A119/A118-record-
checks + R72/R71-grades + R70-grade + P63-grade + A116/A115-record-checks +
R69-grade + A114/A113-record-checks + R68-grade + R67/R66-grades +
R65/R64/R63/R62-grades + R61/R60/R59-record-checks + A111/A110/A109-record-
checks + P62-grade + R58/R57/R55/R56-grades + R54..R47-grades +
R46/R45/R44/R43-tails + R37-record-check + R35-record-check + R34-40th-
round-via-R38 + P59/P58/P57/P56-grades + A108..A77-record-checks + A72-body-
via-relaunch + A73-slot-if-filed + R52-body-or-carry + R128/R127..R76-notes-
DIRECT + R72-R77-DIRECT-grades + R56/R55/R54/R53/P82..P39-bodies + Q20-APPLY/
Q20-bytes + R9-beyond-record + HUFTABLE-proofs + Q19-apply + DEFS-cert-half
+ G-table/solver + sealed-vector-legs + budget-cap + LONG-run + N4-bodies-
A71 + R56-section/relocation + below-L7460.

READS: 4/5 + tail (A148-absent-3x). Writes: 2 (this file + MAILBOX row).
Zero emission legs. No commits. REFRESH129-CLOSED.
