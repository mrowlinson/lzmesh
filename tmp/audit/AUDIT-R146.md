# AUDIT-R146 — audit R126 (A144 + P78 + R92 closes + A145 artifact)

Date: 2026-09-18. Lane: audit. Reads (2 items, read-allow ONLY):
REFRESH126-NOTES full DIRECT (111L) + MAILBOX tail DIRECT (L5100-5154,
R108-thru-R126 rows; file ends L5154 post-R126-append). FORBID honored:
no base search, no main LZMESH, no evidence, no .c. No commits.

## 1. Verdict: R126-SOUND-R126-only

- Split-check VERIFIED: 3+0+1unsat claimed; 3 closes (A144+P78+R92) +
  1 unsat (A145) = 4 slots MATCH, row L5153-5154 converges notes §1.
- Queue-count + #107-zone + R70-R125 splits: all DONE/second-hand in
  R126 row, converging no-fork; R125 PRESENT L5150-5151 split-3+0
  intact first-hand there, intact here.
- Append-only: R126 row appended L5153-5154, staging untouched, never
  retro-folded into #108-queue-5. HOLD.

## 2. Close-verify (3 closes, chain-excerpts)

- A144-CLOSED-VERIFIED. Chain-excerpt: R124-SOUND-R124-only +
  R124-3-close-verified (A142-record-check + P76-verdict + R90-verdict
  ALL-DONE-THERE) + A143-timing-artifact-self-closes-no-fault +
  0-faults-4-INFO + #108-verify-converging. RESOLVES-R125-A144-owed-
  next; first-close-no-prior-unsat (R125-split-3+0-zero-unsat)
  never-pre-staged-per-R89; 113 lines DIRECT; A144-correct-at-A144.
  Record-check owed-next (this audit: chain coherent, no fault).
- P78-CLOSED-DIRECT-VERIFIED. Chain-excerpt: NO-GO; NO-11/21-zero-
  flips-vs-P77 + P77-ADOPTED-wholesale + XWALL-R75-docket-fold-306L +
  R119-NEW-intake (P70/P71-CLOSED + R85-intake + A138-2nd-carry) +
  G21-80/20-HOLD + ~98%-HOLD. 53 lines DIRECT-FULL; ends-L5133-
  SUPERSEDED-by-ends-L5151 timing-no-fault (delta = R120-R125 rows
  filed between, ordered, no fault); P78-correct-at-P78.
  First-close-no-prior-unsat-never-pre-staged-per-R89. Verdict owed-next.
- XWALL-R92-INTAKE-CLOSED-VERIFIED. Chain-excerpt: R89-adopt-whole +
  P59-FILED-fold-DIRECT-494L-RESOLVES-R90-P59-UNSAT-1st +
  R56/R52-records + R88-unknown-retirements-via-P59 + A92/A93/A94/A95-
  CLOSED-records + A92-UNSAT-RESOLVED-via-R89 + A96-UNSAT-carry +
  P59-UNSAT-RESOLVED-HERE + R51/R52-STAGED-records + R52-two-way-
  converge-question + P58-then-P59-chain-NOW-SATISFIABLE + #107-TAIL-
  RECONFIRMED + #108-STAGING-R89/R90-NEW-intake. Ends-L5046-
  SUPERSEDED-by-ends-L5151 timing-no-fault; intake-verify-ONLY-never-
  re-fold; 1583 lines DIRECT; R92-correct-at-R92.
  Supersede-chain SOUND: (a) R90-P59-unsat SUPERSEDED-by-P59-FILED-
  DIRECT-HERE timing-ordered (R90-correct-at-R90); (b) R89-R52-unknown
  + R89-R56-unknown SUPERSEDED-by-records-via-P59-fold
  (R89-correct-at-R89); (c) R89-R44/R45/R47/R48/R49-in-flight +
  P46/P48/P50-unknown PARTIAL-retired-via-P59 (bodies still owed);
  (d) R89-A92-unsat RESOLVED-by-A92-CLOSED-via-R89.
  Verdict/audit/probe owed-next.

## 3. A145 timing-artifact finding

- R126 staged A145-UNSAT-carry 1st-round absent-3x-ENOENT (initial +
  retry-x2 per brief). Staging CORRECT-at-R126 either way.
- Parent reports A145 LANDED (R125-only SOUND basis) AFTER R126's 3x
  check — same signature as A143 (LANDED-01:44-after-check).
  Body read FORBIDDEN this lane, so landing taken as reported, not
  direct-verified; record-check owed-next-audit.
- FINDING: TIMING-ARTIFACT. A145 self-closes, NO-FAULT to R126.
  R127 closes A145 as first-close RESOLVES-R126-A145-UNSAT-1st-round
  (A143-precedent); no 2nd-round carry owed. R126-correct-at-R126
  regardless of landing order (absent-at-check-time correctly staged).

## 4. Faults + gaps

- Faults: 0. INFO: A145-artifact-reported-not-direct + P78-ends-delta-
  ordered + R92-supersede-chain-4-legs + R125-zero-unsat-owed-next-met.
- Gaps: A145-record-check-or-2nd-round-carry (expect FILED-per-
  artifact) + A146/P79-body-or-1st-round-carry-next-never-pre-staged-
  per-R89 + A144-record-check + P78-grade + R92-grade + A143-record-
  check + P77-grade + R91-grade + A142-record-check + P76-grade +
  R90-grade + A141-record-check + P75-grade + R89-grade + P74-grade +
  R88-grade + A140/A139-record-checks + P73-grade + R87-grade +
  A138-record-check + P72-grade + R86-grade + P70/P71-grades + R85-
  grade + A135/A136/A137-record-checks + R84-grade + P69-grade + R83-
  grade + P68-grade + R82-grade + R81-grade + P67-grade + R80-grade +
  A132/A131-record-checks + P66-grade + R79/R78-grades + A128-record-
  check + R77-grade + A127/A126/A125-record-checks + P65-grade + R76-
  grade + A124/A123-record-checks + A122-record-check + P64-grade +
  R75/R74-grades + A121/A120-record-checks + R73-grade + A119/A118-
  record-checks + R72/R71-grades + R70-grade + P63-grade + A116/A115-
  record-checks + R69-grade + A114/A113-record-checks + R68-grade +
  R67/R66-grades + R65/R64/R63/R62-grades + R61/R60/R59-record-checks
  + A111/A110/A109-record-checks + P62-grade + R58/R57/R55/R56-grades
  + R54..R47-grades + R46/R45/R44/R43-tails + R38-record-check +
  R37-record-check + R35-record-check + R34-38th-round-via-R38 +
  P59/P58/P57/P56-grades + A108..A77-record-checks + A72-body-via-
  relaunch + A73-slot-if-filed + R52-body-or-carry + R125..R76-notes-
  DIRECT + R72-R77-DIRECT-grades + R56/R55/R54/R53/P79..P39-bodies +
  Q20-APPLY/Q20-bytes + R9-beyond-record + HUFTABLE-proofs + Q19-
  apply + DEFS-cert-half + G-table/solver + sealed-vector-legs +
  budget-cap + LONG-run + N4-bodies-A71 + R56-section/relocation +
  below-L7460.

READS: 2 items (R126-111L + MAILBOX-L5100-5154). Writes: 1 (this
file). Zero emission legs. No commits.
AUDIT-R146-CLOSED (R126-SOUND-R126-only; A144+P78+R92-verified;
A145-timing-artifact-self-closes-no-fault; 0-faults).
