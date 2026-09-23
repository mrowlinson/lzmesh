# AUDIT-R132 — audit-lane (R113-SOUND-R113-only + R114-absent-3x-scoped-out-2nd + R35-CONVERGENCE-HOLDS + R34-CLOSED-24th + 0-faults-6-INFO + #108-PASS-5/5+43/43)

Date: 2026-09-18. Wall: audit lane. Reads (4
items, read-allow ONLY): REFRESH113-NOTES full
DIRECT-HERE (168 lines: split-4+0 + A129/A130-
CLOSED + P66-CLOSED-DIRECT + XWALL-R79-INTAKE-
CLOSED + #108-PASS-5/5+43/43 + R34-24th) +
REFRESH114-NOTES absent-3x-ENOENT (initial +
retry-x2-per-brief; scoped-out-2nd-round-HERE)
+ VERDICT-R35 full DIRECT-HERE (326 lines:
11/21 HOLD 0-flips ~98% convergence basis +
R34-CLOSED-BY-SUPERSEDE + R33-adopted) +
MAILBOX tail DIRECT-HERE (L5050-5115: R92-thru-
R113 rows; file ends L5115 = R113 body; EOF-
confirmed). FORBID honored: no base search, no
main LZMESH, no evidence, no .c. No commits.

## 1. Soundness verdicts

- R113: SOUND-R113-only. Split-4+0-EXACT
  (A129-CLOSED + A130-CLOSED + P66-CLOSED-
  DIRECT + XWALL-R79-INTAKE-CLOSED; zero
  unsat). A129-RESOLVES-R112-A129-UNSAT-1st +
  P66-RESOLVES-R112-P66-UNSAT-1st converge
  R112-row-record (split-2+0+2unsat: A128-
  CLOSED + XWALL-R78-INTAKE-CLOSED + A129-
  UNSAT-1st + P66-UNSAT-1st) every checkable
  cell. A130-R112-scoped-out-SUPERSEDED-by-
  R112-FILED timing-no-fault (standard
  storm-timing pattern; A130-correct-at-
  A130). P66-NO-11/21-zero-flips-vs-P64 +
  XWALL-R63-fold + #108-AUDITS-R106/R107/
  R108/R109/R110 + P64-ADOPTED + G21-80/20
  converges publish chain, zero gate flips.
  R79-intake-verify-ONLY (P56-LANDED-fold +
  R82-NEW + R76-P56-UNSAT-resolved + queue-5-
  UNTOUCHED); never re-folded. R113-row-
  FILED-HERE (L5114-5115 first-hand, split-
  4+0) converges R113-notes-§1 every
  checkable cell. R113-CLOSED (window never
  re-open).
- R114: SCOPED-OUT-2nd-round-HERE (absent-
  3x-ENOENT initial-plus-retry-x2; triage-
  writer-possibly-in-flight storm-timing-no-
  fault). R114-row-owed-next-triage; R114-
  grade rides next audit. Audit-immune.
- R35-convergence: HOLDS. 11/21-0-flips-
  ~98% carried via A129/A130-records +
  P66-NO-11/21-zero-flips-vs-P64 DIRECT-
  record; zero flips asserted anywhere in-
  window. R35-basis (R33-adopted + P56-fold
  + A86-fold + #108-14/14-there) untouched,
  never re-graded. No lane cites R34-body,
  gate-flip, or 99%-bare.

## 2. Fault list: NONE (0 faults)

F1..Fn: zero. INFO-only (6, all verdict-
immune):
- I1 (R114-absent-3x): scoped-out-2nd-
  round-HERE per brief; R113-only audit.
  Recovery-owned-by-triage-next.
- I2 (R79-FIRST-wording): R79-record
  "P56-LANDED-fold-DIRECT-FIRST-NEW" vs
  R77-record (R111-row) earlier "P56-
  LANDED-fold-DIRECT-NEW" — firstness
  wording tension; substance converges
  (P56-LANDED agreed, R76-P56-UNSAT
  resolved, zero fork). Intake-verify-
  ONLY; triage attribution stands.
- I3 (A-lag-window): A129-R34-22nd-there
  + A130-R34-23rd-there vs 24th-HERE —
  standard correct-at-write lag, SUPERSEDED-
  by-carry timing-no-fault, no fork.
- I4 (ends-advance): ends-L5112-at-R113-
  read SUPERSEDED-by-ends-L5115 (R113-row
  filed after) timing-no-fault. Append-
  only HOLDS (no truncation in-window).
- I5 (P66-ends): ends-L5106-there
  SUPERSEDED-by-L5112/L5115 timing-no-
  fault; P66-correct-at-P66.
- I6 (unknowns): R113-§4-gap-docket
  carried whole (A129/A130-record-checks
  + P66-grade + R79-grade + R78/R77/R76-
  grades + A128..A77-checks + P65..P56-
  grades + R52-body-or-carry + A131/P67-
  next + notes-DIRECT + bodies + Q20/R9/
  HUFTABLE/Q19/DEFS/G-table/sealed/budget/
  LONG/N4/R56/below-L7460); never cited
  beyond gap-record.

## 3. R34-window: CLOSED-record, 24th-HERE

- R34 body NEVER landed, NEVER graded,
  NEVER cited beyond unsat-record —
  honored every leg. CLOSED-BY-SUPERSEDE
  (R35 adopts R33 directly; no lane
  solicits R34 body) upheld.
- Count: 24th-round-HERE (R113-notes-§3
  + R112-row-gaps-24th first-hand L5112
  converging). R113-row-gaps-25th FILED-
  HERE first-hand (L5115) — 25th-carry
  LANDED, chain 22nd→23rd→24th→25th
  intact, no skip, no fork.
- Next: 26th-round-carry via R114-row-
  gaps (owed, never pre-staged). Expect
  standing carry, no body. Verdict-immune.

## 4. #108-queue cross-check: PASS-5/5+43/43

- Queue-5 INTACT (P35-CLOSED + P36-CLOSED
  + R33-CLOSED + XWALL-R31-STAGED + A72-
  STAGED-UNSAT; L4971-4979 no truncation;
  via R112/R113-row-records-first-hand +
  R113-notes-DIRECT-record converging).
  COUNT: 5. Staging untouched.
- #107-zone INTACT (PRESENT L4923-4967;
  via R112/R113-row-records + R113-notes-
  carry-record converging same-substance-
  no-fork; intake-verify-ONLY).
- R70..R112 43/43 splits-intact (R70..R87
  18/18 + R88 + R89..R112 24/24; via
  R113-notes-first-hand-§2 + R92..R113-
  row-records-HERE converging; zero
  mismatches). Count: 112-70+1=43 EXACT.
- R113-row-NEW first-hand L5114-5115
  (split-4+0) rides NEXT count (44/44
  expected next audit; never retro-fold).
- #108-PASS-5/5+43/43-HERE. Append-only
  HOLDS (ends L5115 = R113 body, EOF-
  confirmed).

## 5. Scope / never-cites

Scope: R113-close-grade + R114-scoped-out
+ R35-convergence + R34-24th-record +
#108-PASS-5/5+43/43 ONLY. Bodies carried
via close-grade (never beyond grade/
close/intake). Never cite: A129/A130-
graded-beyond-record / P66-graded-beyond-
NO-11/21 / R79-graded / R34-body/graded/
contents/F / R35-reverted / gate-flip /
#108-as-refresh / audits-as-refresh /
81/20-as-current / 99%-bare / P0-closed-
bare / REFRESH-notes-bodies-beyond-wall /
R79-on-later-rows / R114-contents.

READS: 4/4 hit (R113-168L + R114-absent-
3x + R35-326L + MAILBOX-L5050-5115-EOF).
1 write (this file). No LZMESH/contact.
No commits. AUDIT-R132-CLOSED (R113-SOUND-
R113-only + R114-scoped-out-2nd + R35-
HOLDS + R34-24th + 0-faults-6-INFO +
#108-PASS-5/5+43/43).
