# AUDIT-R109 — audit-lane (R98-SOUND + R99-SOUND, R98+R99-only-scope; R35-convergence-HOLDS; 0 faults; R34-window-closed-record; #108-PASS-5/5+29/29)

Date: 2026-09-18. Wall: audit lane. Reads (4 items,
read-allow ONLY): REFRESH98-NOTES full DIRECT-HERE
(73 lines: A106-STAGED-UNSAT-1st + P61-CLOSED + XWALL-
R62-INTAKE-CLOSED + #108-verify-thru-R97) + REFRESH99-
NOTES full DIRECT-HERE (150 lines: A106-CLOSED +
A107-CLOSED + XWALL-R63-INTAKE-CLOSED + A108-STAGED-
UNSAT-1st + #108-PASS-5/5+29/29; landed-retry-2-after-
initial-ENOENT-plus-retry-1-ENOENT-storm-timing-no-
fault — full-R98+R99-scope, NOT-R98-only) + VERDICT-
R35 full DIRECT-HERE (326 lines: 11/21-HOLD-0-flips-
~98% + R34-window-CLOSED-BY-SUPERSEDE + R83-FLAG-
satisfied; 326L-EXACT-converges-R85-row) + MAILBOX.md
tail DIRECT-HERE (L4950-4991 #107-tail-items-6-12 +
READS-L4967 + #108-staging-L4969-4983 + R70/R71-rows
+ L5000-5070 R75..R98-rows-first-hand; file ends
L5070; R70..R74-row-bodies-second-hand-via-R98/R99-
row-records + R96..R98-splits-converging per lane-
read-window). FORBID honored: no base search, no main
LZMESH, no evidence, no .c. No commits.

## 1. Soundness verdict

- R98-SOUND-R98-only-scope: A106-STAGED-UNSAT-1st
  (absent-3x-ENOENT-there; storm-timing-no-fault;
  pattern-conformant) + P61-CLOSED-DIRECT (653L-ends-
  L5061-EXACT-converges-R98-row; RESOLVES-R97-P61-
  UNSAT-publish-fourth-unsat ✓; grade-owed-next-
  verdict-never-re-graded-HERE ✓) + XWALL-R62-INTAKE-
  CLOSED (987L-EXACT; intake-verify-ONLY-never-re-
  folded ✓; supersessions timing-ordered-no-fault:
  P54-unsat-2nd-there SUPERSEDED-by-P54-FILED-via-R78
  L5009-5010-postdates-R62-window-ends-L4998 ✓ first-
  hand; R53-R61-unknown-there SUPERSEDED-by-R91/R92/
  R93/R94/R95/R96/R97-FILED ✓ all-first-hand-HERE;
  R52-carries ✓; R62-correct-at-R62) + #108-verify
  (queue-5 + #107-tail + R70-R97-chain-splits — every
  checkable split R75-R97 matches first-hand-HERE
  cell-for-cell; R70-R74 carried-converging) + split
  2+0+1unsat-EXACT ✓.
- R99-SOUND-R99-only-scope: A106-CLOSED (105L; R96-
  SOUND-R96-only + R97-scoped-out-SUPERSEDED-by-R97-
  FILED-L5066-5067-present-first-hand-HERE ✓;
  RESOLVES-R98-A106-UNSAT ✓; record-check-owed-next-
  audit-never-re-open ✓) + A107-CLOSED (156L; R97-
  SOUND-R97-only + R98-scoped-out-SUPERSEDED-by-R98-
  FILED-L5069-5070-present-first-hand-HERE ✓;
  record-check-owed-next-audit ✓) + XWALL-R63-INTAKE-
  CLOSED (235L; P54-FILED-converges-R78-row ✓ + R75-
  NEW-A75/P47/P48/R37-converges-R75-row-L5000-5001-
  first-hand ✓; intake-verify-ONLY ✓) + A108-STAGED-
  UNSAT-1st (absent-3x-ENOENT-HERE; pattern-
  conformant) + split 3+0+1unsat-EXACT ✓ +
  timing-cross-checks (R63-era-marks vs R98-era-ends-
  L5070; R63-correct-at-R63) + never-cites-honored
  (no A108-pre-graded, no gate-flip, no beyond-
  record, no R35-revert/graded, no 81/20-current,
  no R34-body/graded/contents/F ✓).
- R35-convergence-HOLDS: 11/21-HOLD-0-flips-~98%
  carried via R98/R99 legs; R98+R99 add ZERO
  verdict-graded emission legs; no flip, no revert,
  no re-grade. R35-CLOSED-stands (never re-opened).

## 2. Fault list: NONE (0 faults)

F1..Fn: (empty). All closes, splits, supersessions,
and counts verify; lane discipline holds both
rounds.

INFO (verdict-immune, NOT faults):
- I1: R99-row-pending — R99-notes-footer claims
  "MAILBOX R99-row append" but tail ends L5070
  pre-append with R98-row-last; no R99-row landed.
  Writer-in-flight-or-storm-killed-before-append;
  R99-notes-internally-sound. Recovery owned by
  triage-lane (R99-row-append or R100-carry).
  Next owns #108-PASS-5/5+30/30 only after row
  lands; until then count stays 5/5+29/29.
- I2: R99-landed-retry-2 (initial-ENOENT + retry-1-
  ENOENT + retry-2-HIT) — storm-timing-no-fault;
  mirrors R98-A106-absent-pattern one round later.
  Full-scope-audit-delivered; no R98-only-fallback
  needed.
- I3: R34-12th-dual-record-same-era (A107-record-
  12th + R98-gaps-12th) — same-window dual
  recording, sequential-no-fork (11th-R97 →
  12th-A107/R98 → 13th-R99).
- I4: R70..R74-row-bodies-second-hand-HERE (below
  lane-read-window; via R98/R99-row-records +
  converging-splits) — carry-fidelity-only, never
  re-folded; first-hand re-verify rides next audit
  with wider window.
- I5: A107-27/27-there-count window-dependent
  (R97-era-rows-R70-R97 = 28 if R97-row-landed-
  there; 27 if window-ended-pre-R97) — R99-record
  internally-consistent; count-basis recheck rides
  A107-record-check next audit.

## 3. R34-window-closed record

R34 window CLOSED-BY-SUPERSEDE per R35 (adopts R33
directly; R34-body never landed/graded/cited; no
lane solicits R34 body). Carry-chain sequential-
no-fork: R84-gaps-5th → … → R96-gaps-10th →
R97-gaps-11th → A107-record-12th + R98-gaps-12th
(same-era) → R99-gaps-13th (all-first-hand-HERE
except pre-R96 links carried). Carry rides R35;
expect standing carry-14th next, no body ever.
Never cite R34-body/graded/contents/F; cite
R34-UNSAT-carry-via-R35 ONLY. VERDICT-R34-distinct-
from-XWALL-R34-never-conflate.

## 4. #108-queue cross-check: PASS-5/5+29/29

- Queue-5 first-hand-HERE INTACT L4971-4979
  (P35-CLOSED + P36-CLOSED + R33-CLOSED + XWALL-
  R31-STAGED + A72-STAGED-UNSAT; no truncation).
- Staging zone L4969-4983 UNTOUCHED (all appends
  after; append-only HOLDS; file ends L5070).
- #107-zone: items-6-12-L4959-4966 + READS-L4967
  intact first-hand; head-L4923-4958 carried via
  R81-row-record-DIRECT-FULL-read per window;
  intake-verify-ONLY.
- Rows R75..R98 24/24 PRESENT first-hand-HERE,
  splits-intact, matching R98-record (R75-R97)
  and R99-record (R79-R98) cell-for-cell:
  R75-4+0 + R76-3+0+1unsat + R77-5+0 + R78-5+0 +
  R79-3+0+1unsat + R80-2+0+2unsat + R81-2+0+
  1unsat + R82-3+0+1unsat + R83-3+0+1unsat +
  R84-4+0+1unsat + R85-2+0+2unsat + R86-3+0+
  1unsat + R87-2+0+1unsat + R88-2+0+1unsat +
  R89-4+0 + R90-2+0+2unsat + R91-2+0+2unsat +
  R92-4+0+1unsat + R93-3+0 + R94-3+0+2unsat +
  R95-4+0 + R96-2+0+1unsat + R97-3+0+1unsat +
  R98-2+0+1unsat (P61-unsat + A106-unsat
  resolutions converge R97→R98→R99 ✓).
- Rows R70..R74 5/5 second-hand-converging
  (R70/R71-3+0+1unsat + R72-3+1+1unsat + R73-
  2+1+0+1unsat + R74-4+0; via R98/R99-row-
  records + R70/R71-first-hand-head-L4985-4989).
- R98-row-ends-L5067-pre-append-EXACT ✓; R99-
  row-absent (see I1) — count holds 5/5+29/29.
- Grades ride NEXT staging, never retro-fold ✓.

## 5. Grades owed next (NOT faults)

Next-verdict: P61-grade + P60/P59/P58/P57/P56-
grades + R35-record-check + R34-14th-carry-
recheck (expect standing carry, no body).
Next-verdict/audit/probe: R62-grade + R63-grade
+ R61/R60/R59-record-checks + R58/R57/R55/R56/
R54..R47-grades + R46/R45/R44/R43-tails + R52-
body-or-carry.
Next-audit: A108-body-or-2nd-round-carry +
A106/A107-record-checks (incl I5-count-basis) +
A105..A77-record-checks + A72-body-via-relaunch
+ A73-slot-if-filed + R99-row-landing-recheck
(I1) + queue-5/#107-head + R70..R74 first-hand
re-verify (I4) + #108-PASS-5/5+30/30-after-R99-
row.
Carried docket (unchanged): R98..R76-notes-
DIRECT-split-arithmetic + R72-R77-DIRECT-grades
+ R56/R55/R54/R53/P61..P39-bodies + Q20-APPLY/
bytes + R9-beyond-record + HUFTABLE-proofs +
Q19-apply + DEFS-cert-half + G-table/solver +
sealed-vector-legs + budget-cap + LONG-run +
N4-bodies-A71 + #108-formal-grade-FIRST +
#109-any + 81/20-as-current + publish-YES +
R56-section/relocation + below-L7460.

## 6. Scope / never-cites

Scope: audit-grade HERE covers R98-closes +
R99-closes + R35-convergence-carry + R34-
window-closed-record + #108-PASS-5/5+29/29
ONLY. R35 carried (never re-graded). All other
bodies carried via convergence (never direct,
never beyond grade). Never cite: A106/A107/
R62/R63-graded-beyond-record / P61-graded-HERE
/ R99-row-landed / #108-as-refresh / audits-
as-refresh / 81/20-as-current / R34-body /
R34-graded / R34-contents / R34-F /
R35-reverted / gate-flip.

READS: 4/4 hit (R98-73L + R99-150L-retry-2 +
R35-326L + MAILBOX-tail-L4950-4991 + L5000-
5070). 1 write (this file). No LZMESH/contact.
No commits. AUDIT-R109-CLOSED (R98-SOUND +
R99-SOUND + 0-faults + R34-closed-record +
#108-PASS-5/5+29/29).
