# AUDIT-R97 — audit-lane (R89-SOUND + R90-SOUND + R35-CONVERGENCE-HOLDS; 0 faults; R34-window-closed-record; #108-PASS-5/5+20/20)

Date: 2026-09-17. Wall: audit lane. Reads (4 items, read-allow ONLY):
REFRESH89-NOTES.md full DIRECT-HERE (140 lines: A92-CLOSED + A93-CLOSED +
A94-CLOSED + XWALL-R51-STAGED; 4+0 zero-unsat; #108-PASS-5/5+19/19) +
REFRESH90-NOTES.md full DIRECT-HERE (136 lines: A95-CLOSED + XWALL-R52-
STAGED + A96-UNSAT + P59-UNSAT; 2+0+2unsat; #108-PASS-5/5+20/20) +
VERDICT-R35.md full DIRECT-HERE (326 lines: R33-basis + P56-fold + A86-
fold + R81/R82/R83-row-intake; 11/21 HOLD 0-flips ~98%; R34-UNSAT-carry-
x4; R34-window-CLOSED-BY-SUPERSEDE; R83-FLAG-SATISFIED; #108-PASS-5/5+
14/14; G21-80/20) + MAILBOX.md tail L4980-5046 DIRECT-HERE (R69-tail-
L4980-4983 thru R90-row-L5045-5046-NEW; file ends L5046; queue-L4971-
4979 + #107-zone-L4923-4967 outside lane-window — second-hand-via-
records, see §4). FORBID honored: no base search, no main LZMESH, no
evidence, no .c. 1 write (this file). No commits.

## 1. Soundness verdicts

- R89-SOUND (A92-CLOSED + A93-CLOSED + A94-CLOSED + XWALL-R51-STAGED;
  4+0 EXACT, zero unsat): A92-record (AUDIT-R92 164L: R86-SOUND + R87-
  SOUND + R35-HOLDS + 0-faults-7-INFO + #108-18/18; RESOLVES-R88-A92-
  UNSAT) converges R88-row-record first-hand-there ✓; A93-record
  (AUDIT-R93 137L: R87-SOUND-R87-only + R88-absent-3x-there-scoped-out
  + R35-HOLDS + 0-faults-5-INFO + #108-18/18) SUPERSEDED-by-R88-FILED
  timing-no-fault ✓; A94-record (AUDIT-R94 109L: R88-SOUND-R88-only +
  A92-absent-there + R35-HOLDS + 0-faults-5-INFO + #108-18/18;
  LANDED-retry-1-HERE) converges, A92-there-unsat RESOLVED-by-A92-
  landing-HERE ✓; triple-audit same-substance every checkable cell
  (R87-SOUND + R35-HOLDS + 0-faults + R34-CLOSED + #108-18/18 + G21-
  80/20-ACTUAL all three) ✓; R51-intake (1859L: R46-adopt-whole +
  P50-fold-NEW + #107-fold-NEW-ends-L4967-#108-ABSENT + carries + R46-
  record-check + H64-owns-next + 55-grades-plus-twin-pack + C1-C13 +
  G21-80/20-CURRENT) sibling-converges vs R50/R49/R48-#107-folds, era-
  disjunct-then-join, zero substance pre-graded ✓; split 4+0 EXACT
  (A95 correctly NOT in window, grade-owed-next, never pre-staged) ✓;
  #108-PASS-5/5+19/19 (R75..R88 14/14 first-hand-there + R70..R74 5/5
  second-hand-converging + R88-row-NEW folded) ✓. R89-SOUND.
- R90-SOUND (A95-CLOSED + XWALL-R52-STAGED + A96-UNSAT + P59-UNSAT;
  2+0+2unsat EXACT): A95-record (AUDIT-R95 132L: R88-SOUND-R88-only +
  R89-absent-3x-scoped-out + R35-HOLDS-11/21-0-flips-~98% + 0-faults-
  6-INFO + R34-CLOSED + #108-19/19 + G21-80/20-ACTUAL; RESOLVES-R87-
  A91-UNSAT) converges every checkable cell append-only; R89-scoped-
  out SUPERSEDED-by-R89-FILED (R89-row L5042-5043 first-hand-HERE)
  timing-no-fault ✓; R52-intake (657L: R47-adopt-whole + P50-fold-NEW
  + #107-fold-NEW-ends-L4967-#108-ABSENT + P47/P49/Q20/P39/P40/P41/
  P42/P43-reconverge + Q19-apply/DEFS-reconverge + HUFTABLE/N4/TWIN/
  R9-carries + EXTENDED-R1-upgrade + R47-record-check + H65-owns-next
  + 58-grades-plus-twin-pack + C1-C13 + G21-80/20-CURRENT) converges:
  P50-fold sibling-converges R51-P50-fold (R46-fold-record vs R47-
  R46-adopt-record, no fork) ✓; #107-fold same-substance vs #107-
  zone-record + R51-#107-fold, no fork ✓; R47/P50-79/20 stale-by-one
  timing-no-fault correctly labeled ✓; unknowns disciplined (R48/R49/
  R50/R51 + R44/R45 + R36/R38/R40 + P46/P48; zero contents cited) ✓;
  A96-unsat 1st-round (absent-3x-ENOENT initial+retry-x2 per brief;
  audit-lane in-flight-or-storm-killed, no fault) CONVERGES prior-
  unsat-pattern ✓; P59-unsat 1st-round (absent-3x-ENOENT initial+
  retry-x2; publish-lane in-flight-or-storm-killed, no fault; second-
  unsat-after-R85-P57-RESOLVED-by-landing) CONVERGES ✓; split
  2+0+2unsat EXACT ✓; #108-PASS-5/5+20/20 (R75..R89 15/15 first-hand-
  there + R70..R74 5/5 second-hand-converging + R89-row-NEW folded;
  R90-row stages NEXT) ✓. R90-SOUND.
- R35-CONVERGENCE-HOLDS (11/21-0-flips-~98% + P56-RECORDED + A86-
  SOUND + R81/R82/R83-row-intake + R34-carry-x4 + FLAG-SATISFIED +
  CLOSED-BY-SUPERSEDE + #108-5/5+14/14 + G21-80/20): R35-basis
  (R33-11/21-0-flips ADOPTED-whole + P56-NO-11/21-zero-flips-vs-P55
  + A86-R82-SOUND-R82-only + R81-2+0+1unsat + R82-3+0+1unsat + R83-
  3+0+1unsat first-hand-there) converges every R89/R90 restatement
  (R89: A92/A93/A94 all R35-HOLDS; R90: A95 R35-HOLDS-11/21-0-flips-
  ~98%) ✓; zero flips across R89/R90 windows (no gate-flip, no
  P50-YES, no 81/20-as-current, no R35-revert cited anywhere) ✓;
  G21-80/20-ACTUAL in R89 + R90 + R90-row-record HERE (never 79-as-
  current, never 81-as-current) ✓. R35-CONVERGENCE-HOLDS.

## 2. Fault list: NONE (0 faults)

F1..Fn: none. Timing items correctly disposed (not faults): A93-R88-
absent-there SUPERSEDED-by-R88-FILED ✓; A94-A92-absent-there
RESOLVED-by-A92-landing-HERE ✓; A94-LANDED-retry-1-HERE ✓; A95-R89-
absent-there SUPERSEDED-by-R89-FILED (R89-row L5042-5043 first-hand-
HERE) ✓; A96/P59-absent-3x-1st-round-HERE (retry-x2 per brief, storm-
or-flight, no fault) ✓; R52-R47/P50-79/20-stale-by-one ✓.

INFO (6, carry, not faults):
- I1: A96-body-or-2nd-round-carry owed next-audit (recovery-owned-by-
  audit-lane-relaunch-if-absent-next).
- I2: P59-body-or-2nd-round-carry owed next-verdict (recovery-owned-
  by-publish-lane-relaunch-if-absent-next).
- I3: R89-grade-owed-there rides next-audit (A95-I1 carried via R90).
- I4: R51/R52-grades (P50-folds + #107-folds + R46/R47-record-checks)
  owed next-verdict/audit/probe.
- I5: R35-record-check still owed next-verdict (R85-row onward).
- I6: R90-row-NEW (L5045-5046, split-2+0+2unsat) stages A96/P59-unsat;
  R91 owns A96/P59-recheck.

## 3. R34-window-closed record (re-upheld)

R34 window CLOSED-BY-SUPERSEDE per R35 (R80-1st/R81-2nd/R82-3rd/
R83-4th absent-3x-ENOENT each; R84-5th-round via R84-row; R35 adopts
R33 directly; no lane solicits R34 body; carry rides R35). R89
(A92/A93/A94 all R34-window-CLOSED-record) + R90 (A95 R34-CLOSED-
record-upheld) + R89-row/R90-row records HERE (no R34 solicitation,
no R34 body, no R34 grade) converge ✓. VERDICT-R34-distinct-from-
XWALL-R34 held (no conflation anywhere) ✓. R34-carry-recheck rides
R35-record-check next-verdict (expect standing carry, no body).

## 4. #108-queue cross-check: PASS (5/5 + 20/20)

- Queue-5 second-hand-via-converging-records (lane window HERE L4980+
  ; queue L4971-4979 above window): P35-CLOSED + P36-CLOSED + R33-
  CLOSED + XWALL-R31-STAGED + A72-STAGED-UNSAT, no truncation,
  staging untouched — R89-row-record first-hand-HERE + R90-row-
  record first-hand-HERE + A95-DIRECT-record-via-R90 converge ✓.
- #107-zone second-hand-via-converging-records (zone L4923-4967
  above window): PRESENT-ends-L4967-#108-ABSENT — R89-row-record +
  R90-row-record + A95-record + R52-#107-fold-DIRECT-record-via-R90
  converge same-substance, no fork ✓.
- Rows R70..R74 5/5 second-hand-via-converging-records (L4985-4998
  partially above window): R70-3+0+1unsat + R71-3+0+1unsat + R72-
  3+1+1unsat + R73-2+1+0+1unsat + R74-4+0 — R89-row-record + R90-row-
  record + A95-record converge ✓.
- Rows R75..R90 16/16 PRESENT first-hand-HERE (L5000-5046): R75-4+0
  + R76-3+0+1unsat + R77-5+0 + R78-5+0 + R79-3+0+1unsat + R80-2+0+
  2unsat + R81-2+0+1unsat + R82-3+0+1unsat + R83-3+0+1unsat + R84-4+0+
  1unsat + R85-2+0+2unsat + R86-3+0+1unsat + R87-2+0+1unsat + R88-2+0+
  1unsat + R89-4+0 + R90-2+0+2unsat-NEW (L5045-5046; A95-CLOSED +
  R52-STAGED + A96/P59-unsat; SUPERSEDES-A95-R89-scoped-out). Splits
  match closes exactly ✓.
- Append-ONLY, never-retro-fold ✓. R89's 19/19 UPHELD for its
  window; 20/20 HERE (R89-row folded; R90-row-NEW stages NEXT, never
  self-counted). #107-zone tail READS-line intact per R89/R90-row +
  A95/R52 records. Zero emission legs. #108-PASS.

## 5. Grades owed + gaps + next owns (NOT faults)

Owed next: A96-body-or-2nd-round-carry + P59-body-or-2nd-round-carry
+ A95/A94/A93/A92-record-checks (audit) + R52/R51-grades (P50-folds
+ #107-folds + R47/R46-record-checks) + R50/R49/R48/R47-grades +
R46/R45/R44/R43-tails + R35-record-check (verdict) + R34-carry-
recheck (expect standing carry, no body) + P57/P56-grades (verdict)
+ A91..A77-record/body-checks + A72-body-via-relaunch + A73-slot-if-
filed + R89..R76-notes-DIRECT-split-arithmetic + R72-R77-DIRECT-
grades + R54..R35/P56..P39-bodies + Q20-APPLY/bytes + R9-beyond-
record + HUFTABLE-proofs + Q19-apply + DEFS-cert-half + G-table/
solver + sealed-vector-legs + budget-cap + LONG-run + N4-bodies-A71
+ #108-formal-grade-FIRST + #109-any + 81/20-as-current + publish-
YES + R56§/relocation + below-L7460.
NEXT owns: A96-recheck + P59-recheck + R52-grade + R51-grade + R35-
record-check + #108-PASS-5/5+21/21 + queue-5/#107-zone/R70..R74
first-hand re-verify (this round's second-hand legs §4).

Never-cites honored: no P50-YES, no gate-flip, no R51/R52-graded-
HERE, no A92/A93/A94/A95-graded-beyond-record, no #108-graded-HERE,
no bodies-beyond-wall, no R35-revert, no A96/P59-pre-graded, no
81/20-as-current.

READS: 4/4 hit (R89-140L + R90-136L + R35-326L + MAILBOX-L4980-5046-
first-hand). Zero base searches. No .c. No LZMESH/contact. WRITES:
this file. No commits. AUDIT-R97-CLOSED (R89-SOUND + R90-SOUND +
R35-CONVERGENCE-HOLDS; 0 faults; #108-PASS-5/5+20/20).
