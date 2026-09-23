# AUDIT-R138 — R117/R116 closes + R37 convergence + R34-window + #108-queue

Date: 2026-09-18. Lane: audit. Reads (read-allow ONLY): REFRESH117-NOTES
(59L, LANDED retry-1 after initial ENOENT — NO R116-only fallback needed) +
REFRESH116-NOTES full (205L) + VERDICT-R37 full (~413L) + MAILBOX tail
(#107 zone + #108 staging + R70..R117 rows; first-hand R88-R117 rows,
R70-R87 via R88-row first-hand record, queue-5 + #107-tail first-hand via
R88 L5039-5040, zone-start second-hand per lane-window). FORBID honored:
no base search, no main LZMESH, no evidence, no .c. No commits.

## 1. Soundness verdicts — ALL SOUND, 0 faults

- R117-CLOSES SOUND: P69-CLOSED-DIRECT (1650L, verdict L442-444 in-wall:
  NO; NO-11/21-zero-flips-vs-P68; XWALL-R66-1505L-fold; R112/R113-intake
  ends-L5115; G21-80/20; mid-§§ carried-via-structure owed-if-challenged
  — proper close-grade discipline) + XWALL-R83-INTAKE-CLOSED (134L
  DIRECT-FULL) + A135-STAGED-UNSAT-1st-round (absent-3x, storm-timing,
  pattern-conformant; A136/P70 never pre-staged per R89). Split
  2+0+1unsat EXACT. Verify complete R70-R116 (47 rows: R80/R81/R115/R116
  first-hand + rest second-hand-converging, splits zero-mismatch).
  File-ends-L5124 + R117-at-L5126-5127 (blank L5125) EXACT-first-hand.
- R116-CLOSES SOUND: A133-CLOSED (220L: R113-SOUND + R114-scoped-out-
  SUPERSEDED-by-R114-FILED + R114-notes-RECORD-SOUND + R35-HOLDS +
  R34-25th + 0-faults-6-INFO + 44/44; RESOLVES-R115-A133-UNSAT) +
  A134-CLOSED (121L retry-1: R114-SOUND + R115-SOUND + R35-HOLDS +
  R34-26th + 44/44 + 0-faults-6-INFO; 24/24 splits rechecked) +
  P68-CLOSED-DIRECT (~1360L: NO-11/21-vs-P66 + R65-fold + R111-intake +
  staged/#107-carried + P66-ADOPTED + G21-80/20) + XWALL-R82-INTAKE-
  CLOSED (1198L). Split 4+0 EXACT. #108-PASS-5/5+46/46 arithmetic EXACT
  (22 second-hand R70-R91 + 24 first-hand R92-R115 = 46 = 115-70+1;
  +2-vs-44/44 via R114+R115-NEW). Mailbox R116 row (L5123-5124)
  mirrors notes every cell.
- R37 SOUND + CONVERGENT (11/21 HOLD, 0 G-flips, DEF-2-FLIPPED, ~98%):
  basis R36 adopted whole, never re-graded. Flip bar spec-quoted
  in-wall (S5.6 L589-604 + R-058 L1087); bar-check (i)-(iv) each tied
  to DIRECT legs. Q23-Q27 chain graded DIRECT; internal arithmetic
  reconciles (pooled 1948 = 8+26+681+750+483; listed 1724 =
  8+30+689+524+473; row-(b) 17/18; Q27 630 fresh EXCEEDS 500-gate 26%).
  Blocker-3 edges each CLOSED-or-SCOPED (tension-in-band,
  (10,k)-UNTESTED-fail-closed, 6+/8-rate, (9,k)-pooled, tok-RAW,
  guard-supersede, cal-caveat). DEF-2 explicitly NOT a G-gate (11/21
  UNCHANGED). R113-row intake converges mailbox L5114-5115 cell-for-
  cell (A129-277L + A130-197L + P66-1837L + R79-545L, split 4+0).
  R112-unsats CONFIRMED-resolved (R36 storm-call VINDICATED).
  R34-carry + #107-carry + #108-PASS-42/42 (R70..R111 per closer-
  excluded convention; R112/R113 closers folded separately) + G21-
  80/20-ACTUAL all converge A129/A130/R113 records, no fork.
  Never-cites honored (incl R37-ERRATUM direction, no 12/21, no
  DEFS-cert-closed). U34 logs + spec body beyond quotes carried via
  R37-grade (out-of-wall, never beyond grade).

## 2. Fault list — NONE (0 faults)

No F-items. R116/R117/R37 converge every checkable cell; counts exact;
splits intact; append-only holds; staging untouched; zero emission legs.

## 3. INFO (verdict-immune, no action owed beyond carries)

- I1: R34 count HELD 15th across R101-row + R102-row (both gaps first-
  hand "R34-15th-round-via-R35"; resumed 16th at R103). Monotonic hold,
  no skip/reversal/fork; matches standing carry pattern (R88-R91 held
  5th via-R84). Pre-window; R37 range + R116 chain claims unaffected.
- I2: R37 §4 parenthetical "R70-R113 rows all present" beside PASS-42/42
  is presence-true; count follows closer-excluded convention (42 queued
  R70..R111 + R112/R113 closers folded separately); converges A129/A130
  42/42-there. Clarity note only.
- I3: P69 mid-§§ L530-1199 + L1350-1555 carried-via-structure at R117
  (verdict + READS-3/3 DIRECT in-wall); DIRECT-if-challenged owed next.
  Proper triage-record discipline; carried as gap, never a fault.
- I4: A135-unsat 1st round (storm-timing); recovery owned by audit-lane
  relaunch; A136/P70 never pre-staged per R89. Pattern-conformant.
- I5: Queue-5 + #107-tail + R70-R87 splits UPGRADED to first-hand-HERE
  via R88 row body (L5039-5040); zone-start L4923-4958 remains
  second-hand per lane-window (established pattern).

## 4. R34-window-CLOSED record (29th-HERE)

- R34 body NEVER landed, NEVER graded, NEVER cited beyond unsat-record
  — honored every leg (R116 §3 + R117 gaps + R37 §7 + all rows).
  CLOSED-BY-SUPERSEDE (R35 adopts R33 directly; no lane solicits body).
- Count chain verified: 5th held R88-R91 (via-R84, first-hand) →
  advancing per-row R92+ (monotonic, one hold at 15th R101/R102 per I1)
  → 25th R113 → 26th R114 → 27th R115 → 28th R116 → 29th R117
  (R117-gaps "R34-29th-round-via-R35", first-hand mailbox L5127).
  In-window links sequential, no skip, no fork (R116 25th→26th→27th;
  R117 28th→29th).
- Next: 30th-round-carry via R117-row-gaps/R118 (owed, never pre-staged).
  Expect standing carry, no body.

## 5. #108-queue cross-check — PASS-5/5+48/48-HERE

- Queue-5 INTACT first-hand (P35-CLOSED + P36-CLOSED + R33-CLOSED +
  XWALL-R31-STAGED + A72-STAGED-UNSAT; L4971-4979, no truncation).
  Staging untouched (closes ride NEXT staging, never retro-folded).
- #107-zone PRESENT L4923-4967 (tail + READS-L4967 first-hand);
  REMAINS latest refresh. Intake-verify-ONLY, never re-folded.
- Rows R70-R117 = 48/48 splits-intact (48 = 117-70+1 EXACT): R70-R87
  first-hand via R88 record; R88-R91 own rows; R92-R115 own rows
  (converge R116 24/24); R116 L5123-5124 split-4+0; R117 L5126-5127
  split-2+0+1unsat. Zero mismatches vs R116/R117 close records.
- Append-only HOLDS (ends L5127 = R117 body, EOF-confirmed).

## 6. Grades owed / gaps (NOT faults)

A129/A130-record-checks + P66-grade + R79-grade + A131/A132-record-checks
+ P68-grade + R82-grade + R81-grade + P67-grade + R80-grade + P69-grade +
R83-grade + A133/A134-record-checks + A135-body-or-2nd-round-carry +
A136/P70-body-or-1st-round-carry-next + R34-30th + full R116/R117 gap
chains (R35-record-check + A72-body-via-relaunch + A73-slot + R52-carry +
R116..R76-notes-DIRECT + R72-R77-DIRECT-grades + bodies + Q20/R9/HUFTABLE/
Q19-apply/DEFS-cert/G-table + sealed-vector-legs + budget-cap + LONG-run
+ N4-bodies-A71 + R56-section/relocation + below-L7460). Next-verdict owns
full docket; next-audit owns record-checks + A135-body.

READS: 4/4 hit (R117-59L-retry-1 + R116-205L + R37-~413L + MAILBOX tail
#107/R70-R117). 1 write (this file). No LZMESH/contact. No commits.
AUDIT-R138-CLOSED (R117-SOUND + R116-SOUND + R37-CONVERGENT + R34-29th +
#108-PASS-5/5+48/48; 0 faults, 5 INFO).
