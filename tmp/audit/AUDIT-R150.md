# AUDIT-R150 — R131 soundness audit (R131-ONLY; R130 in-flight scoped out)

Date: 2026-09-18. Lane: audit. Wall: read-allow ONLY
(R131-NOTES + R130-retry-x2 + MAILBOX tail L5140-5179).
No base search, no main LZMESH, no evidence, no .c. No commits.

## READS (1 + 0 + tail)
- R131-NOTES: PRESENT 162 lines, FULL DIRECT. Split-3+0
  (A149 + P83 + R97, zero unsat) + T5-R3-intake-note +
  A148-landed-record-carry, both outside split.
- R130-NOTES: ABSENT-3x-ENOENT (initial + retry-x2 per
  brief). Filed-or-flight-scope, never pre-staged.
  R131-ONLY verdict HERE.
- MAILBOX tail L5140-5179 first-hand: R127 L5169-5170 +
  R128 L5156-5157 + R129 L5172-5173 + R132 L5175-5176 +
  R131 L5178-5179 + #109-staging L5159-5167. R130 row
  ABSENT (converges R131-notes + R132-row record).

## VERIFY-1 — A149-CLOSED HOLDS (triple-converge, no fork)
- R131-notes L38-53 DIRECT: A147-verify HOLDS +
  P81-verify HOLDS + R95-verify HOLDS + §VERIFY-4 A148
  TIMING-ARTIFACT (LANDED-after-R129-3x, A143/A145
  precedent, R129-correct-at-R129-no-fault) + body-owed-
  next + 0 faults.
- R131-row L5178-5179: "A149-CLOSED (R129-SOUND-R129-only
  + A147-CLOSED-verify-HOLDS + P81-CLOSED-DIRECT-verify-
  HOLDS + XWALL-R95-INTAKE-verify-HOLDS + A148-TIMING-
  ARTIFACT-...-no-fault + splits/queue/ordering/staging-
  intact + 0-faults-3-INFO; ... 103 lines DIRECT;
  A149-correct-at-A149)". CONVERGES notes verbatim.
- R132-row L5175-5176 (filed-record, corroboration ONLY):
  "A149-CLOSED (R129-SOUND-R129-only + A147-CLOSED-verify
  + P81-CLOSED-DIRECT-verify + R95-INTAKE-verify +
  A148-TIMING-ARTIFACT + ... + 0-faults-3-INFO; ... 103
  lines DIRECT; A149-correct-at-A149)". Same substance,
  no fork. R132's P84/R98/A150 ride NEXT, never graded
  HERE.

## VERIFY-2 — P83-CLOSED-DIRECT HOLDS
- R131-notes L55-71 DIRECT: Gate1-P81-ADOPTED-wholesale
  + Gate2a-R79-fold + Gate2b-R123/R124/R125/R126-intake
  + Gate2c-P82-191L-truncated-in-flight-scope-only +
  0-flips + ends-L5154 + never-pre-staged-per-R89.
- R131-row L5178-5179: "P83-CLOSED-DIRECT (NO-GO;
  NO-11/21-zero-flips-vs-P81 + P81-ADOPTED-wholesale +
  R79-docket-fold-132L + R123/R124/R125/R126-NEW-intake
  + P82-191L-truncated-in-flight-scope-only + ...;
  ends-L5154-SUPERSEDED-by-ends-L5173 timing-no-fault;
  ... 61 lines DIRECT-FULL; P83-correct-at-P83)".
  CONVERGES. Ends-supersede timing-no-fault.

## VERIFY-3 — XWALL-R97-INTAKE-CLOSED HOLDS
- R131-notes L73-88 DIRECT: P60-STAGED-UNSAT-1st-round-
  HERE + mailbox-ZERO-MOVE-ends-L5052 + R96-ADOPTED-
  whole + R93/R95-scope-carry + P59-FOLD + G21-HOLDS +
  open-28-hold + verify-ONLY-never-re-fold.
- R131-row L5178-5179: "XWALL-R97-INTAKE-CLOSED
  (P60-STAGED-UNSAT-1st-round-HERE + R96-record-ADOPTED-
  whole + R93/R95-filed-or-flight-carry + mailbox-zero-
  move-ends-L5052 + P59-FILED-upheld-triple-converge +
  COUNT-NOTE-819/494/1572-rides-next + G21-80/20-HOLDS
  + open-28-hold; ... 94 lines DIRECT; R97-correct-at-
  R97)". CONVERGES.

## VERIFY-4 — T5-R3-INTAKE-NOTE HOLDS (outside split)
- R131-notes L90-100 DIRECT: R3-Q28-close HELD +
  wall-lift Q28-record-check-DIRECT-owed-next-audit
  (R40-rerun-6-OWNS) + never-verdict-item-HERE + other-
  6-riders-scope-only.
- R131-row L5178-5179: "T5-R3-INTAKE-NOTE (Q28-record-
  check-TRIAGE-OWED-next-audit-per-R40-rerun-6; T5-
  RIDERS-R1-7-riders-158L-DIRECT clerk-enumeration-
  never-grade; other-6-riders-carried-scope-only;
  never-cite-Q28-DIRECT-until-check)". CONVERGES.
  Correctly outside split; clerk-enumeration-never-grade
  upheld.

## VERIFY-5 — A148-LANDED-RECORD-CARRY HOLDS
- R131-notes L102-110 DIRECT: landed-record-via-A149-
  §VERIFY-4 + TIMING-ARTIFACT + body-DIRECT-owed-next +
  never-pre-staged-CLOSED-HERE + never-claimed-absent-3x
  (would contradict A149-DIRECT-record).
- R131-row: R129-verify "A148-carry-SUPERSEDED-by-A148-
  landed-record-HERE" + gaps "A148-body-DIRECT-check
  (landed-record-via-A149-SUPERSEDES-R129-A148-2nd-
  round-carry-slot)". R132-row converges ("A148-unsat-
  1st RESOLVED-HERE-via-A149-landed-record" + gaps
  "A148-body-DIRECT-check"). No fork. Handling CORRECT.

## VERIFY-6 — SPLIT/QUEUES/ROWS HOLD
- Split 3+0 zero-unsat HOLDS (A149+P83+R97 all LANDED
  first-try; T5-note + A148-carry outside split per row
  + notes converging).
- #108-queue-5 INTACT L4971-4979 + #109-staging INTACT
  L5159-5167, both rows converging, no fork, R131-closes
  ride NEXT staging, never retro-folded.
- R127 L5169-5170 split-4+0 + R128 L5156-5157 split-3+0
  (out-of-order-before-R127 timing-no-fault) + R129
  L5172-5173 split-3+0+1unsat, ALL first-hand HERE,
  intact, converging notes-vs-row.

## R130-FOLD: SCOPED-OUT (in-flight)
- File ABSENT-3x + row ABSENT-mailbox → filed-or-flight-
  scope-owed-next; splits + slots unknown, never pre-
  staged; storm-timing-no-fault. R131-ONLY verdict.
- Out-of-order NOTE: R132-row (L5175-5176) appended
  BEFORE R131-row (L5178-5179); both read-window-ends-
  L5173 correct-at-window. UPHELD per R128-before-R127
  precedent (cited in R132-row itself). No fork: both
  agree A149-substance + splits + queues. INFO, no fault.

## VERDICT: R131-SOUND-R131-only
3/3 closes verified (A149 + P83 + R97) + T5-R3-note +
A148-carry, all chain-converged no fork. 0 faults.
2 INFO: (1) R130-file+row-owed-next; (2) R132-before-
R131 out-of-order upheld-per-precedent.

## GAPS (ride next, never pre-staged)
A148-body-DIRECT-check + R130-row-if-filed + A150/P84-
body-or-1st-round-carry (R132-filed-row-records ride as
filed, grades owed) + P82-triage-DIRECT-intake (A149-I2)
+ R38-record-check (A149-I3, VERDICT-never-conflate-
XWALL) + Q28-record-check (T5-R3-lift, next-audit-OWNS)
+ A149-record-check + P83-grade + R97-grade + P60-2nd-
round-or-body-track + R93-row-if-filed-track +
R132-row-record-check (P84/R98/A150-scope as filed) +
R129-row-record-check + long grades chain carries per
R131-row-gaps, unchanged.

READS: 1 + 0(3x) + tail. Writes: 1 (this file). Zero
emission legs. No commits. AUDIT-R150-CLOSED.
