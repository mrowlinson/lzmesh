# AUDIT-R145 — R125 soundness (A143 + P77 + R91; split 3+0)

Date: 2026-09-18. Lane: audit. Wall: read-allow ONLY (REFRESH125-NOTES.md + MAILBOX-tail-L5110-5151). No base search, no main LZMESH, no evidence, no .c. No commits.

## READS (2/2)
- REFRESH125-NOTES.md: PRESENT, 28 lines, full. Split-3+0-zero-unsat; queue-5 intact; R123/R124 rows intact.
- MAILBOX tail L5110-5151 first-hand: R112-row L5111-5112 thru R125-row L5150-5151 intact. File ends L5151 post-R125-append.

## CLOSE-VERIFY (3/3, chain-excerpts)
1. A143-CLOSED — RESOLVES-R124-A143-UNSAT-1st-round. Chain: R124-row-L5147-5148 "A143-STAGED-UNSAT-carry (absent-3x-ENOENT-1st-round-HERE...)" → R125-row-L5151 "A143-CLOSED (R122-SOUND-R122-only + R123-absent-3x-scoped-out-there-SUPERSEDED-by-R123-FILED-HERE-L5144-5145-timing-no-fault + ...; RESOLVES-R124-A143-UNSAT-1st-round...; 48 lines DIRECT; A143-correct-at-A143)" → R125-notes-L12 converges same-substance. R122-row-L5141-5142 split-2+0+1unsat PRESENT first-hand, converges A143-R122-record. R123-row-L5144-5145 split-3+0+1unsat PRESENT first-hand, supersede-timing-no-fault stands. PASS.
2. P77-CLOSED-DIRECT — NO-GO 0-flips-vs-P76. Chain: R124-row-L5148 "P76-CLOSED-DIRECT (NO-GO...; 52 lines DIRECT-FULL; P76-correct-at-P76)" → R125-row-L5151 "P77-CLOSED-DIRECT (NO-GO; NO-11/21-zero-flips-vs-P76 + P76-ADOPTED-wholesale + XWALL-R74-docket-fold-1106L + mailbox-zero-new-ends-L5130-R118-latest-there...; first-close-no-prior-unsat-never-pre-staged-per-R89; 53 lines DIRECT-FULL; P77-correct-at-P77)" → R125-notes-L13 converges. First-close-no-prior-unsat holds (no P77-unsat in any row R112-R124). R118-latest/ends-L5130-there SUPERSEDED-by-R119-R124-FILED/ends-L5148 timing-no-fault (all rows first-hand L5129-5148). PASS.
3. XWALL-R91-INTAKE-CLOSED — intake-verify-ONLY. Chain: R125-row-L5151 "XWALL-R91-INTAKE-CLOSED (R84-scope-floor + R85-R90-intake-splits-converge-rows-no-fork + P59-absent-3x-STAGED-UNSAT-2nd-round-carry-scope-only + R89/R90-FILED-direct-scope-records + ...; ends-L5046-SUPERSEDED-by-ends-L5148 timing-no-fault; intake-verify-ONLY-never-re-fold; 94 lines DIRECT; R91-correct-at-R91)" → R125-notes-L14 converges (splits 2+0+2u/3+0+1u/2+0+1u/2+0+1u/4+0/2+0+2u no-fork). P59-2nd-round-carry scope-only (1st at R90-row-L5148 "P59-absent-3x-STAGE-UNSAT-scope-only"), never substance. PASS.

## SOUNDNESS
- Split 3+0 zero-unsat: 3 closes, 0 carries — row-claim matches notes-claim, no orphan unsat (A143-resolved; no other unsat staged at R124 besides A143). HOLDS.
- Queue-5 intact: P35-CLOSED + P36-CLOSED + R33-CLOSED + XWALL-R31-STAGED + A72-STAGED-UNSAT; L4971-4979 second-hand via converging row-records R112-R125 (13 rows, no fork). Staging untouched (append-ONLY). HOLDS.
- R123/R124 rows intact first-hand: L5144-5145 split-3+0+1unsat (A141-CLOSED + P75-CLOSED-DIRECT + R89-INTAKE-CLOSED + A142-UNSAT-there-resolved-via-R124); L5147-5148 split-3+0+1unsat (A142-CLOSED + A143-UNSAT-there-RESOLVED-HERE + P76-CLOSED-DIRECT + R90-INTAKE-CLOSED). HOLDS.
- Supersede-timing-no-fault pattern (R123-filed-here, R119-R124-filed, ends-L5148): each superseded claim converges a PRESENT first-hand row. No bare supersede. HOLDS.
- R125-correct-at-R125: closes scoped to R125 read-window, never pre-stage A144/P78 (owed-next only). HOLDS.

## VERDICT
R125-SOUND-R125-only. 0 faults. 3 INFO (R123-supersede-timing; R119-R124-supersede-timing; ends-L5148-supersede-timing — all no-fault).

## GAPS (ride next, never pre-staged)
A143-record-check + P77-grade + R91-grade + (R125-notes-L26 tail carried wholesale).

READS: 2/2. 1 write (this file). Zero emission legs. No commits. R145-CLOSED.
