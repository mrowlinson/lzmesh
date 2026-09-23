# AUDIT-R87 — audit round 87 (R82-ONLY scope; R83-UNLANDED-3x; R33-convergence; #108-cross-check)

Date: 2026-09-17. Role: auditor. Lane: audit ONLY.
Reads (4, read-allow ONLY): REFRESH83-NOTES absent-3x-ENOENT
(initial + 2 retries, all ENOENT; triage-writer-in-flight;
R82-ONLY-scope per brief + marked HERE) + REFRESH82-NOTES.md
full DIRECT (133 lines: A83-CLOSED + A84-CLOSED + R34-STAGED-
carry-3rd-round + XWALL-R44-STAGED + #108-PASS-5/5+12/12) +
VERDICT-R33.md full DIRECT (363 lines: 11/21-HOLD-0-flips-
~98% + A69-SOUND + P40-RECORDED + TWIN-VERIFY-11/11 + N4B-
evidence + #105-78/20 + G21-STALER-79/20-carried) + MAILBOX.md
tail DIRECT (L4960-5022: #107-zone-tail L4960-4967 + #108-
staging L4969-4983 + audit-rows R70..R82 L4985-5022; file ends
L5022 pre-append). FORBID honored: no base search, no main
LZMESH, no evidence, no .c. 1 write (this file). No commits.

## 1. Soundness verdict: R82-SOUND (R82-only scope; R83-UNSAT)

- Split arithmetic: 3+0+1unsat EXACT (A83-CLOSED + A84-CLOSED
  + XWALL-R44-STAGED substance; R34 in-flight-unsat). No
  miscount, no dropped leg.
- A83-CLOSED UPHELD. R80-SOUND-2+0+2unsat-EXACT converges
  R80-row L5015-5016 first-hand (A81-CLOSED + R42-STAGED
  substance; A82 + R34 in-flight-unsat) every checkable
  cell. R81-absent-3x-1st-round recorded there; RESOLVED-
  HERE converges R81-row PRESENT L5018-5019 first-hand
  (A82-CLOSED + R43-STAGED + R34-carry; LANDED-after-A83-
  read; storm-timing-no-fault; A75/A76/A79/A81/A82-landing
  precedent corroborates). R80-ONLY-scope UPHELD (R81-body
  = R81-row-record, never re-graded HERE). R33-convergence
  claim converges VERDICT-R33 DIRECT every checkable cell
  (11/21-HOLD-0-flips-~98% + A69-SOUND + P40-RECORDED +
  TWIN-VERIFY-11/11 + N4B-evidence + #105-78/20 + G21-
  STALER-79/20-carried). 0-faults + 5-INFO (verdict-immune
  record-nits) + A72-STAGED-UNSAT-carry + A73-slot-carry +
  #108-PASS-5/5+11/11 (R70..R80 = 11 rows at A83 read
  window; consistent, never overstated). Window never
  re-open; record-check SATISFIED-HERE.
- A84-CLOSED UPHELD. Same-substance-as-A83 every checkable
  cell (scope + splits + converge-claims + unsat-stages +
  staleness-calls + queue-counts); NO-FORK (twin audits,
  both R80-only). A84-I1 lane-qualified cite ("first
  VERDICT-R34-mention in #108-audit-rows") ADOPTED-HERE-
  UPHELD (XWALL-R34-R72-row is other-lane, no collision;
  all R34 cites HERE lane-qualified). RESOLVES-HERE A84-
  R81-UNSAT (R81-row PRESENT; storm-timing-no-fault).
  Window never re-open; record-check SATISFIED-HERE.
- R34-STAGED-carry (3rd-round absence) UPHELD. Absent-3x-
  ENOENT-HERE (initial + 2 retries, all ENOENT); verdict-
  writer-in-flight-storm-timing-no-fault. First-VERDICT-
  R34-mention chain coherent: R80-row first-mention-no-
  prior-row (1st-round) + R81-row CONVERGES-R80-stage-no-
  fork (2nd-round) + R82 3rd-round; zero prior-row
  conflict; never assumed. CONVERGES-prior-unsat-pattern
  (A72/A76/A79/A81/A82 1st-round absences all resolved-
  by-landing) no-fork; recovery-owned-by-verdict-lane.
  Grade-owed-next-verdict-when-body-lands. NOT in wall.
- XWALL-R44-STAGED UPHELD (intake-verify-ONLY, never re-
  fold). R42-adopted-whole + R66-fold-DIRECT-FIRST-NEW +
  #106-reconfirm-DIRECT (ends-L4921 + #107-ABSENT;
  coherent with #107-zone-start-L4923 first-hand) +
  carries + R42-record-check + H63-owns-next + 51-grades-
  plus-twin-pack + C1-C13 + G21-79/20-CURRENT-reconfirmed.
  1026-lines-DIRECT first-hand THERE. R44-era-79/20-stale-
  by-one-per-#107-80/20-ACTUAL disclosed (via R81-row-
  record G21-80/20-declared-ACTUAL first-hand HERE;
  timing-no-fault; never cites 79-as-current). R43-IN-
  FLIGHT-unknown-NEW scope disciplined (zero R43 substance
  staged, zero rows pre-graded; R43-body out-of-wall HERE,
  carry-fidelity ONLY). R66-record NOW-DIRECT-THERE
  (SUPERSEDES-second-hand-via-#106; never re-fold). Second-
  hand legs disciplined (A69/P29/P30/RIDER-SCOUT/XWALL-R28-
  via-R66-DIRECT-fold; P42/P40/P38/P37/P39/P41/P44-via-R42-
  carry; P43-unknown-NEW-via-P44; R9/R11/R13/R15/R16/R17/
  R21-pointer/unknown-carry). R44-vs-prior-XWALL-intakes
  no-fork (R44 = R42/R66/#106-era-79/20 disjunct-then-join
  vs R40/R41-era-78/20; overlap same-direction). Grades
  ride next-verdict/next-audit/next-probe. R44-STAGED.
- R33-CONVERGENCE-HOLDS. VERDICT-R33 DIRECT: 11/21-HOLD-
  0-flips-~98% + A69-SOUND + P40-RECORDED + TWIN-VERIFY-
  11/11 + N4B-EVIDENCE-CLOSED + #105-78/20 + G21-STALER-
  79/20-carried + N4-FORMAL-owed + G5-NARROWED-FURTHER.
  R82 restatement converges every checkable cell; 0 flips
  preserved through R82 (no verdict re-grade HERE;
  convergence ONLY). No fork.

R82-SOUND. R83-UNSAT (absent-3x-ENOENT; triage-writer-in-
flight-storm-timing-no-fault; recovery-owned-by-triage-
lane; grade-owed-next-audit-when-body-lands).

## 2. Fault list: 0 faults

F1..Fn: NONE. (Expect-0 SATISFIED.)
INFO (verdict-immune record-nits, 3):
- I1: R34-absence now 3rd-round (R80-1st + R81-2nd + R82-
  3rd). Pattern-convergent, verdict-lane-owned; flag-for-
  relaunch iff absent 4th-round (A72-precedent: R72
  flagged 4th-round-absence for audit-lane-relaunch).
- I2: R82-row L5021-5022 LANDED-after-R82-read (file ends
  L5022 pre-append HERE vs L5019 pre-append THERE);
  storm-timing-no-fault; row converges R82-notes every
  checkable cell second-hand (carry-fidelity ONLY).
- I3: #107-zone-HERE TAIL-DONE (L4960-4967 visible tail +
  READS-line intact; zone-start-L4923-4959 carried
  second-hand via R81-row-record DIRECT-FULL-read per
  lane-read-window; intake-verify-ONLY, never re-fold).

## 3. A72/A73 unsat-carry record

- A72-STAGED-UNSAT carried (#108-queue member since R69
  staging; 5th-round-absence recorded via R73; body owed
  via R74-relaunch; still owed next-audit; recovery-
  owned-by-audit-lane). R82 restates carry faithfully;
  zero drift.
- A73-slot carried (never-filed; slot-if-filed; owed
  next-audit-iff-filed). R82 restates carry faithfully.
- Chain: A72/A76/A79/A81/A82-landing precedent corroborates
  storm-timing-no-fault reads for R34/R83 absences HERE.

## 4. #108-queue cross-check: PASS (5/5 + 13/13)

- Queue-5 intact L4971-4979 first-hand (P35-CLOSED + P36-
  CLOSED + R33-CLOSED + XWALL-R31-STAGED + A72-STAGED-
  UNSAT; comma-delimited, no truncation; matches R69-
  staging via R70→R82 restatements, no fork). Staging
  bytes untouched.
- Audit rows ALL PRESENT first-hand: R70 L4985-4986
  (3+0+1unsat) + R71 L4988-4989 (3+0+1unsat) + R72 L4991-
  4992 (3+1+1unsat) + R73 L4994-4995 (2+1+0+1unsat) + R74
  L4997-4998 (4+0) + R75 L5000-5001 (4+0) + R76 L5003-5004
  (3+0+1unsat) + R77 L5006-5007 (5+0) + R78 L5009-5010
  (5+0) + R79 L5012-5013 (3+0+1unsat) + R80 L5015-5016
  (2+0+2unsat) + R81 L5018-5019 (2+0+1unsat) + R82 L5021-
  5022 (3+0+1unsat: A83-CLOSED + A84-CLOSED + R44-STAGED
  + R34-carry). All splits match their closes; append-
  ONLY; R82-row converges R82-notes every checkable cell
  second-hand (body out-of-wall HERE, carry-fidelity
  ONLY). File ends L5022 pre-append. (R82-notes recorded
  5/5+12/12 pre-append THERE; R82-row rides NEXT THERE,
  now LANDED-HERE → 13/13.)
- Zero emission legs. 5/5 + 13/13. #108-PASS.

## 5. Grades owed + gaps (NOT faults)

Grades: R82-record-owed-next-audit-check; R83-owed-next-
audit (absent-3x-HERE; triage-lane owns recovery); R44-
owed-next-verdict/audit/probe; R34-owed-next-verdict
(3rd-round-absent; verdict-lane owns recovery); A72-body-
via-R74-relaunch + A73-slot-if-filed still owed.
Gaps: R83-body + R34-body + R43-tail-if-challenged +
A72-body + A73-slot + R81/R79/R78/R76-notes-DIRECT-split-
arithmetic + R72..R77-DIRECT-grades + R66/P45/R45/R44/
R42/R41/R40/R39/R38/R36/R35/P45/P43/P41/P40/P39-bodies +
R43-vs-R44-ordering + P43-unknown-NEW-via-P44 + R36/R38/
R40/R41-unknown-NEW + R43-unknown-NEW + A69/P29/P30/
RIDER-SCOUT/XWALL-R28-bodies + R52/R51/R50/R46/R48/P55/
P54/P53/P52/P51/P50/P49/P47/HUFTABLE-bodies + Q20-APPLY/
Q20-bytes + R9-beyond-record + HUFTABLE-proofs + Q19-
apply-body + DEFS-cert-half + G-table/G-solver + P21/P23/
P24/P30/P15/P16/P20-DIRECTs-if-challenged + sealed-vector-
legs + budget-cap + LONG-run + N4-bodies-A71 + #108-
formal-grade-FIRST + #109-any + 81/20-as-current +
publish-YES + R56§/relocation + below-L7460.

READS: 4/4 accounted (R83-3x-ENOENT + R82-DIRECT + R33-
DIRECT + MAILBOX-L4960-5022). Zero base searches. No .c.
No LZMESH/contact. WRITES: this file. No commits.
R87-CLOSED (R82-SOUND-R82-only + R83-UNSAT + R33-
CONVERGENCE-HOLDS + 0-faults + 3-INFO + A72/A73-carry +
#108-PASS-5/5+13/13).
