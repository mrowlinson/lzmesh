# AUDIT-R143 — R122-ONLY SOUNDNESS (R123 UNLANDED 3x-ENOENT) + R38 CONVERGENCE + R34-WINDOW + #108-QUEUE

Date: 2026-09-18. Lane: audit. Wall: read-allow ONLY (R122-notes + R123-retry-x3 + VERDICT-R38 + MAILBOX-tail). No base search, no main LZMESH, no evidence, no .c. No commits.

## READS (4/4 + retries)
- REFRESH122-NOTES.md: PRESENT, 30 lines, full. Split 2+0+1unsat (P74-CLOSED-DIRECT 1111L + XWALL-R88-INTAKE-CLOSED 145L + A141-STAGED-UNSAT-1st).
- REFRESH123-NOTES.md: ABSENT-3x-ENOENT (initial + retry-x2 per brief). Writer-possibly-in-flight, storm-timing-no-fault. → R123 SCOPED-OUT-HERE; R122-ONLY scope + mark. Recovery: carry to next audit (A141-2nd-round + A142/P75-1st-round there).
- VERDICT-R38.md: PRESENT, 374 lines, full. 11/21 HOLD 0-flips ~98%; DEF-2-EXTENDED; Q28-fold + P73-fold + R114..R118-row-intake; #108-PASS-5/5+46/46-there; G21-80/20-declared.
- MAILBOX.md tail: FIRST-HAND L4923-4967 (#107 zone PRESENT, ends READS-line L4967) + L4971-4979 (queue-5 EXACT, no truncation) + R115/R116/R117/R118/R119/R120/R121/R122 rows L5114-5142 (splits 4+0 / 2+0+1u / 3+0+1u / 4+0 / 2+0+1u / 4+0+1u / 3+0+1u / 3+0+1u / 4+0 / 2+0+1unsat). File ends L5142 (R122 row L5141-5142). No R123 row appended — converges R123-absent.

## 1. SOUNDNESS VERDICT: R122 SOUND (R122-only scope)
- Split arithmetic EXACT: 2 closes + 0 + 1 unsat = 2+0+1unsat ✓.
- P74-CLOSED-DIRECT: NO, 11-GO+wall/iOS-GO/10-NO-GO, zero-flips-vs-P72, XWALL-R71-fold + R117-NEW-intake + P69-FILED-resolve + A135-carry + P72-ADOPTED + G21-80/20 + tree-UNMOVED; ends-L5127→L5139 supersede timing-no-fault; correct-at-P74 ✓.
- XWALL-R88-INTAKE-CLOSED: intake-verify-ONLY-never-re-fold honored; P58-FILED resolves R87-P58-UNSAT-2nd; R88-NEW A91-CLOSED/R50-STAGED/A92-OPEN; R71-R87-reverify; S1-S11 + C1-C13-HOLD + G20-NEW; ends-L5040→L5139 timing-no-fault; correct-at-R88 ✓.
- A141-STAGED-UNSAT-carry: 1st-round absent-3x, never pre-resolved, recovery-owned-by-relaunch ✓ convention-exact.
- Scope retirements CONVERGE first-hand: P70-CLOSED-via-R119 ✓ (R119 row PRESENT L5132-5133, P70-CLOSED-DIRECT); P73-CLOSED-via-R121 ✓ (R121 row PRESENT L5138-5139, P73-CLOSED-DIRECT); P69-FILED-via-R117 ✓ (R117 row, P69-CLOSED-DIRECT); A135-CLOSED-via-R118 ✓ (R118 row, A135-CLOSED); R84-via-R118 ✓ + R86-via-R120 ✓ (R84/R86-INTAKE-CLOSED in rows); A92-carry SUPERSEDED-by-landing-chain (R92-era; scoped, no fork signal).
- Verify discipline HONEST: queue-5 + #107-zone + R70-R114 second-hand-via-converging-row-records (marked as such); R95-R120 ALSO first-hand L5060-5136; R121 first-hand. First-hand-HERE cross-check: queue-5 EXACT ✓, #107-zone PRESENT ✓, R115-R122 rows splits match R122-record ✓, no fork.
- Staging discipline: append-only, staging-untouched, closes ride NEXT staging, never retro-fold ✓.
- R123: unlanded, scoped-out per brief, marked — NOT a fault.

## 2. R38 CONVERGENCE: HOLDS (no fork)
- R38 R114..R118 splits (2+0+1u / 3+0+1u / 4+0 / 2+0+1u / 4+0+1u) = R122-recorded splits EXACT ✓.
- R38 P73-fold (NO-GO 0-flips-vs-P70; P70-ADOPTED + R70-docket + R117-row; ends-L5127) converges R121-row P73 record (P70-ADOPTED + R70-fold + R117-intake; ends-L5127→L5136) ✓ same-substance.
- R38 G21-80/20-declared converges R122 G21-80/20-HOLDS ✓. R38 11/21-HOLD-0-flips converges R122 chain ✓.
- R38 #108-PASS-5/5+46/46-there = R118-row-record convention carried second-hand (A136/A137-era R70..R115 = 46 rows; faithful carry, no independent count claim) ✓; R122 extends chain to R121/R122 with queue-5 intact ✓.
- R38 oweds (R37-pins, R114-R118-notes-bodies, R71-R84-tails, DEF-2-apply-edit) NOT claimed graded by R122; ride in R122 gaps ✓ never beyond grade.
- DEF-2-EXTENDED carried, never re-graded, never cited as G-gate ✓.

## 3. FAULT LIST: 0 FAULTS
- F1..Fn: NONE. (Expect-0 met.)
- INFO (verdict-immune, non-faults): I1 R123-absent-3x-carry-next; I2 A141-2nd-round-carry-owed; I3 A142/P75-1st-round-owed-next-never-pre-staged-per-R89; I4 P74/R88-grades-owed-next; I5 A139/A140-record-checks-owed; I6 R38/R37/R35-record-checks + R34-35th-round-owed-next.

## 4. R34-WINDOW-CLOSED RECORD
- UPHELD: R34-CARRIED-UNSAT-via-R35, window CLOSED-BY-SUPERSEDE, never graded, never cite R34-body/contents/F ✓.
- Round count advances clean: R121-row R34-33rd-via-R38 → R122 R34-34th-via-R38 ✓ joins inform-not-close.
- R38-record-check rides gap chain (R38 joins, not closes) ✓.

## 5. #108-QUEUE CROSS-CHECK: PASS
- Queue-5 INTACT first-hand L4971-4979: P35-CLOSED + P36-CLOSED + R33-CLOSED + XWALL-R31-STAGED + A72-STAGED-UNSAT; no truncation ✓.
- #107-zone PRESENT first-hand L4923-4967; #107-REMAINS-latest-refresh; intake-verify-ONLY-never-re-fold ✓.
- Staging untouched: rows R70..R122 append-only, no retro-fold into queue-5 ✓.
- R121 L5138-5139 split-4+0 intact ✓ (A139/A140 + P73 + R87). R122 L5141-5142 split-2+0+1unsat intact ✓ (P74 + R88 + A141-unsat). File ends L5142 ✓.
- R122's "file ends L5139 pre-append" = correct-at-R122 (R121-ended L5139; R122 row appended after) ✓ timing-no-fault.

## 6. GAPS (owed next, never pre-staged)
A141-body-or-2nd-round-carry + A142/P75-body-or-1st-round-carry + R123-body-or-1st-round-carry (unlanded-HERE) + P74-grade + R88-grade + A139/A140-record-checks + P73-grade + R87-grade + A138-record-check + P72-grade + R86-grade + P70/P71-grades + R85-grade + A135/A136/A137-record-checks + R84-grade + P69-grade + R83-grade + P68-grade + R82-grade + R81-grade + P67-grade + R80-grade + A132/A131-record-checks + P66-grade + R79/R78-grades + A128-record-check + R77-grade + A127/A126/A125-record-checks + P65-grade + R76-grade + A124/A123-record-checks + A122-record-check + P64-grade + R75/R74-grades + A121/A120-record-checks + R73-grade + A119/A118-record-checks + R72/R71-grades + R70-grade + P63-grade + A116/A115-record-checks + R69-grade + A114/A113-record-checks + R68-grade + R67/R66-grades + R65/R64/R63/R62-grades + R61/R60/R59-record-checks + A111/A110/A109-record-checks + P62-grade + R58/R57/R55/R56-grades + R54..R47-grades + R46/R45/R44/R43-tails + R38-record-check + R37-record-check + R35-record-check + R34-35th-round-via-R38 + P59/P58/P57/P56-grades + A108..A77-record-checks + A72-body-via-relaunch + A73-slot-if-filed + R52-body-or-carry + R122..R76-notes-DIRECT + R72-R77-DIRECT-grades + R56/R55/R54/R53/P75..P39-bodies + Q20-APPLY/Q20-bytes + R9-beyond-record + HUFTABLE-proofs + Q19-apply + DEFS-cert-half + G-table/solver + sealed-vector-legs + budget-cap + LONG-run + N4-bodies-A71 + R56-section/relocation + below-L7460.

READS: 4/4 (R122-full + R123-absent-x3 + R38-full + MAILBOX-tail-first-hand). 1 write (this file). Zero emission legs. No commits. R143-CLOSED.
