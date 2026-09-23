# VERDICT-R31 — intake-grade (R53/A57/A58/R4/#92; #93 absent; R8-tail + P0 + u34 + enc-merge + v3 dispositions)

Date: 2026-09-17. Wall: verdict-lane. Reads (6 items): MAILBOX.md tail
(#91 L4180-4220 + #92 L4221-4265 direct; file ends L4265) +
tmp/triage/REFRESH53-NOTES.md + tmp/triage/OPEN-FIXES.md tail (R52/R53/R54
§§) + tmp/audit/AUDIT-R57.md + tmp/audit/AUDIT-R58.md +
tmp/sanitizer/SANITIZER-R4.md. FORBID honored: no main LZMESH, no evidence,
no .c (R4 sibling-reads are its own record, carried not re-read). No commits.

Basis: R30 10/21 HOLD ~98% (dec98/enc94/ver99/pub55) CARRIED via #92
mailbox-grade (R30 text out-of-wall; grade through R31 HERE, never beyond).
R31 files PRE-GREEN as INTAKE-GRADE on the allowed set. POST-GREEN-SPLIT
substance HOLDS: P0-close + G6/G5/dec98->99 close-grade gated on
TAIL-REGRIND GREEN, rides post-GREEN supplement/next-verdict (number follows
coordinator; gate follows GREEN, never the filing). Full R31-OWNS docket
(Q11-GRADE DIRECT, R7-DIRECT+77-pin, F3/F4, R1/R2/R3/PINSET-DIRECT, INFO-2,
R39-F5, R42..R54/A48..A58 folds, PUBLISH-R5..R9, F2-verify, F-dispositions,
re-derive) rides grants + GREEN — NOT graded here beyond the allowed set.

## 1. Intake graded HERE

- R53 (triage refresh53): 2 substance (A56 DIRECT FIRST + PUBLISH-R9 DIRECT
  FIRST) + 4 intake (H52 staged + #90 + #91 + #92 folded) + 0 notes — split
  2+4+0 EXACT (REFRESH53 L43 = OPEN-FIXES L476-477 cell-for-cell, converges
  A58 §1). Open 29 HOLDS (+0+0, every fold net-0, zero new rows). P0 1->1
  TAIL-SUBSTANTIAL regrind-gated bar-UNCHANGED + P1 1->1. A56/P9 DIRECT folds
  faithful (A58-CONFIRMED); H52/#90/#91/#92 intakes disciplined; staleness
  marks correct (P9-absent NOW-STALE, #90-carry SATISFIED, H52-A56/R52-absent
  STALE-HERE, G21-65/18 ADOPTED latest-declared #92). Gaps carried honest
  (R8-6/11-partial via-#87-stated-carried, NOT re-verified; R53-"sanitizer-r4?
  no such filing" STALE-per-R4-filed per A58 §1, wall-vs-filing timing,
  no fault). Grade: R53 SOUND, verdict-folded HERE.
- A57 (AUDIT-R57): R52 SOUND (1+2+2 exact, open-29 HOLD, A55-faithful,
  H51/#89-disciplined, R8-substitution sound, notes correct-in-window) +
  A56 SOUND (R51 + A55 + SPECAMEND-R1 + PUBLISH-R9 upholds, 0-faults, F1..F5
  converge modulo F4-remainder) + PUBLISH-R9 PRESENT-SOUND (filed + #91-folded
  + A56-upheld; R52 miss = timing race, no fault — §3 proof: #91
  P9-present+R52-absent + R52-#90-detection + P9-basis-wall jointly prove
  timing over path/scope error). 0 faults. F1..F6 INFO (disposed §4).
  R52-P9-absent-STALE + G21-65/18-latest noted. Grade: A57 SOUND,
  verdict-folded HERE. Triage-side fold DONE R54 per OPEN-FIXES tail
  (claim-table-grade; REFRESH54-NOTES out-of-wall).
- A58 (AUDIT-R58): R53 SOUND (2+4+0 exact, open-29 HOLD, folds faithful,
  intakes disciplined, staleness correct) + A57 SOUND (R52 + A56 + P9-existence
  upholds, 0-faults, F1..F6 converge modulo; P9-intake prediction CONVERGES
  SUPERSET — R53 delivered DIRECT FIRST) + SANITIZER-R4 SOUND-as-filed
  (CLEAN lane-enc pack9-state; scope/selftest/fuzz/leaks coherent; gaps
  honest; hash-note + 739-delta INFO). 0 faults. F1..F6 INFO (disposed §4).
  Grade: A58 SOUND, verdict-folded HERE. Triage-side fold rides R54/R55.
- SANITIZER-R4: CLEAN lane-enc pack9-state (7413 lines / 262577 B, sha1
  29b69ff9-bytes-as-read — PINNED, see v3/enc-merge §2 + R58-F3 disposition
  §4; brief/R14-FULL 0a4122e0 NOT matched, size/lines match, recorded as-is).
  Build DONE (ASan+UBSan + plain twins, enc 0 warnings; battery_r4.c 2
  pre-existing throwaway-only). Selftest DONE (battery 14/14 + solver/u33dbg
  probe-match + 6/6 carryover IDENT, 0 hits). Emission-fuzz DONE (4x400K =
  1.6M iters, 391043 acc / 408345 refused / 271593 raw / 118711 comp / 81263
  solver-ok, anom=0, 0 hits, API gates pass, ~6.4min in-budget; acc-vs-raw+comp
  delta 739 INFO per R58-F4). Leaks DONE (library zero-alloc by grep; 11 paths
  zero-leaks; fuzz_plain 20K clean re-run disclosed). F1 NO-NEW-EVIDENCE.
  Gaps honest (goldens substituted not re-run; L5/L9 + generalization NOT
  fuzzed — u34-owned gaps 1-7; time-bounded; scratch-pointer paths NOT
  exercised; LSan unavailable; hash mismatch recorded). Grade: R4-CLEAN
  verdict-graded HERE AS LANE-STATE (pack9 NEW code first sanitizer round:
  u33/u35 arms + solver + emission seam). Never merged-tree sanitizer.
  Triage-side fold DONE R54 per OPEN-FIXES tail; reconciliation + 739-note
  ride next sanitizer touch.
- #92 (mailbox refresh #92, L4221-4265): R52 FORMAL (1+2+2: A55 triage-folded
  DIRECT-FIRST, H51-staged packet-14, #89 folded, P9-absent-note NOW-STALE,
  #90-carried, open-29 HOLD, G21-62/18 adopted-in-window, H52-owns-next) +
  A56 SOUND FILED (R51 + A55 + SPECAMEND-R1 + PUBLISH-R9 audit-upheld; R9
  sequencing-nit verdict-immune; 0 faults, F1..F5 INFO). Converges R53/A57/A58
  direct every checkable cell. No fork. 10/21 HOLDS formally, R30 owns,
  ~98% HOLD. Grade: #92 intake-folded HERE (verdict-grade intake, never rows).
- #93: ABSENT (file ends L4265; no #93). Nothing to fold. Never invent.
  Next mailbox owns #93.
- R54 (OPEN-FIXES tail §§ L478-499, CLAIM-TABLE-GRADE ONLY — REFRESH54-NOTES
  out-of-wall, full fold rides next verdict): A57 FOLDED-DIRECT + SANITIZER-R4
  FOLDED-DIRECT (CLEAN lane-enc pack9-state, 6 gaps incl scratch-leg +
  hash-mismatch; G19-UP-pressure; verdict-grade rides R31 — GRANTED HERE §1)
  + SPECFINAL-v3-DRAFT FOLDED-intake (head-only intake-grade: v3-DRAFT-filed =
  v2 + 2-slips; draft-record-never-row; compile+adopt parent-owed; v3-STAGED)
  + #92 NOTE-already-folded (no-op, file ends L4265, never re-counted).
  Split 2+1+1. Open 29 HOLDS. Converges this verdict's direct reads, no fork.

## 2. Five gate questions — HOLD/GO counts

- R8-tail? HOLD (NO-GO). R8 6/11 partial #87-stated via #88..#92/R52/P9-carry,
  NOT re-verified HERE (no R8 read in-wall; A56/A57/A58 all scope it to
  next-audit — no fault inferred). Bar UNCHANGED: FULL 59752 DEC=0 +
  ENC==16794 EXACT + COMP==45.2% EXACT + RAW-89 exact redrive + N4 CC-60-vs-64
  reconcile + N5 acceptance-ceremony (demonstrated, acceptance-owed) + N8/F2
  re-confirm + fresh unit + twobuild re-run; ANY ENC/COMP delta =
  contamination. Owed: slices 42-76 + anchors + COMP-re-measure + ceremony +
  re-runs. Sole P0 closer. Never cite R8-graded-HERE / 11/11 / GREEN.
- P0-R7R1? HOLD (NO-GO formal). P0 1 HOLDS TAIL-SUBSTANTIAL regrind-gated.
  Stack UNCHANGED this round (R53/A57/A58/R4/#92 add ZERO decode legs —
  audit/publish/derivation/intake/enc-sanitizer only): M38-merged 549d27ab +
  R23 B1-B3 green + R30 verdict-grade + audit chain + PUBLISH-R9 reconfirm +
  R3 sanitizer-leg + WATCH-29 silicon-accept (corroboration, never close).
  CLOSE needs TAIL-REGRIND GREEN only. POST-GREEN-SPLIT: close-grade rides
  post-GREEN supplement/next-verdict. Never cite P0-closed / TAIL-green /
  regrind-waived / any-lane-closes-P0 (R3/A49/IOS/A52..A58/floor/R14/13/13/
  publish/specamend — full never-list per R53 §P0).
- u34? HOLD (owed, NOT RUN). u34-generalization ZERO: pack9 gaps 1-4 + H3 +
  43B-source + u18-skew (p33..56 cheap-Q-probe, R50-F4) + BODY-erratum + L106
  t5b-typo-fix (parent-owed; u34-bar uses corrected sha) + per-vector-C +
  nSym + overflow + ib1 + U3/PAD1 + g6 + estimator + remainder. u34-bar re-run
  GATE owed (13/13 + 7/7-corrected + 18/18 + fresh-battery-14/14 vs post-u34
  tree; gate-event per R51-F5, never a watch-row). R4 scope EXCLUDES L5/L9 +
  generalization (u34-owned gaps 1-7 carried). No u34 filing in-wall. Never
  cite u34-closed / generalization-graded / emission-verdict-graded.
- enc-merge? NO-CLAIM (not a gate; nothing owed under that name). Per R53
  rerun-3 (ADOPTED HERE): no enc-merge artifact in any read-allow; pack9-state
  enc 262577B is the R14 testlane DUT, not a merge record; parent owns merge
  timing, never invent. R4-CLEAN pins to 29b69ff9-bytes-as-read (R14-FULL
  0a4122e0 NOT matched — reconciliation owed next sanitizer touch). Rides
  Q11-CONSUME remainder as byte-identity-push WATCH. Never cite enc-merged /
  merge-record / 0a4122e0-as-R4-bytes.
- v3? HOLD (STAGED, not compiled). SPECAMEND-R1 SOUND-as-filed (A56 arithmetic
  VERIFIED Slip-1/Slip-2; blast-radius HONEST; v2-FROZEN zero-edits;
  triage-FILED-R51 record-never-row; A57/A58 carry). SPECFINAL-v3-DRAFT FILED
  = v2 + 2-slips (R54 intake, head-only intake-grade via OPEN-FIXES tail;
  draft-record-never-row). Compile + adopt PARENT-OWED (Slip-1 L329 + Slip-2
  L327/L328; L330/L331/L332 UNCHANGED; S3.13 re-confirm; decoder/testlane +
  non-u33/u35-arm audits). v2-FROZEN STANDS (zero edits). v3 is spec-final
  blocker, never battery blocker. Never cite v3-compiled / v3-adopted /
  v2-superseded / specamend-closes-P0.

Counts: 0 GO / 4 HOLD / 1 NO-CLAIM / 0 flips. (R8-tail HOLD, P0 HOLD, u34 HOLD,
enc-merge NO-CLAIM, v3 HOLD.)

## 3. Verdict table G1-G21 (+ wall/iOS) — 10/21 HOLDS, 0 flips

GO (10, all HOLD):
- G1 GO HOLDS (zero-warnings chain; no new build in-wall; M38 933/0 both-opts
  carried via R53).
- G2 GO HOLDS (933/0 + T5-replay-EXTENDED caveat untouched; no new unit legs;
  TC1/TC2/trailing/R10-shape pins still owed — follow-up, never failure).
- G3 GO HOLDS (selftest OK; no new legs).
- G4 GO-STALE HOLDS (smoke corpus PROVEN-blind new shapes; re-baseline owed
  at regrind/R7; qualifier carried, never cited bare-GO).
- G7 GO HOLDS (decoder COMP classes; R4 enc-side only, zero dec legs).
- G9 GO HOLDS. G10 GO HOLDS. G13 GO HOLDS.
- G15 GO HOLDS (o79-guard MANDATORY every dec merge; 62880B TRUE-vector gap
  persists).
- G16 GO UNQUALIFIED HOLDS (B2-only scope ruling; T4-record CLOSED; B2-P0
  DEAD; pools-P0 G6-owned exclusively. This round adds zero B2 legs. Never
  cite pools-P0 / R8-tail / regrind as G16.)
- wall GO HOLDS. iOS GO HOLDS (R3 = no-drift+floors ONLY carried; IOS-R4
  DUT-day-DONE triage-grade via R53-carry — verdict-grade DIRECT owed, file
  out-of-wall; M35-delta CONDITIONAL until absolute-pins verdict-grade).

NO-GO (11, all HOLD):
- G5 NO-GO HOLDS (decode-leg DONE-WITH-P0; two-build ABSENT = publish
  hard-blocker; M38 one-vendor leg triage-grade via R53-carry, re-run owed at
  regrind; P0-GREEN + reverify join path).
- G6 NO-GO P0-OWNED HOLDS (DEC-29 FAIL-valid; tail SUBSTANTIAL 6/11; CLOSE
  needs 11/11 GREEN + post-GREEN close-grade; #53/#58 + 62880B + B1-hi +
  keyed-n-small + b8-key-n-small carry).
- G8 NO-GO partial HOLDS (13/13 FULL lane-CLOSED triage-folded x3
  R51/R52/R53 + audit-upheld x2 A55/A56 + chain-CONFIRMED A57/A58 +
  publish-graded P9; verdict-grade DIRECT still owed — P9/R14-FULL/Q15/
  pack-files out-of-wall; generalization ZERO; ZERO merged emission bytes;
  enc moves on emission bytes only).
- G11 NO-GO HOLDS (R-002 F5 MAJOR + model gates carry).
- G12 NO-GO HOLDS (Q26 + Q7-UPHELD carried + T4-native-11 + Still-OPEN-6 +
  post-R11 confirmatory carry).
- G14 NO-GO HOLDS (R-130 breadth; no XBLD5 legs).
- G17 NO-GO HOLDS (R5 audit-grade; (a)(b) + HUF-dec wall/packer-gated).
- G18 NO-GO HOLDS (no harness asserts).
- G19 NO-GO HOLDS, UP-in-red (R4-CLEAN verdict-graded HERE lane-state: first
  pack9-NEW-code sanitizer round, 1.6M iters 0-hits, 11-path leaks zero,
  zero-alloc; sha-pinned 29b69ff9; gaps carried. Still owed: R1/R2/R3/PINSET
  DIRECT verdict-grade + residuals-7 + A49-F1/F2/F3 + battery/CLI/grammar +
  merged-tree emission coverage. Never cite R4 as merged-tree sanitizer.)
- G20 NO-GO HOLDS (B1 license owner-decision blocks all).
- G21 NO-GO HOLDS, DOWN STALER-65/18 (R30 verdict-count 18 carried; R31 files
  HERE = count 19; §2/§3/§4 refresh12-basis + tmp/ deltas; merger applies
  Block-D + F1x2 + R12...R53 + PUBLISH-R7/R8/R9 + H47-10 + H48-11 + H49-12 +
  H51-14 + H52-15-staged + A51..A58 + R14-FLOOR/FULL + SPECAMEND-R1 + R8-partial
  deltas; stale-marks carry incl R52-P9-absent stale-per-R9-filed,
  H52-A56/R52-absent stale-per-filed, R53-R4-absent stale-per-R4-filed,
  value-diff per R53-F3; next mailbox declares 66/19).

Counts: GO 10/21 + wall + iOS; NO-GO 11/21; flips 0.
Percent: ~98% HOLD (R30 owns dec98/enc94/ver99/pub55, carried via #92;
re-derive owed on GREEN + full grants. NOT 99%: P0 unverified + zero merged
emission bytes + DIRECT chain + close-grade all owed.)

## 4. F-dispositions (R57-F1..F6 + R58-F1..F6; earlier F-sets carried)

- R57-F1 directness: ADOPTED (same discipline one wall-step deeper: R53/A57/
  A58/R4/#92 direct HERE; R48..R52/A54/A55/R14-FULL/SPECAMEND/P9/H51/H52/#86..
  #91 carry-fidelity + cross-convergence; execution + v3-compile out-of-wall;
  full verdict-grade rides grants §5.2).
- R57-F2 staleness 65/18: ADOPTED (65/18-latest via #92; diffs 65-64=1 /
  65-63=2 / 65-62=3 / 65-61=4 exact; never cite 64/18-or-earlier as current).
- R57-F3 P9-sequencing: CLOSED (R53 marked P9-absent NOW-STALE + folded P9
  DIRECT FIRST — superset of A57 prediction; timing-race no-fault stands).
- R57-F4 brief 1+2+0 nit: NOTED-verdict-immune (filed 1+2+2 governs;
  correction owed next brief touch — carries).
- R57-F5 convergence-modulo + H50-nit: (a) CONVERGES (R53 carries #86/#87
  DIRECT-intake to NEXT-triage per R53-owns-OPEN-NEXT, established pattern,
  no fault); (b) H50-REMAINS "#86/#87-intake" trim still owed next triage
  touch — carries.
- R57-F6 carry-list: ADOPTED as R31 carries (with R4-filed + R54-tail-visible
  updates §5).
- R58-F1 directness: ADOPTED (same, one step deeper; R4 carry-fidelity +
  cross-convergence + full in-wall tables, no byte re-measure).
- R58-F2 staleness: ADOPTED (65/18 latest; R53-P9-absent NOW-STALE DONE;
  R53-R4-absent STALE-per-R4-filed noted; R54-absent STALE standing).
- R58-F3 R4 hash-note: VERDICT-PINNED (R4-CLEAN applies to 29b69ff9-
  bytes-as-read ONLY; lane/parent reconciles vs 0a4122e0; one-line
  reconciliation owed next sanitizer touch; any merged-tree cite must re-pin).
- R58-F4 739-delta: NOTED-verdict-immune (acc 391043 vs raw+comp 390304;
  per-leg 194/189/194/162 systematic, likely API-gate/unclassified; fuzz
  conclusion unaffected; one-line accounting note owed next sanitizer touch).
- R58-F5 wording set: (a) R53-owns "P9-intake DONE-HERE" understatement
  (filed P9 DIRECT FIRST; R52-owns line states it correctly) — one-line
  correction owed next triage touch; (b) H52-PARTIAL correct, H53-owns-next
  stands; (c) #86/#87 carried, established pattern; (d) H50-trim still owed.
  All verdict-immune, all carry.
- R58-F6 carry-list: ADOPTED as R31 carries §5 (with R54-tail + #93-absent
  updates).
- Earlier F-sets (R50-F3/F4, R51-F2/F4/F5, R52-F1..F8, R53-F1..F4, R54-F1..F5,
  R55-F1..F5, R56-F1..F5, A49-F1/F2/F3/F5): CARRIED (out-of-wall; disposition
  rides grants §5.2).

## 5. Reruns-owed R31 (in priority order; extends R53 1-9)

1. TAIL-REGRIND post-M38/post-R23 (parent-sanctioned LONG run ONLY; R23-FLUSH4
   resume recipe; MUST run under M38 freeze 549d27ab else fresh-freeze + full
   Blocks 1-4 re-run; FULL 59752 DEC=0 + ENC==16794 EXACT + COMP==45.2% EXACT
   + RAW-89 exact redrive + N4 reconcile + N5 ceremony (demonstrated,
   acceptance-owed) + N8/F2 re-confirm + fresh unit + twobuild re-run; ANY
   ENC/COMP delta = contamination; R8-6/11-partial DEC-0-ENC-EXACT-so-far,
   slices-42-76 + anchors + COMP-re-measure OWED). Closes P0. Gates G6 +
   G5-decode-leg + dec98->99. TOP — sole P0.
2. R31-supplement/full post-GREEN (THIS filing = R31-INTAKE-GRADE on allowed
   set; post-GREEN close-grade P0/G6/G5/dec98->99 + full OWNS-docket rides
   grants + GREEN: Q11-GRADE DIRECT (+pack8/R14-FLOOR/FULL-grade + SPECAMEND-
   compile-note + IOS-R4-grade + R8-grade) + R7-DIRECT + 77-pin + F3 + F4 +
   R1/R2/R3/PINSET-DIRECT -> G19 REAL + INFO-2 + R39-F5 + R42..R54/A48..A58
   folds + PUBLISH-R5/R6/R7/R8/R9 + F2-verify + F-dispositions (R50-F3/F4 +
   R51-F2/F4/F5 + R52-F1..F8 + R53-F1..F4 + R54-F1..F5 + R55-F1..F5 + R56-F1..F5
   carried; R57-F1..F6 + R58-F1..F6 disposed §4) + re-derive). GRANTS (full
   tmp/ paths): Q11/Q14/Q15-ANSWERS + pack6e/6f/7/8 records + R14-PLAN/FLOOR/
   FULL + SPECAMEND-R1 + SPECFINAL-v3-DRAFT + IOS-R4 + PUBLISH-R5/R6/R7/R8/R9 +
   A47..A58 + SANITIZER-R1/R2/R3 + DUT-CHECK-R1 + ENC-VERIFY-R1 +
   DIVERGENCE-R7 + RUN-R7/RUN-R8 (round7/ + round8/) + R26-text + R20-text +
   R1/R2/PINSET + REFRESH54-NOTES + #93-when-filed to verdict allow.
   (H52/H53 packets ride merger-NOT-verdict-grants.)
3. Q11-CONSUME parse remainder (UNCHANGED-NARROWED: e5-parse + h1-payload
   PINNED-class CLOSED lane-side; SPECAMEND S3.10 rules golden-proven
   AUDIT-VERIFIED; owed: u34-generalization pack9-gaps-1-4 + u18-skew +
   H3 + L106-fix + BODY-erratum + per-vector-C + nSym + overflow + ib1 +
   U3/PAD1 + g6 + estimator + remainder + v3-compile parent-side. Enc moves
   on emission bytes only. enc-merge NO-CLAIM carried §2. u34-bar re-run
   gate carried §2.)
4. R1/R2/R3/PINSET-DIRECT grants -> G19 REAL + G2 banked (R2/R3 triage-folded
   R44/R46, A49-corroborated, chain-carried A50..A58; R4 verdict-graded HERE
   joins chain as pack9-NEW-code leg; verdict-grade folds ride §5.2. R33b +
   R39-F5 ride same intake.)
5. Q15-ROUND remainder (pack7-ask half CLOSED 5/5; PROBE half owed: gap-i +
   F4 + F3 + Q13-1B WATCH + tc14 + skew-candidate; AFTER-GREEN preferred,
   oracle-probes-independent).
6. NEXT-AUDIT FRESH (A48..A58 CLOSED-window: A57 folded R54-triage per
   OPEN-FIXES tail, A58 verdict-folded HERE triage-fold rides R54/R55, R4
   both-folded; never re-open. OWNS: R45..R54/R31/R44 fold check + Q15-grade
   + pack7/pack8-identity + R14-FLOOR/FULL-check + SPECAMEND-check +
   A52..A58-check + PUBLISH-R7/R8/R9-check + IOS-R4-check + ENC-VERIFY +
   R3/R4-sanitizer-check + DUT + R14-PLAN + estimator + H44..H52 +
   #73..#92 folds + F4/F3 exhibits + INFO-2 + R7-DIRECT-leg + pack6e-H2 +
   R2/R3-verdict-legs + A49-F1-check + R50-F3/F4 + R51-F2/F4/F5 +
   R53-F3-convention + R54-F1..F5 + R55-F1..F5 + R56-F1..F5 + R57-F1..F6 +
   R58-F1..F6 + P9-F3-nit-check + R8-partial check + R8-grade-check-if-filed.)
7. Post-R11 confirmatory (T4 ZERO-dec + T5-FROZEN-hygiene + q1-gate + pre-gates
   L0[6]/Pass0/R16 + sanitizer residuals R2/R3 + R4-residuals: hash-
   reconciliation + 739-accounting + scratch-leg + L5/L9-generalization-when-
   u34 + goldens re-run at wall-lift + IOS-R4 residue u32-fire-ENC +
   u18-cap-caveat pin-batch + (floor,cap) sweep + triple-arm moot-or-redesign
   + small-cap INFO).
8. Publish? NO (PUBLISH-R9 FILED+folded+upheld: NO-10/11 + G8-13/13-full-2nd +
   B-rows + 14-blockers + THREE-narrowed-or-advanced + M38-note; THREE
   hard-blockers stand: P0-tail-substantial + emission-partial-lane-CLOSED
   (13/13 IDENT + FULL-CLOSED + Q15-CONSUMED + P9-graded + A56-upheld, u34-
   generalization ZERO, verdict-grade DIRECT owed) + H2/H3-parent-side +
   SPECAMEND-v3-NEW parent-carry; iOS-DROPS-OUT lane-side; B1+B5 gate. P9-F3-
   nit correction owed next publish touch. Next refresh per A48-F5-extended
   + R52/R53/A56/A57/A58/#90/#91/#92.)
9. Carries: M38-commit PARENT-OWED (549d27ab staged, not a git repo) +
   R10-47/floors CLOSED-via-R23 + #93 ABSENT (file ends L4265; next mailbox
   owns #93; never cite #93) + REFRESH54-NOTES direct fold owed (R54 §
   claim-table-grade HERE: A57-DIRECT + R4-DIRECT + v3-DRAFT-intake +
   #92-no-op, open 29, converges) + v3-compile parent-side (Slip-1 L329 +
   Slip-2 L327/L328; S3.13 re-confirm; decoder/testlane + non-u33/u35 audits;
   L106-fix with corrected sha; v2-FROZEN-until-compile) + H53-owns-next
   (R52-row + A56-row + R31-if-filed + R8-row-when-GREEN + A54-remainder +
   #80/#82/#85/#88/#90/#91/#92-intake; additive H38..H52; merger applies) +
   A47/H44/H46/A50/A51/A54-DIRECT + #73/#75..#83/#86/#87-intake + F3/F6-split
   + g4/g5-fix + F5-confirm + R51-F4/F5 + battery-14-enumerate (parse-fold leg
   carries; R48/R49/R50-legs LAPSED) + R52-F3/F7 + R53-F3 + u34-bar + T5-
   EXTENDED + COMP-R10 + S5.5/P3-before-P3 + solver/P2->P4 + L0+v2 (e00
   LANE-OUT; r43/e5/h1 NOT-e00) + wrap #53/#58 + M12 (ONLY M23-T6-7/7) + pins
   batch (TC1/trailing/R10/R11/R12-refuse-DONE + iOS-absolute-DONE + u18-cap
   exempt-or-re-cap + R14-IDENT/GOLDEN/ENC-DONE + L106-corrected-at-u34) + Q7-
   followups + two-build + perf-GAPs/docs/license + budget-cap + cleanup HELD
   (0 freed).

## 6. Scope / staleness / never-cites

- Scope: verdict-grade HERE covers R53 + A57 + A58 + R4-lane-state + #92-intake
  + R54-claim-table-tail ONLY. R30-basis carried via #92 (mailbox-grade).
  R8-6/11 carried via #87-stated (never re-verified). M38/R23/R3/IOS-R4/Q11/
  Q14/Q15/pack6e-8/R14-PLAN/FLOOR/FULL/SPECAMEND/PUBLISH-R5..R9/A47..A56/R1/R2/
  PINSET/DUT/ENC-VERIFY/RUN-R7/RUN-R8/R26/R20 carried via R53/A57/A58-grades
  (never direct, never beyond grade).
- G21: STALER-65/18 carried (R30 verdict-count 18); R31 files HERE (count 19);
  next mailbox declares 66/19. Never cite 64/18-or-earlier as current.
- Never cite: P0-closed / TAIL-green / regrind-waived / decode-0-full-span /
  any-lane-closes-P0 (R53 §P0 never-list adopted) / R4-as-merged-tree /
  R4-CLEAN-without-sha-29b69ff9 / enc-merge-as-artifact / v3-compiled /
  v3-adopted / v2-superseded / u34-closed / generalization-graded /
  G8-verdict-graded / R8-graded-HERE / 11/11 / GREEN / #93-cited /
  inverted-P0-direction (R37-ERRATUM governs: decoder-REFUSE vs oracle-ACCEPT
  ONLY) / G16-with-pools-legs / N5-accepted-bare / 469-as-leg /
  12/12-accepts / floors-unprobed / Q13-unseen / scope-ruling-gating.

READS: 6/6 hit (MAILBOX tail #91/#92 L4180-4265, REFRESH53-NOTES, OPEN-FIXES
tail R52/R53/R54 §§, AUDIT-R57, AUDIT-R58, SANITIZER-R4). #93 absent (file ends
L4265). 1 write (this file). No LZMESH/ contact.
