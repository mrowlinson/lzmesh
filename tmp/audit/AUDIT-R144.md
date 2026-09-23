# AUDIT-R144 — audit R124 3-closes + A143 timing-artifact + soundness verdict

Date: 2026-09-18. Lane: audit. Reads (2 items, read-allow ONLY):
REFRESH124-NOTES full DIRECT (97L) + MAILBOX tail DIRECT (L5110-5148,
39L: R112-thru-R124 rows; file ends L5148 post-R124-append).
FORBID honored: no base search, no main LZMESH, no evidence, no .c.
No commits.

## 1. R124 3-close verification (chain-excerpts, notes-vs-row)

- A142-CLOSED-VERIFIED. Notes-L12-15 chain: R121-SOUND-R121-only +
  R122-SOUND-R122-only + R38-CONVERGENCE-HOLDS-11/21-0-flips-~98% +
  R34-window-CLOSED-34th + #108-PASS-5/5 + 0-faults-4-INFO;
  RESOLVES-R123-A142-UNSAT-1st-round; 98L DIRECT; A142-correct-at-A142.
  Row-L5148 (R124) carries SAME chain verbatim-converging (same basis +
  98-lines-DIRECT + correct-at-A142). Prior-unsat-resolution precedent
  HOLDS: staged-1st-at-R123 (row-L5145 A142-STAGED-UNSAT-carry) →
  landed-at-R124; cf. A141 R122→R123 (row-L5145), A139/A140 R120→R121
  (row-L5139), A135 R117→R118 (row-L5130). No fork.
  A142-record-check DONE-HERE (satisfies R124-owed).
- P76-CLOSED-DIRECT-VERIFIED. Notes-L20-27 chain: NO-GO;
  NO-11/21-zero-flips-vs-P75 + Gate1-P75-ADOPTED-wholesale +
  Gate2a-XWALL-R73-docket-fold + Gate2b-R118-NEW-intake-A135/A136/
  A137-CLOSED + XWALL-R84-INTAKE-CLOSED + A138-UNSAT-1st-there +
  G21-80/20-HOLD + ~98%-HOLD; 52L DIRECT-FULL; ends-L5130-SUPERSEDED-
  by-ends-L5145 timing-no-fault. Row-L5148 converges same-substance.
  Supersede-chain SOUND: (a) A135-unsat-at-P75 SUPERSEDED-by-A135-
  CLOSED-via-R118 — row-L5130 confirms A135/A136/A137-CLOSED-AT-R118;
  (b) R66/R72-filed-or-flight-at-R73 SUPERSEDED-by-filed-via-R102/
  R106-rows — R123-row-L5145 + R124-row-L5148 both record R102-split-
  3+0-intact + R106-split-3+0+1u-intact (second-hand-via-row-records,
  converging-no-fork); (c) ends-staleness correctly scoped: P76 wrote
  ends-L5130 (= R118 pre-append zone) vs R124 pre-append L5145; delta
  R119-R123 rows filed between — timing-no-fault. P76-grade
  DONE-HERE: P76-SOUND-P76-only (satisfies R124-owed).
- XWALL-R90-INTAKE-CLOSED-VERIFIED. Notes-L28-32 chain: XWALL-R88-
  delta + R84/R89-rows-BOTH-FILED + P59-absent-3x-STAGE-UNSAT-scope-
  only + R89-flight-unknown-merger-reconciles + staleness + owes +
  checklist-1-8 + carries; P59-STAGED-UNSAT-CONVERGES-R90-row-P59-
  carry timing-ordered-no-fork; intake-verify-ONLY-never-re-fold;
  140L DIRECT; R90-correct-at-R90. Row-L5148 converges same-substance.
  Both-filed HOLDS: R84-row FILED (row-L5130 XWALL-R84-INTAKE-CLOSED-
  AT-R118) + R89-row FILED (row-L5145 XWALL-R89-INTAKE-CLOSED-AT-
  R123). P59-unsat scope-only (publish-lane-owned; cf. P57-at-R115/
  R81-row-L5121 + P58-at-R119/R85-row-L5133 + R121/R87-row-L5139)
  correctly not re-folded. R90-grade DONE-HERE: R90-SOUND-R90-only
  (satisfies R124-owed).
- Split-check: 3+0+1unsat claimed; 3 closes (A142+P76+R90) + 1 unsat
  (A143) = 4 slots MATCH. #108-verify converges: queue-5 (L4971-4979)
  + #107-zone (L4923-4967) + R70-R123 splits + append-only (L5142→
  L5145 sequential, R123 PRESENT L5144-5145) — notes-L36-60 vs
  row-L5148, no fork, staging untouched.

## 2. A143 timing-artifact finding (landed-after-check)

- R124 recorded A143-STAGED-UNSAT-carry absent-3x-ENOENT-1st-round
  (notes-L16-19 + row-L5148: initial-plus-retry-x2-per-brief).
- Per lane-brief (NOT direct-read; body outside read-window, FORBID-
  honored): A143 LANDED 01:44 carrying R122-only SOUND — AFTER
  R124's 3x check window. ENOENT-x3 was TRUE-at-check-time.
- FINDING: R124-A143-unsat = TIMING-ARTIFACT, storm-timing-no-fault,
  writer-in-flight. NOT a R124 fault; NOT a fork; NOT a missing-write.
  A143 SELF-CLOSES on landing-record (R122-only SOUND basis cited).
  2nd-round carry at R125 UNNEEDED — R125 triage resolves A143-unsat-
  1st-round-carry as LANDED-per-AUDIT-R144 (precedent: R112→R113 A130
  scoped-out-there → FILED-HERE, row-L5115 SUPERSEDES-A130).
- Recovery: NONE owed; audit-lane relaunch NOT needed (body exists).
  A143-record-check OWED next audit (verify landing body DIRECT when
  in read-window). R124-owed A143-grade CONVERTS to record-check-owed.

## 3. Soundness verdict

- R124-SOUND-R124-only. 0 faults. Notes-vs-row converge on all 3
  closes + split + #108-verify + append-only. Prior-unsat resolutions
  valid (A142←R123; P76-supersedes←R118/R102/R106; R90-both-filed←
  R118/R123). A143-unsat timing-artifact, self-closing, no-fault.
- Fault count: 0. INFO (4): A143-timing-artifact-self-closes;
  P76-ends-L5130-vs-L5145-scoped; R90-P59-scope-only-publish-owned;
  R124-owed-grades-all-satisfied-here.

## 4. Grades done + gaps carried

- Grades DONE-HERE: A142-record-check + P76-verdict + R90-verdict/
  audit/probe (all 3 R124-owed CLOSED). A143-record-check OWED-NEXT.
- Gaps: A143-record-check (landed-body-DIRECT) + A144/P77-body-or-
  1st-round-carry-next-never-pre-staged-per-R89 + A141-record-check +
  P75-grade + R89-grade + P74-grade + R88-grade + A140/A139-record-
  checks + P73-grade + R87-grade + A138-record-check + P72-grade +
  R86-grade + P70/P71-grades + R85-grade + A135/A136/A137-record-
  checks + R84-grade + P69-grade + R83-grade + P68-grade + R82-grade
  + R81-grade + P67-grade + R80-grade + A132/A131-record-checks +
  P66-grade + R79/R78-grades + A128-record-check + R77-grade +
  A127/A126/A125-record-checks + P65-grade + R76-grade + A124/A123-
  record-checks + A122-record-check + P64-grade + R75/R74-grades +
  A121/A120-record-checks + R73-grade + A119/A118-record-checks +
  R72/R71-grades + R70-grade + P63-grade + A116/A115-record-checks +
  R69-grade + A114/A113-record-checks + R68-grade + R67/R66-grades +
  R65/R64/R63/R62-grades + R61/R60/R59-record-checks + A111/A110/
  A109-record-checks + P62-grade + R58/R57/R55/R56-grades + R54..
  R47-grades + R46/R45/R44/R43-tails + R38-record-check + R37-record-
  check + R35-record-check + R34-36th-round-via-R38 + P59/P58/P57/
  P56-grades + A108..A77-record-checks + A72-body-via-relaunch +
  A73-slot-if-filed + R52-body-or-carry + R123..R76-notes-DIRECT +
  R72-R77-DIRECT-grades + R56/R55/R54/R53/P77..P39-bodies + Q20-
  APPLY/Q20-bytes + R9-beyond-record + HUFTABLE-proofs + Q19-apply +
  DEFS-cert-half + G-table/solver + sealed-vector-legs + budget-cap +
  LONG-run + N4-bodies-A71 + R56-section/relocation + below-L7460.

READS: 2 items (R124-notes-97L + MAILBOX-L5110-5148-39L). Writes: 1
(this file). No MAILBOX append (audit lane; row rides next triage).
No LZMESH contact. No commits. Zero emission legs.
AUDIT-R144-CLOSED (R124-SOUND-R124-only; 0-faults-4-INFO; A143-
timing-artifact-self-closes).
