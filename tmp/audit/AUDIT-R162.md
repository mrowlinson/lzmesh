# AUDIT-R162 — R147-SOUND + R146-SOUND + A161-timing-artifact-CONFIRMED (3+2 verify)

Date: 2026-09-18. Lane: audit. Wall: read_file ONLY R147-notes + R146-notes + MAILBOX-tail.
No base search. No main LZMESH. No evidence. No .c. No commits.

## READS (2 notes + tail, first-hand HERE)

- R147-notes: PRESENT tmp/triage/REFRESH147-NOTES.md (3+0: A161+P99+R112; AUDIT PRIMARY).
- R146-notes: PRESENT tmp/triage/REFRESH146-NOTES.md (2+0+1unsat: P98+R111+A161-unsat; FOLD).
- MAILBOX tail: first-hand L5220-5230. R144 L5220-5221 + R145 L5223-5224 +
  R146 L5226-5227 + R147-row-NEW L5229-5230 (filed AFTER R147-notes window).
  File ends L5230 (R147-notes "ends-L5227" correct-at-R147 pre-append; +3 = R147 row).

## VERIFY-1: R147 3 closes — notes↔row EXACT

- A161-CLOSED: notes 166L DIRECT, R145-SOUND + R144-SOUND + dual-A160-converge +
  INSERT-CONFIRMED + 0-faults. Row: "A161-CLOSED (R145-SOUND-R145-only +
  R144-SOUND-R144-only + dual-A160-converge-R144-first-filed-STANDS +
  splits-3+0+3+0-HOLD + INSERT-CONFIRMED-STANDS + 0-faults-HERE;
  RESOLVES-R146-A161-UNSAT-1st-round-storm-timing-no-fault-R146-correct-at-R146;
  166 lines DIRECT; A161-correct-at-A161)". EXACT. ✓
- P99-CLOSED-DIRECT: notes 55L NO-GO zero-flips-vs-P98 + P98-adopted + R95-fold-113L
  + R139-latest-ends-L5203 + R138-ABSENT. Row same + supersede chain
  (ends-L5227 + R146-latest + R138-FILED + R140-landed). EXACT. ✓
- R112-INTAKE-CLOSED: notes 1528L R107-adopt + P62-STAGED-UNSAT-NEW-1st + R98/R99-intake
  + A106/A107 + A106-RESOLVED + A108-carry + P61-row + R62/R63 + R34-12th/13th +
  R34-8th-gap. Row carries every leg verbatim. EXACT. ✓
- Split 3+0 + A162-SCOPE-OWED-outside-split per precedent. HOLD. ✓

## VERIFY-2: R146 2 closes + 1 unsat — notes↔row EXACT

- P98-CLOSED-DIRECT: notes 56L NO-GO zero-flips-vs-P97 + P97-adopted + R94-fold-148L +
  R139-intake + R138-ABSENT + R130-DOUBLE. Row: "P98-CLOSED-DIRECT (NO-GO;
  NO-11/21-zero-flips-vs-P97 + P97-ADOPTED-wholesale + R94-docket-fold-148L +
  R139-NEW-intake + R138-ABSENT-there + R130-DOUBLE-surface ... 56 lines
  DIRECT-FULL; P98-correct-at-P98)". EXACT. ✓
- R111-INTAKE-CLOSED: notes 94L R109-adopt-whole + R110-scope-only + Q25-absent-4th +
  #107-reconfirm + #108-untouched + audits-R70-R100 + checklist-25 + C1-C13. Row
  same incl R100-2+0+2unsat. EXACT. ✓
- A161-STAGED-UNSAT-1st: notes absent-3x-ENOENT. Row: "A161-STAGED-UNSAT-carry
  (absent-3x-ENOENT-1st-round-HERE-initial-plus-retry-x2-per-brief;
  writer-possibly-in-flight-storm-timing-no-fault;
  SUPERSEDES-R145-A161-SCOPE-OWED ...)". EXACT. ✓
- Split 2+0+1unsat. HOLD. ✓

## FINDING: A161 timing-artifact CONFIRMED (R146 unsat → R147 close, no fault)

- Chain: R145 A161-SCOPE-OWED (unspawned-per-brief) → R146 absent-3x-ENOENT
  (initial+retry-x2) STAGED-UNSAT-1st-round, correct-at-R146 → R147 PRESENT
  166L DIRECT-FULL first-try, A161-CLOSED, RESOLVES-R146-UNSAT-1st.
- Row-record joins both ends: R146-row stages it, R147-row resolves it with
  "storm-timing-no-fault-R146-correct-at-R146" attribution intact.
- Writer-in-flight / storm-kill window artifact. Precedent-convergent
  (A151 R134→R135, A153 R136→R137, A154 R137→R139): absent-then-landed
  adjacent-round pattern, never-pre-staged-per-R89, first-close-HERE, no fork.
- R144-vs-R145 A160 timing delta (retry-2 vs first-try) same class: lane-window
  artifact, notes↔row EXACT both lanes, R144-first-filed-STANDS, no fork.

## VERDICT

- R147-SOUND-R147-only (A161-CLOSED + P99-CLOSED-DIRECT + R112-INTAKE-CLOSED +
  split-3+0 + 0-faults). R147-correct-at-R147. STANDS.
- R146-SOUND-R146-only (P98-CLOSED-DIRECT + R111-INTAKE-CLOSED +
  A161-STAGED-UNSAT-1st + split-2+0+1unsat + 0-faults). R146-correct-at-R146. STANDS.
- Faults: 0. Forks: 0. Stale-marks all SUPERSEDED timing-no-fault, carried.

## GAPS (ride next)

A162-record-check + P99-grade + R112-grade + R112-vs-R107..R111-advance + P62-track +
A161-record-check-dual-joins + P98-grade + R111-grade + R111-vs-R108/R109/R110-advance
+ carried-R147-gaps-unchanged-never-retro-fold. Zero emission legs. No commits.
