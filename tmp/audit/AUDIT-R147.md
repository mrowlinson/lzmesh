# AUDIT-R147 — R127 soundness (A145 + A146 + P79 + R93, split 4+0)

Date: 2026-09-18. Lane: audit. Wall: read-allow ONLY (REFRESH127-NOTES.md +
MAILBOX tail). No base search, no main LZMESH, no evidence, no .c. No commits.

## READS (2/2)
- REFRESH127-NOTES.md: PRESENT, 104 lines, full DIRECT. R127 triage round
  (A145 + A146 + P79 + R93; split 4+0; READS-5/5-there; writes-2-there).
- MAILBOX tail: R126 row L5153-5154 + #109-staging L5156-5164 (clerk intake,
  NOT a refresh) + R127 row L5166-5167 first-hand; file ends L5167.
  R115-R125 rows second-hand via R127-row + R127-notes records (converging,
  no fork).

## §1 — A145-CLOSED verify (RESOLVES-R126-A145-UNSAT-1st-round)
Chain-excerpts:
- R126-row-L5154: "A145-STAGED-UNSAT-carry (absent-3x-ENOENT-1st-round-HERE
  ...)" — unsat opened at R126, 1st round.
- R127-notes-§CLOSES-1: "A145 LANDED AFTER R126's 3x check — TIMING-
  ARTIFACT, A143-precedent, R126-correct-at-R126-no-fault" (via A146-§3).
- R127-notes-§CLOSES-1: "AUDIT-R145-DIRECT-HERE (R125-SOUND-R125-only;
  A143-CLOSED-verify + P77-NO-GO-0-flips-vs-P76-verify + R91-INTAKE-verify;
  split-3+0-zero-unsat-HOLDS + queue-5-intact + R123/R124-intact +
  0-faults-3-INFO; 27 lines; A145-correct-at-A145)".
- R127-row-L5166-5167: "A145-CLOSED (R125-SOUND-R125-only + ... +
  RESOLVES-R126-A145-UNSAT-1st-round ... LANDED-after-R126-3x-check ...
  27 lines DIRECT; A145-correct-at-A145)".
Cross-check: R125 split-3+0 (A143+P77+R91) matches A145's 3-close-verify;
A143-precedent (R124-unsat→R125-landed) is the established timing-artifact
pattern. No 2nd-round carry owed. VERIFY: PASS.

## §2 — A146-CLOSED verify (first-close, LANDED-retry-2)
Chain-excerpts:
- R127-notes-§CLOSES-2: "AUDIT-R146-DIRECT-HERE: R126-SOUND-R126-only;
  A144-CLOSED-verify (RESOLVES-R125-A144-owed-next, 113L) +
  P78-CLOSED-DIRECT-verify (NO-GO, 0-flips-vs-P77, 53L, ends-L5133→L5151) +
  XWALL-R92-INTAKE-verify (R89-adopt + P59-FILED-494L-RESOLVES-R90-P59-UNSAT
  + A92/A93/A94/A95-CLOSED + A96-carry, 1583L, ends-L5046→L5151) +
  A145-artifact-finding; split-3+0+1unsat-MATCH; 0 faults; 98 lines".
- R126-row-L5154: A144-CLOSED 113L + P78 53L + R92 1583L + A145-carry,
  split-3+0+1unsat — every figure A146 verifies MATCHES the R126 row
  first-hand-HERE.
- R127-row: "A146-CLOSED ... LANDED-retry-2-after-2x-ENOENT ...
  first-close-no-prior-unsat-never-pre-staged-per-R89; 98 lines DIRECT".
Absent-2x-then-landed = storm-timing, no fault; never pre-staged per R89
(first-close owed-next per R126-gaps ✓). VERIFY: PASS.

## §3 — P79-CLOSED-DIRECT verify (NO-GO, 0 flips vs P74)
Chain-excerpts:
- R127-notes-§CLOSES-3: "NO-GO; 11-GO+wall/iOS-GO/10-NO-GO; ZERO gate
  flips vs P74; XWALL-R76-fold-493L + #108-R118/R119-NEW-intake +
  #108-STAGED-CARRIED + #107-CARRIED + P74-ADOPTED-wholesale +
  P70/P71-FILED-resolve + P73/P75/P76/P77/P78-filed-or-flight-scope-
  EITHER-WAY (never graded-vs-P75/P76/P77/P78-HERE; sibling-orderings-
  UNASSERTED-merger-owns) + G21-80/20-declared-ACTUAL; ... 1193 lines
  DIRECT-FULL; P79-correct-at-P79".
- R127-row: same substance verbatim (NO-GO + 0-flips-vs-P74 + 493L-fold +
  R118/R119-intake + EITHER-WAY-scope + 1193L).
First-close-no-prior-unsat-never-pre-staged-per-R89 ✓. Sibling-ordering
discipline (UNASSERTED, merger-owns) held. VERIFY: PASS.

## §4 — XWALL-R93-INTAKE-CLOSED verify (intake-verify-ONLY-never-re-fold)
Chain-excerpts:
- R127-notes-§CLOSES-4: "R90-delta + P59-LANDED-DIRECT-RESOLVES-
  R90-P59-UNSAT-1st + R91-P59-UNSAT-2nd + R91-NEW (A96-CLOSED-RESOLVES-
  R90-A96-UNSAT + XWALL-R53-INTAKE-CLOSED + A97-UNSAT-1st-carry) +
  R92-filed-or-flight-UNKNOWN-scope + R49-adopted-via-R53-record +
  #107-UNCHANGED + #108-queue-5-INTACT + R70-R90-chain-REVERIFIED +
  G21-80/20-ACTUAL-HOLDS + ~98%-HOLD + 11/21-HOLDS; 173 lines DIRECT".
- R127-row: same substance verbatim.
Cross-check vs R126-row (R92-record): R92 closed P59-FILED-494L
(RESOLVES-R90-P59-UNSAT) + A96-UNSAT-carry → R93 records P59-LANDED +
A96-CLOSED-RESOLVES-R90-A96-UNSAT: landing chain CONVERGES, no fork.
R90-split-2+0+2u / R91-split-2+0+2u intact per R109-R126-row-records.
R92-filed-or-flight-UNKNOWN correctly scoped (merger reconciles, never
graded-HERE). VERIFY: PASS.

## §5 — split + staging + soundness
- Split 4+0 zero-unsat HOLDS: 4 closes (A145 + A146 + P79 + R93), 0
  carries — all LANDED (A146 retry-2). R126's 1 unsat (A145) resolved
  HERE; R90/R91 P59-unsats + R90-A96-unsat resolved via R92/R93 chain.
- #108-queue-5 intact (L4971-4979, count 5, no truncation) via
  R109-R126-row-records converging; #107-REMAINS-latest-refresh
  (L4923-4967); append-ONLY holds; closes ride NEXT staging.
- #109-staging (L5156-5164) sits between R126 row and R127 row: clerk
  intake (P82 + R38 + v6-scope + Q29-hunt), NOT a refresh, no split
  impact, no fork — INFO only (see §6-INFO-2).
- SOUNDNESS: R127-SOUND-R127-only. 4/4 closes verified against
  first-hand row records + DIRECT notes. 0 faults.

## §6 — faults / INFO
- Faults: 0.
- INFO-1: A146 2x-ENOENT-then-landed + A145 post-R126-landing are both
  storm-timing artifacts; R126-correct-at-R126 and R127-correct-at-R127
  both hold (A143-precedent).
- INFO-2: R127-row + notes say "file ends L5154 pre-append", but #109
  staging (L5156-5164) actually precedes the R127 row (L5166-5167) —
  #109 clerk-append landed between R127's read window (L5100-5154) and
  its row filing. Timing-ordered, no fork: #109 is staging, not a
  refresh; R127's row-records still converge. No fault, no re-verify
  owed.
- INFO-3: A147/P80-body-or-1st-round-carry owed next, never pre-staged
  per R89 — R127 asserts correctly; next round owns.

## Gaps (ride next, never pre-staged)
A145/A146-record-checks-DONE-HERE (§1/§2 — next audit need not redo) +
P79-grade + R93-grade + R127-gaps-tail carried wholesale (A144-record-check
+ P78-grade + R92-grade + A143-record-check + P77-grade + R91-grade +
A142-record-check + P76-grade + R90-grade + A141-record-check + P75-grade +
R89-grade + P74-grade + R88-grade + A140/A139-record-checks + P73-grade +
R87-grade + A138-record-check + P72-grade + R86-grade + P70/P71-grades +
R85-grade + A135/A136/A137-record-checks + R84-grade + P69-grade + R83-grade
+ P68-grade + R82-grade + R81-grade + P67-grade + R80-grade +
A132/A131-record-checks + P66-grade + R79/R78-grades + A128-record-check +
R77-grade + A127/A126/A125-record-checks + P65-grade + R76-grade +
A124/A123-record-checks + A122-record-check + P64-grade + R75/R74-grades +
A121/A120-record-checks + R73-grade + A119/A118-record-checks +
R72/R71-grades + R70-grade + P63-grade + A116/A115-record-checks + R69-grade
+ A114/A113-record-checks + R68-grade + R67/R66-grades + R65/R64/R63/R62-
grades + R61/R60/R59-record-checks + A111/A110/A109-record-checks + P62-grade
+ R58/R57/R55/R56-grades + R54..R47-grades + R46/R45/R44/R43-tails +
R38-record-check + R37-record-check + R35-record-check + R34-39th-round-
via-R38 + P59/P58/P57/P56-grades + A108..A77-record-checks + A72-body-via-
relaunch + A73-slot-if-filed + R52-body-or-carry + A147/P80-body-or-1st-
round-carry-next-never-pre-staged-per-R89 + R126..R76-notes-DIRECT +
R72-R77-DIRECT-grades + R56/R55/R54/R53/P80..P39-bodies + Q20-APPLY/Q20-bytes
+ R9-beyond-record + HUFTABLE-proofs + Q19-apply + DEFS-cert-half + G-table/
solver + sealed-vector-legs + budget-cap + LONG-run + N4-bodies-A71 +
R56-section/relocation + below-L7460).

READS: 2/2. Writes: 1 (this file). Zero emission legs. No commits.
AUDIT-R147-CLOSED.
