# REFRESH6-NOTES.md — derivation refresh round7 checkpoint log

Task: refresh DERIVATION.md + PROMOTE-CHECKLIST.md with M24/M25 +
COMP-R9 + FUZZDEC-R8 + triage refresh9 + verdict refresh7 + re-grade
gates (G2?).
Wall: read_file ONLY on allowed lanes. No .c contact. No commits.

## Flush 1 (reads complete)
- tmp/derivation/DERIVATION.md + PROMOTE-CHECKLIST.md (base, M22/M23
  era, 8/21 GREEN, G2 RED 636/6 pins) + REFRESH5-NOTES.md (prior log)
- tmp/portrepo/DECISIONS.md M24 (dec-u6q P1-mech 2 surgical hunks:
  e00 5B-overlong u<=254 C16-FAIL + ZA [9,bo)-slack tolerance; enc-u22
  E2a-remainder 11 edits: SPLITMIN 9/RAWMAX 12 + sched floors +
  u22_tail_raw + RAW-tail branches; unit 649/5 = 5 m22-e2a sliver pins
  BY DESIGN, old m19-m12 9/0 + m21-wrap 8/0 FIXED lane-side; smoke
  PASS; proofs u6q 5/5 + u22 slivers 9/9 ALL-PASS transient) + M25
  (enc-u21 SHAPE-R12: lead r0 in {1,2} + isolated interior singletons,
  8 hunks, 3007 lines cmp-identical, zero merge edits, no dec merge;
  unit 691/0 GREEN first since M20; T5 21/21 flips self+oracle-accepts+
  p_dec_o sizes lane-EXACT, ident 9/21, 12/21 lead1 TOKREPEAT style;
  T6 U21-LIT2 CONFIRMED 6/6 accepts+ident)
- tmp/compverify/round9/COMP-VERIFY-R9.md (M25 DUT 64325ad9, frozen
  bin, ALL probes vs freeze): SHAPE-R12 21/21 COMP flips legs 21/21
  ident 9/21, U21-LIT2 6/6 CONFIRMED independent, size pins 18/21
  (3 = singleton3 layout guess, both sides 32B ident), vetoes 6/6
  RAW + extras 6/6, 179-corpus ROW-IDENTICAL (166 ident, EXP/M12
  identical), SHAPE-R 124 + SHAPE-P-SUF 175 + E2a 36 + sliver-8 +
  e00/ZA 283 reruns ALL row-identical, unit 691/0 re-verified,
  0 crash/nondet. Verdict: M25 CONFIRMED.
- tmp/fuzzdec/round8/FUZZDEC-R8.md (M24 DUT beef761f, oracle pinned
  R2->R8 bit-identical): PASS-WITH-KNOWN-REMAINDER, 107520 mutants +
  2240 valid, 425->423 (2 ZA slack closes byte-exact both-ok, added
  0; both-ok +2, both-refused 81550 standstill); REV 8/8 still REV
  (plen==raw, overlong hypothesis FALSIFIED, exclusion chain cap +
  wrap-lit/decode_len + wrap-match + overlong ALL silent); ZA 417->
  415 (slack arm CONFIRMED narrowly 2/417 ~0.5%, remainder non-slack
  e00 288/e01 49/e05 44/e09 34); overlong arm SILENT (0 flips either
  way, live per M24 T6 P1); repros R8R1==R7R1 R8R2==R7R2; TRUNC/
  expansion GONE; valid 2240/2240; 0 crash/timeout/nondet.
- tmp/triage/OPEN-FIXES.md refresh9 + REFRESH9-NOTES.md (7 closed:
  M25-merge, u21 PROVEN incl LIT2, R8 leg 425->423, COMP-R8 leg 34/36
  ceiling, E2a-remainder PROVEN, u6q SPLIT-verdict, 5-pin FIXED 691/0;
  7-vs-8 RECONCILED 5+2/5+3; new: u6t 4th-mech hunt TOP, E2a-ceiling
  note 34/36, U21-TOKREPEAT, u23 no-show, R9-bundle rollover, #53
  tension STANDS; open 17, 0 P0, 2 P1 REV-e00-8 + ZA-415). COMP-R8
  details second-hand via triage9 (E2a 29->34 ceiling HIT, sliver-8
  8/8 ident, e00/ZA spots 37/37 + 246/246, 179 + SHAPE-R + SHAPE-P-SUF
  row-identical, unit 649/5; M24 DUT) — COMP-R8.md NOT in read-allow,
  never opened. FUZZDEC-R7 second-hand (425->425 identical, wrap
  FULLY excluded, #53 fuzz leg 0 flips).
- tmp/verdict/VERDICT-DRAFT.md + REFRESH7-NOTES.md (verdict refresh7:
  NO-GO/NO-GO, ~89% decoder ~98% encoder ~78%, 8/21 GREEN held, G2
  RED 649/5 pin-churn; folds M24 + COMP-R8-direct + triage8; predates
  M25, FUZZDEC-R8, COMP-R9, triage9 — superseded here on those).

Key sequencing notes:
- COMP-R9 DUT = M25 (enc/u21 material, dec == M24). R9 rebuild found
  binaries current; unit 691/0 matches M25 T4 exactly (first
  all-green gate re-verified on frozen bytes).
- FUZZDEC-R8 DUT = M24 dec (u21 enc-side immaterial to dec verdict).
  R8 preview (425 rows vs frozen pair) reproduced by campaign
  exactly; stable seeds => 423/423 carried mut rows byte-identical.
- Triage9 "COMP-R9 owed" + "u21 merge-proof-only" notes SUPERSEDED
  by COMP-R9 direct (u21 now compverify-PROVEN 21/21 + LIT2 6/6).
- Verdict7 "NO M25 / FUZZDEC-R8 ABSENT / 8/21" notes SUPERSEDED
  (M25 + R8 graded direct here; G2 re-greens).
- #53 forged-vector tension STANDS (COMP-R8 + COMP-R9 both no wrap
  rerun; credit ONLY M23 T6 7/7 merge-proof, no PROVEN upgrade).
- No FUZZDEC-R9, fullbattery-R5, PERFMUST-R4 in lane (all owed).
  PERFMUST-R3 now staler (M21 DUT, 4 merges behind).

Next: DERIVATION.md update.

## Flush 2 (DERIVATION.md updated in place)
- Header: round7 refresh line + M24/M25/R7-second-hand/R8/COMP-R8-
  second-hand/COMP-R9 shorthand; base verdicts updated (triage
  refresh9 closes, M24/M25 gates, VERDICT refresh7 ~89% predates
  M25/R8-fuzz/R9).
- Read notes: unchanged (BAT-R4 still only battery file; R2/base absent).
- S3.1 +COMP-R8-second-hand + COMP-R9 zero-drift legs; S3.3 u6q
  slack LANDED + R8 2/417 PROVEN + 415 non-slack + 4th-mech hunt +
  R7 #53-fuzz-leg + tension STANDS; S3.12 N35 holds R8/R9; S3.13
  +COMP-R8-second-hand (ceiling/slivers/spots) + COMP-R9 SHAPE-R12
  21/21 + zero drift, residual restated (slivers out, TOKREPEAT/
  U10-CNT in); S4.2 slivers CLOSED + m12/m22 pins FIXED + m12proof
  identical + C-NEW2 carries; S4.3 overlong-FALSIFIED + exclusion
  chain +1 + u6q landed + 4th-mech; S4.4 pins FIXED + tension
  STANDS + R7-fuzz-leg + R8 added-0; S4.5 +R7/R8 holds + overlong
  silent.
- S5.1 +R7/R8/COMP-R8/COMP-R9 0 nondet + M24/M25 suites green; S5.2
  +R8/R9 legs + residual restated (E2a out, TOKREPEAT/R12B in);
  S5.3 +SHAPE-R12 CLOSED-MERGED+PROVEN (21/21, LIT2 CONFIRMED,
  TOKREPEAT open, R12 partial); S5.4 +E2a-remainder CLOSED (u22,
  34/36 ceiling, 7-vs-8 reconciled); S5.5 +TOKREPEAT OPEN; S5.6
  sliver-tail CLOSED + LIT2 CONFIRMED out; S5.7 U10-CNT 2 cells +
  L0-exclusion holds u21 + R9 lead1esc note; S5.8 F5-none + HB
  gaps inherit u21 + TAIL13 out; S5.9 PB vindicated + u21; S6.6
  +R9 L9 ident; S7.3 +SHAPE-R12/E2a live + remainder; MINORs
  re-verified R9/M25 (E-B6 watch +LIT2-live, sliver-tail out).
- §C: smoke M25 PASS, unit 649/5 + 691/0 (G2 GREEN),
  COMP-R8-second-hand + COMP-R9 numbers, R7-second-hand + R8 legs,
  R9-bundle (FUZZDEC-R9/fullbattery-R5/PERF-R4 pending, COMP-R9
  DONE), DUT notes (R8 M24 dec, R9 M25 enc, BAT-R4 stalest,
  PERF-R3 staler).
- §D: R3 now STALER by M24/M25 (4 merges behind, u22/u21
  unmeasured, R4 owed post-all). §E: unchanged.
- §F: mapped +M24/M25/R8/COMP-R8-second-hand/COMP-R9/triage9/
  verdict7; OPENs +TOKREPEAT/R12B/ceiling-note, -TAIL13-sliver/
  -LIT2; round7 closed-list (SHAPE-R12/E2a-remainder/u6q-SPLIT/
  #53-fuzz-leg/pins-FIXED/triage9); blockers 10 held (composition
  rotated: G2-pins + slivers out; TOKREPEAT + 4th-mech-hunt in;
  R7+ -> R9+ bundle); chain holds (1 MISSING limb narrowed;
  S4.4/S4.5 carry row-level).

Next: PROMOTE-CHECKLIST.md re-grade.

## Flush 3 (PROMOTE-CHECKLIST.md re-graded — DONE)
Grades (GREEN 9/21, was 8/21 — G2 re-greened 691/0):
- GREEN held: G1 (M25 zero-warn), G3, G4 (smoke PASS 1232/0 M10-M25;
  corpus lacks SUF/R12/sliver flippers + 62881 cells + E1/E2
  textures), G7 (strengthened: u6q merged, R8 2 closes, spots green;
  flips + row-level ride G16), G9 (E-B3 re-verified R9/M25, E-B7/
  E-B4 proofs owed, E-B5 interim + TOKREPEAT, TAIL13 out), G10
  (revert holds M15-M25), G13 (MTF holds; N35 pins R8/R9 verbatim),
  G15 (D-B7 holds; m12proof identical R9; boundary probe owed #14;
  C-NEW2 rides G6).
- G2 RED->GREEN (re-greened, test-lane completed): 691/0 M25
  (21 binaries, first 0-FAIL since M20; COMP-R9 re-verifies 691/0
  on frozen M25). Path M23 636/6 -> M24 649/5 (old sets FIXED,
  5 NEW sliver BY-DESIGN) -> M25 691/0 (pins flipped + new
  m24-e2a-tail 18/0 + m24-u6q-dec 19/0; 654+37=691 exact).
- RED partial: G5 (still only BAT-R4 file, FAIL-ENC, STALEST build;
  PASS x2 owed, fullbattery-R5 must show R12 narrowing + E2a
  ceiling), G6 (decode-green++++: COMP-R9 zero drift + SHAPE-R12/
  LIT2/E2a/sliver/spot proofs + u6q LANDED + R8 2 closes; pads/
  wrap/K28/C14-C16 + ZA-415 + REV-e00-8 + row-level + C-NEW1 +
  new-schedule re-probe open), G8 (runs + periodic + LONG + SUF +
  SHAPE-R 42/42 + E2a CLOSED-except-U10-CNT + SHAPE-R12 21/21 +
  LIT2 6/6 + M12-sched ident CLOSED; E1-remainder + TOKREPEAT +
  R12B + U10-CNT + seq/text + style deltas open), G16 (narrow:
  R8 ran 425->423 u6q SPLIT-verdict; #53 fuzz leg CLOSED R7;
  COMP wrap-rerun + FUZZDEC-R9 4th-mech + C-NEW1 docket + reruns
  owed; APP-G R4R1/R4R2/R4R3 gate pinned).
- RED: G11 (R-002; F5-none inherited by u21, u22 split-only),
  G12 (Q26; +U21-R12B/TOKREPEAT, -TAIL13-sliver, -LIT2), G14
  (R-130), G17 (PERF-R3 now STALER M21-DUT 4 merges behind; (a)
  u19/u20/u22/u21 unmeasured; O5 open, PM STATIC, zeros-enc
  watch, R4 owed), G18 (no asserts), G19 (re-audit owed incl
  u22/u6q/u21; R4-R8 ~1.14M + BAT-R4 + COMP-R9 clean interim),
  G20 (memo only), G21 (round7 done in tmp/; README stale, shells,
  DOCS batch grows, E-B11 unratified).
Coverage delta: §A S3.1/S3.13 +COMP-R8-second-hand/R9 legs (179
166 row-identical, shaper12 21/21, LIT2 6/6, e2a 34 ceiling,
sliver-8 8/8, spots 37/37+246/246), S3.3 u6q-LANDED + R8
2/417-PROVEN + 415-non-slack + 4th-mech-hunt, S3.12 N35 holds
R8/R9, S4.2 slivers->CLOSED + pins-FIXED + m12proof-identical,
S4.3 overlong-FALSIFIED + exclusion-chain-+1 + 4th-mech, S4.4
pins-FIXED + tension-STANDS + R7-fuzz-leg-CLOSED + R8-added-0,
S4.5 +R7/R8-holds + overlong-silent; §B S5.1 +R7/R8/R9 0-nondet
+ M24/M25 suites green, S5.2 +R8/R9 legs + residual restated
(E2a out, TOKREPEAT/R12B in), S5.3 +SHAPE-R12 (R12 partial),
S5.4 E2a-remainder-CLOSED + ceiling-34/36 + 7-vs-8-reconciled,
S5.5 +TOKREPEAT-OPEN, S5.6 sliver-tail-CLOSED + LIT2-out, S5.7
U10-CNT-2-cells + L0-exclusion-holds-u21, S5.8/S5.9 +u21-inherit/
PB-vindicated, S6.6/S7.3 +R12-live; §C unit 636/6->691/0 GREEN
+ COMP-R9 legs + R8 legs + R9-bundle; §D R3-STALE->R3-STALER;
§F 10 open held (G2-pins + slivers + TAIL13 + LIT2 out;
TOKREPEAT + R12B + 4th-mech-hunt + ceiling-note in; R7+ -> R9+
bundle).
Gate set unchanged (21); 4th-mech hunt tracked under G16 (+S3.3/
S4.3/S4.5), TOKREPEAT/R12B under G8/G12, R9-bundle under G5/G6/
G16/G17, ceiling-note under G8 (recorded, no gate), C-NEW1
spec-side (no gate). No new gates added. No commits.
Wall kept (read_file on allowed lanes only; R5/R7/COMP-R8
second-hand via triage9/verdict7, never opened; writes to the 3
allowed files only).
Refresh COMPLETE.
