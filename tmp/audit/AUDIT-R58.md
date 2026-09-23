# AUDIT-R58 — R53 + A57 + SANITIZER-R4 audit (SOUND; 0 faults, 6 INFO)

Date: 2026-09-17. Wall: audit-lane. Reads (4 items / 5 files):
REFRESH53-NOTES.md + OPEN-FIXES.md (R53 § L446-477 graded)
+ AUDIT-R57.md + SANITIZER-R4.md + MAILBOX.md tail
(#90 L4136-4178 + #91 L4180-4220 + #92 L4221-4265 direct; #89 as context).
FORBID honored: no main LZMESH, no evidence, no .c. No commits.

Verdict: R53 SOUND (2+4+0 exact, open-29 HOLD, A56/P9 DIRECT
faithful, H52/#90/#91/#92 intakes disciplined, staleness marks
correct) + A57 SOUND (R52 + A56 + P9-existence upholds CONFIRMED,
0-faults CONFIRMED, F1..F6 converge modulo) + SANITIZER-R4
SOUND-as-filed lane-grade CLEAN (scope/selftest/fuzz/leaks
coherent, gaps honest, hash-note + 739-delta INFO). 0 faults.
6 INFO (1 directness, 1 staleness, 1 hash-note, 1 fuzz-arithmetic,
1 wording-set, 1 carry-list).

Directness qualifier (R58-F1): R53 + A57 direct IN-WALL HERE
(full tables graded first-hand). R4 graded carry-fidelity +
cross-convergence (enc .c FORBID; counts/pins/tables checked
in-wall, no byte re-measure). R51/R52/A55/A56/P9/H52/#86..#89
direct out-of-wall HERE: folds graded as carry-fidelity +
#90/#91/#92 cross-convergence (every checkable cell converges).
Execution (redrive, cmp, sha, R8 slices, v3-compile, fuzz
re-run) out-of-wall everywhere. Verdict-grade folds ride R31.

## 1. triage-R53 — UPHELD (0 faults)

- Counts EXACT: closed 2 substance (A56 DIRECT + PUBLISH-R9
  DIRECT) + 4 intake (H52 staged + #90 + #91 + #92 folded) +
  0 notes — split 2+4+0, never bare-2/6. REFRESH53 L43 matches
  OPEN-FIXES L476-477 cell-for-cell. Brief "R53: 2+4+0" CONVERGES
  (no R57-F4-style nit this round). Open 29 HOLDS (R52 29 +0+0,
  every fold net-0, zero new rows). P0 1->1 TAIL-SUBSTANTIAL
  regrind-gated bar-UNCHANGED (A56/P9/H52/#90/#91/#92 add no
  decode legs — correct: audit/publish/derivation/intake only)
  + P1 1->1 ZA-415 REV-8 8/8. No fork.
- A56 DIRECT fold FAITHFUL: R51-SOUND + A55-SOUND +
  SPECAMEND-R1-SOUND-as-filed + PUBLISH-R9-SOUND + 0-faults
  CONFIRMED + 5 INFO (F1 directness + F2 staleness-63/18-latest
  + F3 P9-nit-verdict-immune + F4 convergence + F5 carries) +
  R52-beyond-wall + #92-converges. Converges #92-audit-rows
  L4235-4241 every checkable cell. A56-CLOSED framing correct
  (window never re-open). R8-partial NOT-graded-HERE rides
  next-audit — correct scope note. Count net-0. Correct.
- PUBLISH-R9 DIRECT fold FAITHFUL: NO-10/11-zero-flips +
  G8-13/13-full-pinned-strengthened-2nd + B-rows + 14 blockers
  + THREE-narrowed + M38-note + R51-DIRECT-repaired +
  SPECAMEND-v3-carry + A54/R8-second-hand + 5 supersessions +
  R52-absent-note-NOW-STALE. Converges #91-P9-rows L4189-4196
  every checkable cell. PUBLISH-R9-CLOSED framing correct;
  verdict-grade rides R31. Count net-0. Correct.
- H52 FOLDED-intake DISCIPLINED: packet-15 STAGED intake-grade
  (PUBLISH-R9-ROW + R51-ROW + A55-ROW DIRECT-lane +
  #89/#90/#91-INTAKE mailbox-grade + D5-delta ADD-11/SUPERSEDE-4
  + 4 supersessions; merger H38..H52; NO direct claim HERE;
  counters R52-closed-after-merge). Matches H-packet pattern.
  Composition evolved vs H52-owns prediction (A54/R14-FULL/
  SPECAMEND/#80/#82/#85/#88 rows absent; #90/#91 intake added)
  — triage correctly marks H52-owns-PARTIAL + H53-owns-next,
  no fault (see R58-F5). Count net-0. Correct.
- #90/#91/#92 FOLDED-intake DISCIPLINED: #90 R51/A55-rows vs
  baseline/direct MATCH + gate-delta-vs-#89 + G21-63/18 +
  next-12 + R52-carry-SATISFIED (converges #90 text L4136-4178
  incl G21 L4161 + next-12 L4164-4176); #91 R51-restated-net-0
  + P9-rows vs R53-direct MATCH + gate-delta-vs-#90 + G21-64/18
  + next-12 (converges #91 text L4180-4220 incl G21 L4203);
  #92 R52/A56-rows vs R52/R53-direct MATCH + P9-absent-NOW-STALE
  + gate-delta-vs-#91 + R53-owns-item-4 + G21-65/18 + next-12
  (converges #92 text L4221-4265 incl G21 L4248). Sequencing
  no-faults correct (#90/#91 predate R52 filing; #92 postdates
  R52 predates R53 filing). No fork. Correct.
- Posture CORRECT: N5-phrase + POST-GREEN-SPLIT STAND (carry
  chains cite A56/P9/#92 correctly); L0-COMP unchanged +
  r43/e5/h1-NOT-e00 + zero-L0-contact (R37-ERRATUM clean;
  A56/P9/H52/#90/#91/#92 add audit/publish/derivation/intake
  rows only); #53/#58 STANDS (probe list correctly extended;
  credit ONLY M23-T6-7/7); Q11-CONSUME UNCHANGED-NARROWED
  (R51 pinning STANDS; A56-F5 + P9-G8 corroborate hold-while-
  generalizing); rerun closes SOUND (r6/r2 EXTENDED +A56/+P9/
  +H52/+#90/#91/#92; H52 rides merger-NOT-verdict-grants —
  correct; r8 publish-NO with 13/13 UP-pressure lane-side;
  reruns 1/3/4/5/7/9 roll); new-row adjudication sound (grade
  + sheet + staged-packet + convergent-intake all correctly
  never-rows; open +0+0); R52-owns-PARTIAL + H52-owns-PARTIAL
  correctly split (dones DONE, remainder rides NEXT-triage +
  R31); R53-owns-OPEN-NEXT correctly opened (#90/#91/P9 DONE-
  HERE, R52-remainder + R56-F1..F5 + #86/#87-DIRECT-intake
  ride NEXT — partial, established pattern, no fault).
- G21-65/18 ADOPTED correct (latest-declared #92 at R53 wall;
  diffs 65-64=1 / 65-63=2 / 65-62=3 / 65-61=4 all exact;
  value-diff-preferred per A53-F3/A54-F4/A56-F2). STALE marks
  correct: A56-F2-63/18-latest-STALE-HERE, P9-62/18-in-window-
  STALE-HERE, H52-64/18-STALE-HERE, R52-P9-absent-NOW-STALE,
  R52-#90-carry-SATISFIED. All correct-in-wall no-fault.
- R53-"sanitizer-r4? no such filing" (rerun-7) STALE-per-R4-
  filed HERE (R4 read direct this audit; same wall-vs-filing
  timing pattern as P9/R52, no fault). R54 triage marks +
  folds R4. See R58-F6.

## 2. A57 — UPHELD (0 faults CONFIRMED)

- R52 upholds CONFIRMED via cross-convergence: 1+2+2 exact +
  open-29 HOLD + A55-faithful + H51/#89-disciplined + notes
  correct-in-window — converges R53-#92-intake (1+2+2 +
  A55 + H51 + #89 + P9-absent-note + #90-carry + open-29 +
  P0/P1 + G21-62/18 + H52-owns-next — MATCH). A57 grade STANDS.
- A56 upholds CONFIRMED: R51 + A55 + SPECAMEND-R1 +
  PUBLISH-R9 upholds + 0-faults + F1..F5 — converges R53-A56-
  direct every checkable cell. A57 grade STANDS.
- P9-existence timing-race CONFIRMED: R53's P9-DIRECT fold +
  R52-P9-absent-NOW-STALE mark converge A57 §3 exactly. A57
  prediction "P9-intake fold rides R53" CONVERGES SUPERSET
  (R53 delivered DIRECT FIRST, stronger than intake). No fault.
- F1..F6 converge modulo: F1 directness (same discipline, one
  wall-step deeper — see R58-F1); F2 staleness (65/18-latest;
  diffs exact); F3 P9-sequencing (R53 carries the NOW-STALE
  mark; triage-side mark DONE-HERE); F4 brief-nit (R52-filed
  1+2+2 governs; R53 brief converges, no new nit); F5(a)
  #86/#87-DIRECT-intake CONVERGES MODULO (R53 carries to NEXT-
  triage per R53-owns-OPEN-NEXT — partial, established pattern,
  no fault); F5(b) H50-wording nit NOT repeated at R53 (no
  H50-REMAINS restatement; one-line trim still owed next
  triage touch — carried); F6 carry-list complete (nothing
  dropped vs R53 § + #92; R4 now files into the sanitizer leg).

## 3. SANITIZER-R4 — SOUND-as-filed (CLEAN lane-grade; 0 faults)

- Scope COHERENT: lane-enc pack9-state, 7413 lines / 262577 B —
  size/lines MATCH R14-FULL freeze (#89 L4090: 262577B/7413L).
  Hash DIFFERS: R4 sha1 29b69ff9... vs R14-FULL/brief 0a4122e0
  — R4 records mismatch as-is + cmp copy IDENTICAL (r4work vs
  lane). Honest disclosure, no fault; CLEAN pins to 29b69ff9
  bytes-as-read, reconciliation owed (see R58-F3). Pack9 scope
  (u33-SHAPE-E5 + u35-SHAPE-H1 arms, solver, emission seam)
  converges GAPLOG-pack9/R14-FULL basis. Wall discipline clean
  (sibling-only reads; Q15 vectors via in-wall reconstructions
  only; gapf1 NOT re-read; lane untouched; r4work scratch).
- Build DONE: ASan+UBSan + plain twins all 5 runners link 0;
  enc 0 warnings both trees; battery_r4.c 2 pre-existing
  throwaway-only warnings (matches FLUSH4 — coherent).
- Selftest DONE: battery_asan exit 0 ALL-OK 14/14 (converges
  R14 battery-cited FLUSH4) + solver/u33dbg probe-match
  (pack1 ndif=0 / u4 ndif=18 EXACT; e1=70 e2=396 / lenB=lenC=8
  / keep=1) + 6/6 carryover IDENT (d06/f1-f4/h6 sizes exact) +
  0 sanitizer hits. Coherent.
- Emission-fuzz DONE: 4 legs x 400000 = 1,600,000 iters
  (~800K emission + ~800K solver), 391,043 acc / 408,345
  refused / 271,593 raw / 118,711 comp / 81,263 solver-ok,
  anom=0, 0 sanitizer hits, API gates pass, wall ~6.4 min
  within 8-min budget. Leg table internally consistent;
  acc-vs-raw+comp delta 739 (391043 vs 390304) unexplained —
  INFO accounting note owed, verdict-immune (see R58-F4).
- Leaks DONE: R3 method (`leaks --atExit`, LSan-absent carried);
  library zero-alloc by grep (0 malloc/calloc/realloc/free);
  11 paths ALL zero-leaks exit 0 (incl fuzz_plain 20K clean
  re-run after stale-twin rebuild — correctly disclosed).
- F1-note DISCIPLINED: finding set EMPTY, mapping vacuous
  (same as R1/R2/R3), F1 lazy-const NO-NEW-EVIDENCE, nothing
  filed anywhere. Correct.
- Verdict CLEAN (lane-enc pack9-state) SOUND-as-filed:
  lane-grade first sanitizer round on pack9 NEW code, zero
  ASan/UBSan signal anywhere, gaps honestly disclosed
  (goldens NOT re-run substituted; L5/L9 + generalization NOT
  fuzzed; time-bounded; scratch-pointer paths NOT exercised;
  LSan unavailable; hash mismatch recorded). Never verdict-
  grade HERE; verdict-grade rides R31. Triage fold rides R54.

## 4. findings — 0 faults, 6 INFO + carry-overs

- R58-F1 INFO (directness, no fault): see header qualifier.
  R53 + A57 graded direct first-hand; R4 graded carry-fidelity
  + cross-convergence (every checkable count/pin converges;
  no byte re-measure). Execution + v3-compile out-of-wall
  everywhere; R31 owns verdict-grade.
- R58-F2 INFO (staleness chain, no fault): G21 value-diff
  (A53-F3/A54-F4/R55-F2/A56-F2 convention): R53 adopts 65/18
  latest-declared (#92); A56-63/18 + #91-64/18 + P9/R52/#89-
  62/18 + R51/R55-61/18 all correctly marked stale-HERE with
  exact diffs (1/2/3/4). R53-P9-absent NOW-STALE DONE-HERE.
  R53-R4-absent STALE-per-R4-filed HERE (§1). R54-absent STALE
  (standing). Never cite 64/18-or-earlier as current.
  Verdict-immune.
- R58-F3 INFO (R4 hash-note, no fault): R4 bytes-as-read sha1
  29b69ff9... vs R14-FULL/brief 0a4122e0 (size/lines match,
  hash differs; r4work cmp-clean vs lane). Possible lane-move
  between R14 freeze and R4 wall-read, or distinct hash basis —
  lane/parent reconciles. CLEAN applies to 29b69ff9 bytes;
  verdict-grade use must pin sha explicitly (R31). One-line
  reconciliation owed next sanitizer touch. Verdict-immune.
- R58-F4 INFO (R4 fuzz arithmetic, no fault): acc 391,043 vs
  raw+comp 390,304 (delta 739, ~0.2%; per-leg deltas 194/189/
  194/162 — systematic, likely API-gate/unclassified accepts).
  Fuzz conclusion unaffected (0 anom, 0 sanitizer hits either
  way). One-line accounting note owed next sanitizer touch.
  Verdict-immune.
- R58-F5 INFO (R53 wording set, no fault): (a) R53-owns line
  says "PUBLISH-R9-intake DONE-HERE" while R53 actually folded
  P9 DIRECT FIRST (R52-owns line states it correctly) —
  understatement, filing exact, one-line correction owed next
  triage touch; (b) H52 composition evolved vs H52-owns
  prediction (P9/R51/A55 + #89/#90/#91 vs predicted A54/R14-
  FULL/SPECAMEND/#80/#82/#85/#88/#89) — correctly marked
  PARTIAL + H53-owns-next, no fault; (c) #86/#87 DIRECT-intake
  carried to NEXT-triage (R53-owns-OPEN-NEXT) though #92-item-4
  listed R53 as owner — partial-satisfaction, established
  pattern, no fault; (d) A57-F5(b) H50-wording trim still owed
  (not repeated, not yet trimmed). All verdict-immune.
- R58-F6 carry-overs (no lane action HERE): TAIL-REGRIND /
  R8-GREEN TOP sole-P0 (R8 6/11 #87-stated via #88..#92/R52/P9
  — NOT graded HERE, rides next-audit; bar unchanged: FULL
  59752 DEC=0 + ENC==16794 + COMP==45.2% EXACT + RAW-89 + N4 +
  N5 + N8/F2 + fresh unit + twobuild; ANY ENC/COMP delta =
  contamination); R31 (P0-close + Q11-GRADE incl R14-FULL-grade
  + SPECAMEND-compile-note + P9-grade + A56/A57-grade + R4-
  sanitizer-grade + R8-grade + Q15 + Q14 + R7-DIRECT + 77-pin +
  F3/F4 + R1/R2/R3/PINSET-DIRECT + INFO-2 + R39-F5 + R42..R53/
  A48..A57 folds + PUBLISH-R5/R6/R7/R8/R9 + F2-verify +
  R50-F3/F4 + R51-F2/F4/F5 + R52-F1..F8 + R53-F1..F4 + R54-F1..F5
  + R55-F1..F5 + R56-F1..F5 + R57-F1..F6 + R58-F1..F6
  disposition + IOS-R4-grade + re-derive); R54 TRIAGE (R53-
  remainder + #86/#87-DIRECT-intake + R4-DIRECT-fold + R9-nit-
  check + R57-F1..F6 disposition per R53-owns-OPEN-NEXT);
  Q11-CONSUME narrowed (pinned e5/h1 CLOSED; owed: u34-
  generalization pack9-gaps-1-4 + H3 + 43B-source + u18-skew +
  BODY-erratum + L106-fix + per-vector-C + nSym + overflow +
  ib1 + U3/PAD1 + g6 + table-cost + estimator + remainder);
  SPECAMEND v3-compile parent-side (Slip-1 L329 + Slip-2
  L327/L328; L330/L331/L332 UNCHANGED; S3.13 re-confirm;
  decoder/testlane + non-u33/u35-arm audits; v2 FROZEN);
  Q15-ROUND probe half AFTER-GREEN-preferred; NEXT-AUDIT FRESH
  (A48..A57 CLOSED-window; OWNS R45..R53/R31/R44 + Q15-grade +
  pack7/pack8 + IOS-R4 + PUBLISH-R7/R8/R9 + ENC + R3 + R4 +
  DUT + R14-PLAN/FLOOR/FULL + SPECAMEND + estimator + H44..H52
  + #67..#92 + A47..A57 + R8-partial + R8-grade-check-if-filed);
  H53 packet (R52-row + A56-row + R31-if-filed + R8-row-when-
  GREEN + A54-row-remainder + #80/#82/#85/#88/#90/#91/#92-
  intake; merger H38..H52); A47/H44/H46/A50/A51/A54-DIRECT +
  #73/#75..#83 intake + F3/F6-split + g4/g5-fix + F5-confirm +
  R51-F4/F5 + R53-F3 + L106-fix + u34-bar (R54 owns);
  publish-NO (P0 + emission-partial-13/13-lane-CLOSED-verdict-
  absent + H2/H3; B1+B5 gate); P9-gaps one-line sequencing
  correction owed next publish touch (R56-F3, carried #92-12);
  R4 hash reconciliation + 739-delta accounting owed next
  sanitizer touch; M38-commit parent-owed; G21 STALER-65/18
  mailbox / -18 verdict-count (R30 owns); u32-fire-ENC gap
  carries; u18-cap-caveat pin-batch (CLI-path absolute; rig
  exempt-or-re-cap; distinct from u18-skew p33..56); CAVEAT-A/B
  carried; cleanup HELD 0-freed.
- Scope note (no grade): R8 6/11 partial (#87-stated via
  #88..#92/R52/P9-carry) — no R8 read in-wall HERE, no grade,
  no fault inferred. Next-audit owns R8-partial check. R54-
  triage + R31 own next.

## Grade

R53 SOUND (2+4+0 exact, open-29 HOLD, folds faithful, intakes
disciplined, staleness marks correct) + A57 SOUND (R52 + A56 +
P9-existence upholds CONFIRMED, 0-faults CONFIRMED, F1..F6
converge modulo) + SANITIZER-R4 SOUND-as-filed (CLEAN lane-enc
pack9-state first round; scope/selftest/fuzz/leaks coherent;
gaps honest). 0 faults. R58-F1..F6 INFO as above.
R53-R4-absent-STALE + G21-65/18-latest noted. R54-triage + R31
own next.
