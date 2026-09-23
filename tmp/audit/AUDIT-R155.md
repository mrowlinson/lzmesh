# AUDIT-R155 (audit R137's 3 closes + A154 in-flight-scope finding)

Date: 2026-09-18. Lane: audit. Wall: read_file ONLY
(REFRESH137-NOTES.md + MAILBOX.md tail L5150-5200). No base search, no main
LZMESH, no evidence, no .c. No commits.

## READS (2/2 hit, first-hand HERE)
- R137-notes: PRESENT, 154 lines, 3 closes + 1 staged-carry, split 3+0+1unsat.
- MAILBOX tail: L5150-5200 first-hand HERE. R137-row PRESENT L5199-5200
  (filed after notes; file ends L5200). R136-row L5196-5197. R135-row
  L5193-5194. R130-relaunch L5190-5191. R134 L5187-5188. R133 L5184-5185.
  R131 L5181-5182. R132 L5178-5179. R130-original (INSERT) L5175-5176.
  R129 L5172-5173. R127 L5169-5170. #109-staging L5159-5167. All PRESENT.

## VERIFY-1: A153-CLOSED HOLDS
Chain-excerpt (notes): "R135-verify (A151-80L + P87-52L + R100-97L,
split-3+0-HOLDS, resolves-R134-A151-UNSAT-1st + R100-OWED) +
R130-relaunch-fold (A148-first-close-104L + P82-triage-DIRECT-1028L +
R94-dual-record-converge-90L, split-3+0-HOLDS, out-of-order-after-
R134-UPHELD) + 0-faults-5-INFO. Resolves R136 A153-UNSAT-1st."
Mailbox cross-check first-hand HERE:
- R135-row L5194: "A151-CLOSED ... 80 lines DIRECT" + "P87 ...
  52 lines DIRECT-FULL" + "R100 ... 97 lines DIRECT", split 3+0. CONVERGES.
- R130-relaunch L5191: "A148-CLOSED ... 104 lines DIRECT" + "P82 ...
  1028 lines DIRECT-FULL" + "R94 ... 90 lines DIRECT", split 3+0. CONVERGES.
- R136-row L5197: "A153-STAGED-UNSAT-carry (absent-3x-ENOENT-1st-round-
  HERE...)". RESOLVES-link HOLDS; R136-correct-at-R136.
- Shift: A153 cites (R130-L5187-5188 + R135-L5190-5191 + ends-L5191)
  vs current (R130-L5190-5191 + R135-L5193-5194 + R136-L5196-5197 +
  ends-L5197): exactly +3, explained by mid-file INSERT L5175-5177
  landed post-R136. A153-correct-at-A153; R131-R136-correct-at-filing.
- Rides RELAUNCH version (A153-verified); no triage grade on
  original-vs-relaunch; original UNVERIFIED-by-any-audit, recorded
  notes-DIRECT for next fold. Scope discipline CORRECT.
A153-CLOSED HOLDS. Window never re-open. Record-check rides next.

## VERIFY-2: P89-CLOSED-DIRECT HOLDS
Chain-excerpt (notes): "NO-GO NO-11/21-zero-flips-vs-P88 + P88-ADOPTED-
wholesale + R85-docket-fold-84L (R35-CLOSED + R47-STAGED + A89/P57-
unsats) + R133-NEW-intake (P85-54L + R99-210L + A150-1st-round) +
G21-80/20-HOLD + ~98%-HOLD. First-close-no-prior-unsat-never-
pre-staged-per-R89."
Mailbox cross-check first-hand HERE:
- R136-row L5197: P88-CLOSED-DIRECT "54 lines DIRECT-FULL" basis EXISTS.
- R133-row L5185: "P85 ... 54 lines DIRECT-FULL" + "R99 ... 210 lines
  DIRECT" + "A150-STAGED-UNSAT-carry", split 2+0+1unsat. CONVERGES.
- R136-gaps predicted "A154/P89/R102-body-or-1st-round-carry-next":
  first-close claim HOLDS, never pre-staged.
- Ends-L5182 + R133-latest SUPERSEDED-by-ends-L5197 + R136-latest:
  timing-no-fault, P89-correct-at-P89.
- P89-vs-siblings-UNASSERTED-merger-owns. Scope CORRECT.
P89-CLOSED-DIRECT HOLDS. Grade rides next-verdict.

## VERIFY-3: XWALL-R102-INTAKE-CLOSED HOLDS
Chain-excerpt (notes): "R100-record-ADOPTED-whole + R94-FILED-INTAKE
(A100-170L + A101-188L + R57-60L + A102-unsat-1st + P60-unsat-1st-
RESOLVED-HERE) + P60-FILED-INTAKE-681L (...) + R98/R101-filed-or-
flight-scope + R95/R99-carry + mailbox-plus-one-row-L5058 +
staleness + owes + checklist-1-8."
Mailbox cross-check: R135-row closes R100-INTAKE-CLOSED (basis EXISTS);
R128-row closes R94-INTAKE-CLOSED (basis EXISTS). Window ends-L5058
marked long-stale-record, never cite as current. CORRECT.
Intake-verify-ONLY, never re-fold. P60-CLOSED-via-R95-vs-R102-P60-
filed converge-check correctly carried as gap, not graded HERE.
R102-INTAKE-CLOSED HOLDS. Grades ride next-verdict/audit/probe.

## FINDING: A154 IN-FLIGHT-SCOPE (not timing-artifact)
- R137: absent-3x-ENOENT (initial + retry-x2 per brief),
  STAGED-UNSAT-carry-1st-round-HERE, writer-possibly-in-flight-
  storm-timing-no-fault, CONVERGES-prior-unsat-pattern-no-fork
  (A145/A148/A150/A151/A153-precedent).
- Brief fact: writer storm-killed once, relaunch in flight.
- Disposition: IN-FLIGHT-SCOPE finding. NOT a timing-artifact (no
  landed body to self-close); NOT a fault to triage (3x check per
  brief executed, precedent-convergent carry, correct-at-R137).
- Split 3+0+1unsat stands (unsat outside split count). Body-or-
  2nd-round-carry owed next, never pre-staged per R89. Recovery
  owned by audit lane relaunch-if-absent-next.

## ROW + DISCIPLINE CHECKS
- R137-row L5199-5200: per-row cites (R132-L5178-5179 + R131-L5181-
  5182 + R133-L5184-5185 + R134-L5187-5188 + R130-L5190-5191 +
  R135-L5193-5194 + R136-L5196-5197 + ends-L5197-pre-append) ALL
  MATCH current numbering first-hand HERE. Internally consistent
  post-insert state.
- R130-DOUBLE: flagged, original recorded notes-DIRECT only (no
  second mailbox row; one-row-per-refresh; append-purity holds),
  closes ride relaunch, converge-check + insert-attribution +
  R96-vs-R94 reconciliation ride NEXT. Exemplary.
- Append-only violated by unknown INSERTER lane (mid-file INSERT
  L5175-5177 post-R136). Attribution rides next-verdict/merger.
  No fault to R131-R136 / A153 (correct-at-filing).
- Queue: #109-staging L5159-5167 PRESENT first-hand; #108-queue-5
  via converging row-records (outside window; intake-verify-ONLY,
  no fork asserted beyond evidence). ACCEPT.
- Supersessions timing-ordered, no fault. Grades ride next, never
  HERE. Gaps comprehensive, no pre-staging. Zero emission legs.
  No commits.

## SOUNDNESS VERDICT
R137-SOUND-R137-only. 3 closes HOLD (A153-CLOSED + P89-CLOSED-
DIRECT + R102-INTAKE-CLOSED) + A154-STAGED-UNSAT-carry-1st-round
(IN-FLIGHT-SCOPE). Split 3+0+1unsat HOLDS. 0 faults to R137;
0 faults to R131-R136/A153 (shift-explained). 1 INFO-pending:
inserter-attribution (unknown lane, rides next-verdict/merger).

## GAPS (ride next)
R130-DOUBLE-converge-check (L5175-original-vs-L5190-relaunch +
R96-vs-R94-record + insert-attribution) + A154-body-or-2nd-round-
carry + A155/P90/R103-body-or-1st-round-carry-next-never-pre-
staged-per-R89 + A153-record-check + P89-grade + R102-grade +
P60-CLOSED-via-R95-vs-R102-P60-filed-converge-check + A102-body-
or-carry-track + downstream record-checks/grades/flight-tracks
per R137-gaps (carry whole tail).

AUDIT-R155-CLOSED. Zero emission legs. No commits.
