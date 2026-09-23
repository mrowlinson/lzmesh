# AUDIT-R148 — audit of REFRESH128 (A146 + P80 + R94 closes)

Date: 2026-09-18. Lane: audit. Reads (2 items, read-allow ONLY):
REFRESH128-NOTES FULL DIRECT (101L) + MAILBOX tail (~55L first-hand:
R113-R128 rows L5114-5157 + #109-staging L5159-5167 + R127-row
L5169-5170 in-window). FORBID honored: no base search, no main
LZMESH, no evidence, no .c. No commits.

## 1. R128 3-close verify (chain-excerpts, first-hand cross-check)

- A146-CLOSED VERIFIED. Chain-excerpt: R126-SOUND-R126-only +
  split-3+0+1unsat + A144-CLOSED + P78-CLOSED-DIRECT + R92-INTAKE-
  CLOSED (3-close-verified) + A145-TIMING-ARTIFACT-self-closes +
  0-faults-4-INFO + 98L-DIRECT + RESOLVES-R126-A146-owed-next +
  first-close-never-pre-staged-per-R89. Converges R127-row A146-
  CLOSED same-substance (R126-sound-only + 3-close-verified +
  timing-artifact + 98L-DIRECT + first-close-per-R89): dual-record
  R127+R128 same-body, no fork (INFO-1, timing-ordered).
- P80-CLOSED-DIRECT VERIFIED. Chain-excerpt: NO-GO + NO-11/21-
  zero-flips-vs-P78 + P78-ADOPTED-wholesale + XWALL-R77-docket-
  fold-448L + R120-NEW-intake + G21-80/20-HOLD + ~98%-HOLD +
  55L-DIRECT-FULL + ends-L5136-SUPERSEDED-by-ends-L5154 (R121-
  R126 rows filed between: R121-L5138/R122-L5141/R123-L5144/
  R124-L5147/R125-L5150/R126-L5153, ordered, first-hand-HERE,
  no fault). Row-vs-notes basis widens P78 to P77/P78 (INFO-2,
  P78-included-both, no contradiction). P79-slot-owed CORRECT-
  at-R128; P79 NOW-FILED-via-R127 (1193L, INFO-3, timing).
  P80-vs-P79-sibling-UNASSERTED-merger-owns STANDS.
- XWALL-R94-INTAKE-CLOSED VERIFIED. Chain-excerpt: R91-scope-
  floor + P59-CLOSED-DIRECT-HERE-819L-RESOLVES-R90/R91-P59-unsat
  + R91-row-intake + R92/R93-filed-or-flight-scope + staleness
  + owes + checklist-1-8 + ends-L5049-SUPERSEDED-by-ends-L5154
  + R92-scope-SUPERSEDED-by-R92-INTAKE-CLOSED-via-R126-row-
  first-hand-HERE (R126-row-L5153-5154 closes R92-intake,
  confirmed) + R93-scope-SUPERSEDED-by-R93-FILED-via-row-
  record (R93-triage-row-L5054-5055-split-3+0-present, distinct
  from XWALL-R93-intake-closed-at-R127; timing-ordered, no
  fault) + intake-verify-ONLY + 90L-DIRECT. P59 multi-resolve
  (R92-494L + R93-LANDED + R94-819L) converging, not forking
  (INFO-4); P59-grade-via-R94 owed-next-verdict.
- A147-SCOPE-OWED (unspawned-scope-only-never-pre-staged-per-
  R89) CORRECT-at-R128. R127-row's A147/P80-owed-next
  SUPERSEDED-by-R128-row-filed-first (INFO-5, concurrent-writes-
  vs-L5154-end-state, timing-no-fault, both-correct-at-write).

## 2. R128 section-2 verifies

- Queue-count (5/5) + #107-zone (L4923-4967) DONE-second-hand
  via R125/R126-row-records-first-hand-HERE + A146-record
  converging: ACCEPTED, records converge, no fork.
- R70-R126 splits DONE (second-hand R70-R124 via R108-R126-row-
  records + first-hand R125-L5150-5151-3+0 + R126-L5153-5154-
  3+0+1u): spot-cross-checked R122/R123/R124/R125/R126 splits
  vs in-window rows — ALL MATCH, no fork.
- #109-staging ABSENT-at-R128-read CORRECT-at-R128 (file ended
  L5154). #109-staging NOW-FILED L5159-5167 clerk-intake
  (P82+R38-NEW-BASIS+v6-scope+Q29; NOT-a-refresh; intake-only-
  never-graded-HERE): post-R128 landing, no fault (INFO-6).

## 3. Post-R128 landings (timing resolutions, no fault)

- R127-row-owed → FILED L5169-5170 (split-4+0: A145+A146+P79+
  R93). A145-CLOSED-via-R127 (27L-DIRECT, RESOLVES-R126-A145-
  UNSAT): R128-carry correct-at-R128, now RESOLVED. A146 dual-
  record converges (see INFO-1). P79-FILED (see INFO-3).
  XWALL-R93-INTAKE-CLOSED-via-R127 (P59-LANDED + R91-P59-2nd-
  resolved + A96-CLOSED): converges R94-fold, no fork.
- A145-finding CARRIED-at-R128 → CLOSED-at-R127: close-branch
  taken, carry retired, no fault.

## 4. Soundness verdict

R128-SOUND-R128-only. 0 faults. 6 INFO (dual-record-A146 /
row-vs-notes-P77-P78 / P79-filed / P59-multi-resolve /
R127-owed-superseded / #109-staging-new). Staging untouched.
Append-only holds. No fork anywhere in R128 scope.

## 5. Record-checks + gaps (owed-next)

- A146-record-check DONE-HERE (R127+R128 dual-record converge
  same-body-98L-same-chain; A146-correct-at-A146 HOLDS).
- A145-record-check DONE-HERE (CLOSED-via-R127-27L-DIRECT,
  resolves-R126-unsat, A145-correct-at-A145 HOLDS).
- Owed-next-verdict: P80-grade + P79-grade + R127-row-grades.
- Owed-next-verdict/audit/probe: R94-grade + R93-grade +
  P59-grade-via-R94 + R91-grade.
- Owed-next-audit: A147-body-or-1st-round-carry + A144-record-
  check + P81-body-or-carry + #109-staging-intake-verify
  (P82/R38/v6-bodies-owed) + full R128-gap-chain-carry
  (P78/R92/A143/P77/R90/A142/P76/A141/P75/R89/P74/R88/A140/
  A139/P73/R87/A138/P72/R86/P70/P71/R85/A135/A136/A137/R84/
  P69/R83/P68/R82/R81/P67/R80/A132/A131/P66/R79/R78/A128/R77/
  A127/A126/A125/P65/R76/A124/A123/A122/P64/R75/R74/A121/A120/
  R73/A119/A118/R72/R71/R70/P63/A116/A115/R69/A114/A113/R68/
  R67/R66/R65/R64/R63/R62/R61/R60/R59/A111/A110/A109/P62/R58/
  R57/R55/R56/R54..R47/R46/R45/R44/R43/R38/R37/R35/R34-39th/
  P58/P57/P56/A108..A77/A72/A73/R52/R126..R76-notes/R72-R77/
  R56/R55/R54/R53/P81..P39/Q20/R9/HUFTABLE/Q19/DEFS/G-table/
  sealed-vector/budget-cap/LONG/N4/R56-section/below-L7460).

READS: 2 items (R128-notes-101L + MAILBOX-tail-~55L).
Writes: 1 (this file). Zero emission legs. No commits.
AUDIT-R148-CLOSED (R128-SOUND-R128-only; 0-faults-6-INFO;
A145/A146-record-checks-DONE; R127-row-filed; #109-staging-new).
