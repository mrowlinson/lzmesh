# REFRESH8-NOTES.md — derivation refresh round9 checkpoint log

Task: refresh DERIVATION.md + PROMOTE-CHECKLIST.md with M27/M28 +
COMP-R11 + R5-battery + triage refresh11 + CLAIMS-R3 + verdict
refresh9 + re-grade gates (G2?).
Wall: read_file ONLY on allowed lanes. No .c contact. No commits.

## Flush 1 (reads complete)
- tmp/derivation/DERIVATION.md + PROMOTE-CHECKLIST.md (base, M26
  era, 8/21 GREEN, G2 RED 761/3 on pins) + REFRESH7-NOTES.md
  (prior log)
- tmp/portrepo/DECISIONS.md M27 (round-15 enc-u24 U21-TOKREPEAT +
  enc-u26 E2c S5.4 take-gate: racer 09:20->09:31 sweep caught by
  unit 42/0->38/4 + E2c hunks reverted + re-greened + re-applied
  verbatim, final enc cmp-identical 3407 lines, dec untouched,
  zero logic edits; build zero-warning; unit direct 760/4 = 4
  m22-shaper E2c pins BY DESIGN; m25-shaper12 15/0 + veto 18/0
  re-pinned green mid-round = independent corroboration;
  selftest OK; smoke PASS; T5a 21/21 ident was 9/21, flips
  12/12 EXACT, frozen 9/9, e00 7/7, modes 0x48/0x08, siblings
  frozen; T5b 18/18 pins+legs ident 15/18, F5 x3 = E2b->E1
  move; T6 TOKREPEAT-CLOSED / E2c-LIVE at merge; u25
  reads-only; u6t/u6u zero-code no-dec-merge). M28 ABSENT
  (file ends at M27 line 845; u25 merge-pending per triage11
  second-hand — absent, not skipped)
- tmp/compverify/round11/COMP-VERIFY-R11.md (M27 DUT 1712c060,
  frozen bin, ALL probes vs freeze; PRE=R10-frozen for E2c):
  TOKREPEAT 40 cells — merge-7x3 21/21 ident (pins 21/21 incl
  corrected singleton3 32, modes 12/12, legs 21/21, END-exact,
  flips 12/12 sizedelta [0], frozen 9/9, 0 crash/nondet; e00
  7/7 + vetoes 6/6 RAW + extras 6/6 with E-long UNPROMPTED
  generalization ident 25B); E2c — witnesses 21/21 pins,
  flips 18/21 (F6 x3 kept by design), legs 21/21, identmatch
  21/21 (F5 x3 move); sweep 2132: 316->143, flips 173/173
  ident+legs = lane EXACT, VETOEXACT 173/173, band n24..32,
  rlastmax 9, kept min-rlast 10; bandext 116: flips 82 (39
  ident thru n37 + 43 F5-class moves), kept 24/24, legs
  82/82; knife-edge rlast 9/10 on 2248 cells, 0 violations;
  179 ROW-IDENTICAL (ident 166, self 130/130, legs 175/175);
  16/18 files row-identical (movers = exactly TOKREPEAT rows:
  SHAPE-R12 rerun 12 LEAD1 + E-long -> ident, 24 R10 HEX
  lines deleted; pinok 9/21 stale-R10-pin artifact); R12B/
  SHAPE-R/SUF/E2a/sliver8/e00ZA/EXP/M12 all row-identical;
  unit 760/4 = merge T4 EXACT; 0 crash/nondet. M27 CONFIRMED
- tmp/fullbattery/round5/DIVERGENCE-R5.md re-read (M22 DUT:
  ENC 18768 = E1 18189 + E2b 459 + E2c 120 + E2a 0,
  decode-0, Adv-4 s313 pending, COMP 38.7%) — ALREADY folded
  round8; carried here, no new battery file (R6 owed post-M27)
- tmp/triage/OPEN-FIXES.md refresh11 + REFRESH11-NOTES.md (8
  closes: M26 merge, u23 merge-PROVEN, M27 merge, u24
  compverify-PROVEN, u26 E2c LIVE+proven, U21-TOKREPEAT row,
  COMP-R11 leg, m25 pin re-green; + u25 LANDED E2b-term
  VERDICT merge-pending M28 + u6t/u6u zero-code Final hunt
  lane-less + R11 drift-confined; new: E2b->E1 moves row
  u25-owned, g2b reverse delta, u25 merge-watch M28 E2c
  re-proof, m22 4 E2c pins red, R11-bundle rollover,
  #53/#58 STANDS; open 18 was 19, 3 P1 lane-less; COMP-R10
  NOT folded there — already direct here round8) +
  CLAIMS-R3-NOTES.md re-read (40/17/11/7, no change; u23/u24/
  u26 postdate R3, graded direct; #62 -> merge-closed/
  compverify-proven)
- tmp/verdict/VERDICT-DRAFT.md + REFRESH9-NOTES.md (verdict
  refresh9: NO-GO/NO-GO, ~92% decoder ~98% encoder ~84%,
  8/21 GREEN held, G2 RED-ON-PINS 760/4; folds M26/M27
  merge-proofs + COMP-R10 + APIFUZZ-R4 + triage10 + MAILBOX-10
  + CLAIMS-R3; predates COMP-R11, M28, R9, R6, PERF-R4)

Key sequencing notes:
- COMP-R11 DUT = M27 (enc u24/u26 material, dec == M24 —
  u6t/u6u zero-code). R11 unit 760/4 = merge T4 EXACT
  (only red = 4 by-design E2c pins; m25 pins re-greened).
- M28 ABSENT in DECISIONS.md (ends M27). u25 E2b-term
  VERDICT second-hand via triage11 gaplog headers only
  (E2b-TERM LIVE, n39 35B pin, removes u26 veto ->
  M28 E2c re-proof owed, not a hold). Gaps U25-OVH/
  U25-LENORD/U25-HUF second-hand.
- BAT-R5 carried (folded round8); R5 counts are M22-DUT
  ceilings, doubly staler for u21/u22/u23/u24/u26. R6 owed
  post-M27 (E1 drop + E2b census + E2c-120 ident count + F5/
  g2b growth + s313 + E2a hold).
- Verdict9 "COMP-R11 owed / R11 re-proof owed" notes
  SUPERSEDED here (R11 ran, graded direct; TOKREPEAT
  compverify-PROVEN 21/21; E2c proven on 2248 sweep cells).
- Verdict9 "~92% / 8/21 / G2 pins" HELD (no upgrade: u25
  unmerged, R6/R9/R4 unrun, pins red, s313 pending).
- #53/#58 forged-vector tension STANDS (COMP-R11 also no
  wrap rerun; credit ONLY M23 T6 7/7 merge-proof).
- No FUZZDEC-R9, fullbattery-R6, PERFMUST-R4, M28 in lane
  (all owed). PERFMUST-R3 now stalest-6 (M21 DUT, 6 merges
  behind).

Next: DERIVATION.md update.

## Flush 2 (DERIVATION.md updated in place)
- Header: round9 refresh line + M27/M28-absent/COMP-R11/TRI-11/
  CLM-R3-held/VERD-9 shorthand; base verdicts updated (triage
  refresh11 closes, M27 gates, VERDICT refresh9 ~92% predates
  R11).
- S3.1 +COMP-R11 legs (179 ROW-IDENTICAL + 16/18 files,
  movers = TOKREPEAT rows only; R12B rerun = u23 disjoint
  from u19/u21 fixes); S3.3 R11 no-wrap-rerun + tension
  #53/#58 + hunt LANE-LESS + R11 283 re-frozen; S3.12 N35
  holds R11; S3.13 +TOKREPEAT 21/21 + E-long + E2c 173/173 +
  bandext 82 + 16/18 zero drift, residual restated (U21 out,
  U23-watch + moves in); S4.2 m12proof R11 + e2a/sliver8
  reruns + BAT doubly stale; S4.3 u6r + R11 no-rerun tension;
  S4.4 R11 no-rerun; S4.5 +R11 283 frozen no-dec-merge M27.
- S5.1 +R11 0-nondet + M27 suites + PERF-R3 stalest-6; S5.2
  +R11 legs + residual restated (TOKREPEAT-U21 + E2c-floor +
  G8-superset out; E2b->E1-moves + u25 in); S5.3
  +TOKREPEAT-U21 CLOSED-MERGED+PROVEN + E2c-veto
  LIVE-MERGED+PROVEN + u25 second-hand pending; S5.4 E2c
  take-gate + u25-removes-veto (M28 re-proof); S5.5
  TOKREPEAT-U21 CLOSED, U23-watch stays; S5.7 u25 n39-class
  second-hand + R11 e00 legs; S5.8 F5-none + HB inherit
  u24/u26 (no finder assumption) + U25-gaps/rem<9/moves
  sub-gaps; S5.9 PB vindicated + u24/u26 + G8-veto-gated +
  E2b->E1-moves S5.9.a; S6.6 +R11 e09 legs; S7.3 +u24/u26
  live + doubly-stale remainder; MINORs re-verified R11/M27.
- §C: smoke M27 PASS, unit 760/4 (G2 RED, m25 re-greened),
  COMP-R11 legs, BAT-R5 doubly stale, R11-bundle (R9/R6/
  PERF-R4/u25/COMP-R12 pending, R11 done), DUT notes (R11
  M27 enc, PERF-R3 stalest-6).
- §D: R3 now STALEST-6 by M27 (6 merges behind, u24/u26
  unmeasured, R4 owed post-all). §E: unchanged.
- §F: mapped +M27/R11/triage11/CLM-held/verdict9 (M28
  absent, u25 second-hand); OPENs +E2b->E1-moves/u25-term/
  rem<9-analogs/U25-gaps/E2c-LIVE, -TOKREPEAT-U21/-E2c-floor/
  -G8-superset; round9 closed-list (TOKREPEAT-U21/E2c-veto/
  m25-pins/triage11/u25-landed/CLM-held/verdict9); blockers
  10 held (composition rotated: m25-pins + TOKREPEAT-refined
  + E2c-floor + G8-superset out; m22-pins + u25 + moves +
  lane-less + R11-bundle in); chain holds (1 MISSING limb
  narrowed +TOKREPEAT-U21 +E2c-gate; E2c LIVE+proven).

Next: PROMOTE-CHECKLIST.md re-grade.

## Flush 3 (PROMOTE-CHECKLIST.md re-graded — DONE)
Grades (GREEN 8/21 HELD — was 8/21; G2 stays RED on pins):
- GREEN held: G1 (M27 zero-warn, racer revert+reapply verbatim),
  G3, G4 (smoke PASS 1232/0 M10-M27; corpus lacks TOKREPEAT/E2c
  flippers + SUF/R12/R12B/sliver flippers + 62881 cells + E1/E2b/
  E2c textures), G7 (held: M27 no-dec-merge, R11 283 frozen;
  s313 + spec answers ride G6/G16), G9 (E-B3 re-verified
  R11/M27, E-B7/E-B4 proofs owed, E-B5 interim + U23-watch/
  U25-orders/moves/g2b; U21-TOKREPEAT out), G10 (revert holds
  M15-M27), G13 (MTF holds; V1/V2 M16-M27, N35 pins R11
  verbatim, mtf green M27), G15 (D-B7 holds; m12proof identical
  R9/R10/R11; boundary probe owed #14; C-NEW2 rides G6).
- G2 stays RED (test-lane owned): M27 760/4 direct (4 m22-shaper
  E2c pins BY DESIGN, oracle-REFUTED u19-COMP bytes, M27 T5b +
  R11 §3 prove oracle-identical RAW; `make unit` exits 2 at
  m22-shaper under set -e) = R11 760/4 EXACT. M26's 3 veto pins
  re-pinned green mid-M27 (m25-shaper12 15/0 + veto 18/0,
  independent corroboration). Path M25 691/0 -> M26 721/3 ->
  R10 761/3 -> M27 760/4 -> R11 760/4.
- RED partial: G5 (still TWO files R4+R5, FAIL-ENC, single builds
  each; R5 M22-DUT doubly stale for u21/u22/u23/u24/u26; R6 owed
  post-M27 with E2c-120 count + F5/g2b growth), G6
  (decode-green++++++: R11 16/18 row-identical + TOKREPEAT/E-long
  + E2c/bandext + R10 legs carried + BAT-R5 decode-0 + hunt
  lane-less + M27 no-dec-merge; pads/wrap/K28/C14-C16 + ZA-415 +
  REV-e00-8 + s313-reprobe + row-level + C-NEW1 + spec answers
  open), G8 (runs + periodic + LONG + SUF + SHAPE-R 42/42 +
  E2a DOUBLE-CLOSED + SHAPE-R12 21/21 + LIT2 6/6 + SHAPE-R12B
  21/21 + LIT3 15/15 + LEAD11 6/6 + TOKREPEAT-U21 21/21
  compverify-PROVEN + E2c-veto LIVE+PROVEN 173/173 + M12-sched
  ident CLOSED; E1-remainder + R12C/D + trailing + U23-watch +
  g2b + E2b->E1-moves + E2b/u25 + U10-CNT + seq/text + style
  deltas open), G16 (narrow: R8 SPLIT + hunt lane-less + u6t/u6u
  second-hand + M27 no-dec-merge + R11 0-crash; spec answers +
  s313-reprobe + FUZZDEC-R9 + wrap-rerun + reruns owed; #53/#58
  STANDS; CLM-R3 #58/#59/#60 carried, #62 closed direct).
- RED: G11 (R-002; F5-none inherited by u23, u24/u26 no finder
  assumption), G12 (Q26; +U25-gaps/E2b->E1-moves/rem<9/u25-watch,
  +E2c-live, -TOKREPEAT-U21, -G8-superset), G14 (R-130), G17
  (PERF-R3 now STALEST-6 M21-DUT 6 merges behind; (a) u19-u26
  unmeasured; O5 open, PM STATIC, zeros-enc watch, R4 owed
  post-M27), G18 (no asserts), G19 (re-audit owed incl u24/u26
  + M27 racer notes; R4-R8 ~1.14M + BAT-R4/R5 + R10/R11 clean
  interim), G20 (memo only), G21 (round9 done in tmp/; README
  stale, shells, DOCS batch grows, E-B11 unratified).
Coverage delta: §A S3.1/S3.13 +COMP-R11 legs (179 ROW-IDENTICAL,
tokrepeat 21/21 + E-long, E2c 173/173 + bandext 82, 16/18
row-identical, BAT doubly stale), S3.3 hunt LANE-LESS + R11
283 re-frozen + tension #53/#58, S3.12 N35 holds R11, S4.2
m12proof + e2a/sliver8 R11 reruns, S4.3/S4.4 R11 no-rerun
tension, S4.5 +R11-frozen; §B S5.1 +R11 0-nondet + M27
suites + PERF-R3 stalest-6, S5.2 +R11 legs + residual
restated (TOKREPEAT-U21/E2c-floor/G8-superset out; moves/u25
in), S5.3 +TOKREPEAT-U21-CLOSED +E2c-veto-LIVE+PROVEN +u25
second-hand pending, S5.4 E2c-take-gate + u25-removes-veto
(M28 re-proof), S5.5 TOKREPEAT-U21-closed/U23-watch, S5.7
u25-n39-class second-hand, S5.8/S5.9 +u24/u26-inherit/PB-
vindicated/G8-veto-gated/moves-mapped, S6.6/S7.3 +R11-legs/
u24-u26-live/doubly-stale-remainder; §C unit 761/3->760/4
RED (m25 FIXED, m22 4-pin NEW) + smoke M27 + COMP-R11 legs
+ BAT-R5 doubly stale + R11-bundle; §D R3-STALEST->R3-
STALEST-6; §F 10 open held (m25-pins + TOKREPEAT-refined +
E2c-floor + G8-superset out; m22-pins + u25 + moves +
lane-less + R11-bundle in; R10+ -> R11+ bundle).
Gate set unchanged (21); M28 ABSENT (no gate, u25 pending —
absent, not skipped); spec-answers tracked under G16
(+S3.3/S4.3), s313 under G6/G16 (+S4.3/S4.4), u25/moves/
R12C/D/g2b/rem<9 under G8/G12, R11-bundle under
G5/G6/G16/G17, m22-pins under G2 (test-lane owned). No new
gates added. No commits.
Wall kept (read_file on allowed lanes only; R7/COMP-R8/u6t/
u6u/u25-gaplogs second-hand via triage11/verdict9/M27-text,
never opened; M28 absent in DECISIONS — recorded, not
chased; writes to the 3 allowed files only).
Refresh COMPLETE.
