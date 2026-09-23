# REFRESH9-NOTES.md — derivation refresh round10 checkpoint log

Task: refresh DERIVATION.md + PROMOTE-CHECKLIST.md with M28/M29 +
COMP-R13 + COMP-R12-second-hand + triage refresh12 + CLAIMS-R3 +
verdict refresh10 + u27-headers + re-grade gates (G2?).
Wall: read_file ONLY on allowed lanes. No .c contact. No commits.

## Flush 1 (reads complete)
- tmp/derivation/DERIVATION.md + PROMOTE-CHECKLIST.md (base, M27
  era, 8/21 GREEN, G2 RED 760/4 on pins) + REFRESH8-NOTES.md
  (prior log)
- tmp/portrepo/DECISIONS.md M28 (round-16 u25 E2b SHAPE-R-TERM
  REFUSED on T5 111/9: merged wholesale 3834 lines zero edits ->
  n39 x3 COMP35 lane-layout-EXACT but SELF-refused x3 +
  ORACLE-REFUSED x3 + NONIDENT x3 vs oracle 32B COMP; sweep
  n19/27 agree, n39/107/307 refused both sides, oracle 3B
  tighter; E2c legs + freeze HELD; U25-OVH/LENORD REFUTED
  S5.9.a; T5b oracle-32B pin tag01 ds39 bo21 fo21 lit R=8
  zero-overhang tok07C0 len ONE 0x04 modes0 tokc2 lenc2 litc8
  distc0 + END full hex; T4 merged green-but-blind 789/0 no
  9B-blocked pin test-lane gap; REVERTED exact 4-hunk reverse +
  u26 veto restore 3407/127544 = M27 size behavior 21/21; T6
  re-gate build zero-warning + unit 810/0 GREEN 27 bin
  (m27-e2c-veto 21/0 landed mid-round) + selftest OK + smoke
  PASS + revert-check 21/21; dec untouched) + M29 (round-17
  enc-u28 E2b rework to 32B: lit ZERO overhang litc=j+R + tok
  C0 + len ONE R-3, 5 hunks, u27 racer 10:19:13+ landed after
  10:19:09 cp, residual EXACTLY u27 code, selective state
  u28-verbatim u27-excluded per M26 precedent, u27 NOT final;
  dec untouched; build zero-warning; unit direct 807/3 = 3
  m27-e2c-veto F5 pins BY DESIGN vs 32B-COMP fix; selftest OK;
  smoke PASS; T5 145/145 ALL-PASS x3 runs pin-ident + n39-layout
  32B EXACT + sweep + E2c + freeze; T6 E2b CLOSED
  oracle-identical; final enc 3826 lines zero merge edits)
- tmp/compverify/round13/COMP-VERIFY-R13.md (M29 DUT 36ab84f4,
  frozen bin, ALL probes vs freeze; PRE=R12-frozen for E2b):
  E2b 36 cells — merge-7x3 21/21 EXACTLY 3 flips F5-n39
  RAW45->COMP32 flipmatch 21/21 prebytes 18/18 non-F5 pins
  21/21 legs 21/21 ident 21/21; PIN P32-n39 x3 oracle 11/11
  AND port 11/11 AND full-hex ident all 3 sels
  (selector-independent); SWEEP e05 n19/27/39/107/307 post
  RAW25/RAW33/COMP32/COMP32/COMP36 = oracle EXACT ident 5/5;
  RSWEEP (32,3,R) 6/7 ident R9 trailing-12 fail-safe U25-HUF
  litc13>10 legs exact; R2 (32,R) 7/7 ident legs 7/7 term R-3
  generalizes (stronger than u28 self-decode-only); E2b-TERM
  CLOSED n39-class oracle-identical, E2b-459 resolved; 179
  ROW-IDENTICAL ident 166 self 130/130 legs 175/175; E2c
  witnesses diffrows EXACTLY 3 F5-e2bmove -> COMP32
  oracle-ident (stale R12 pins read 18/21); sweep 2132
  UNTOUCHED VETOEXACT 173/173; bandext 116 diffrows EXACTLY 40
  flip->kept-COMP oracle-identical flips 82->42 ident 39/42
  kept 64/64 + keptlegs 64/64 + 3 ODDFLIP HUF-boundary
  fail-safe UNCHANGED (badkept=40 stale E2c-model label);
  TOKREPEAT/R/R12/R12B/SUF/E2a/sliver8/e00ZA row-identical;
  20/24 row-identical 4 improved 0 regress (43 rows ALL
  improvements); unit 807/3 = merge T4 EXACT (26/27 bins
  identical, only m27-e2c-veto 21/0->18/3); 0 crash/nondet.
  M29 E2b-CLOSURE CONFIRMED
- tmp/triage/OPEN-FIXES.md refresh12 + REFRESH12-NOTES.md (4
  closes: M28 CLOSED-REFUSED, u25-35B REFUTED-CLOSED, COMP-R12
  leg M28-REFUSAL-CONFIRMED (DUT=M27 POST cmp-IDENTICAL R11
  frozen, revert 21/0-flip, OPIN 11/11 GENERALIZES, sweep 5/5,
  24/24 row-identical, 810/0 = M28 T6 EXACT), m22 4-pin
  CLOSED-FIXED (RAW pins + m27-e2c-veto 21/0 + m27-tokrepeat
  25/0, m22 42/0 GREEN, 810/0 FULLY GREEN second 0-FAIL); +
  u28 LANDED (32B VERDICT 78/78 real-decode, merge-pending
  M29) + u27 PROGRESSED (R12CD wiring hunks1-3, hunk4 owed) +
  u6v ABSENT ENOENT (hunt lane-less third round); new:
  u28-merge-watch (M29 E2c re-proof), n39-shape pins (test-lane,
  M28-T4 blind-gate, must land BEFORE M29), u27 R12CD wiring
  row, u25-35B staleness ban, R12-bundle rollover (R6 post-M27/
  M28-revert + u28/COMP-R13 + COMP-R10 fold still owed +
  FUZZDEC-R9 + wrap-probe + M12), #53/#58 STANDS (R12 also no
  wrap rerun), verdict10 folded (~93% basis, G2 now green);
  open 18 was 18, 3 P1 lane-less third round; COMP-R10 NOT
  folded there — already direct here round8)
- tmp/triage/CLAIMS-R3-NOTES.md re-read (40/17/11/7, no change;
  u28/u27 postdate R3, no R4 auditor, graded direct)
- tmp/verdict/VERDICT-DRAFT.md + REFRESH10-NOTES.md (verdict
  refresh10: NO-GO/NO-GO, ~93% decoder ~98% encoder ~85%,
  8/21 GREEN held, G2 RED-ON-PINS 760/4; folds M27 + R11 + R5
  re-read direct triply stale + triage11 + MAILBOX-11 + CLAIMS-R3
  + u25-VERDICT lane-side now REFUTED; predates M28/M29/R12/
  R13/R9/R6/PERF-R4; M28 ABSENT ENOENT there, not skipped)
- tmp/implenc/GAPLOG-u27.md headers-only (SHAPE-R12CD = R12C
  interior G>=3 + R12D lead L>=3 one mechanism lit esc3 +
  255-chain rest; Tasks 1+2a+2b flushed reads + shape plan +
  hunks1-3 decls/want/seam, terminator untouched u28-owned;
  hunk4 OWED compile pending VERDICT owed unmerged; U27-REM9
  native last-long r<10->0 inside layout; disjoint feat >=1
  wide gap; real-decoder plan mandatory; after u27 exact-end
  rep-chain closed except trailing-shorts + k>10/lit-HUF + e00
  + seq/text)

Key sequencing notes:
- M28 REFUSED (not merged): tree reverted M27-green 3407/127544
  behavior 21/21; T6 810/0 GREEN = R12 second-hand EXACT.
  U25-OVH/LENORD REFUTED S5.9.a at merge (hand-replay no
  substitute). 35B-ban: never cite 35B as oracle size (live
  oracle 32B every structural field except tok; R12 OPIN 11/11
  + generalizes run bytes).
- M29 MERGED u28 (E2b 32B rework, 5 hunks, 3826 lines, dec
  untouched, u27 racer excluded per M26 precedent). T5 145/145
  + R13 21-cell 3 flips + pin + sweep + R-sweeps = E2b CLOSED
  oracle-identical roundtrip. E2c re-proof DONE (M29 T5-D + R13
  sweep UNTOUCHED + keptlegs 64/64; veto fully live).
- COMP-R12 cited second-hand via triage12 ONLY (not in allow):
  M28-refused DUT=M27, POST cmp-IDENTICAL R11 frozen (stronger
  than M28 size+lines+behavior), 24/24 row-identical, M27
  CONFIRMED again, DUT=M27 baseline frozen for u28 re-proof.
- COMP-R13 DUT = M29 (enc u28 material, dec == M24 — no dec
  merge M26/M27/M28/M29). R13 unit 807/3 = merge T4 EXACT
  (only red = 3 by-design F5 pins; m22 FIXED).
- BAT-R5 carried (folded round8); R5 counts are M22-DUT
  ceilings, triply staler for u21/u22/u23/u24/u26/u28. R6 owed
  post-M29 (E1 drop + E2b-459 resolved count + E2c-120 ident
  count + g2b growth (F5 moves now identities) + s313 + E2a
  hold). Baseline must re-freeze per R13 (E2b/bandext ident
  moved).
- Verdict10 "M28 owed / R12 owed" notes SUPERSEDED here (M28
  REFUSED + R12 second-hand + M29 merged + R13 ran, graded
  direct; E2b compverify-PROVEN; E2c re-proof DONE).
- Verdict10 "~93% / 8/21 / G2 pins" basis HELD for gates (8/21
  HELD here; percent lane-owned by verdict, not re-derived).
- #53/#58 forged-vector tension STANDS third round (COMP-R12
  second-hand + COMP-R13 also no wrap rerun; credit ONLY M23
  T6 7/7 merge-proof; u6v ABSENT).
- No FUZZDEC-R9, fullbattery-R6, PERFMUST-R4, COMP-R14 in lane
  (all owed). PERFMUST-R3 now stalest-7 (M21 DUT, 7 merges
  behind).
- u27 wiring IN-PROGRESS headers-only (hunks1-3, hunk4 owed,
  unmerged, terminator untouched). NOT merged at M29 (racer
  excluded, residual EXACTLY u27 code).

Next: DERIVATION.md update.

## Flush 2 (DERIVATION.md updated in place)
- Header: round10 refresh line + M28/M29/COMP-R13/COMP-R12-
  second-hand/TRI-12/CLM-R3-held/VERD-10/u27 shorthand; base
  verdicts updated (triage refresh12 closes, M28 REFUSED + M29
  merged gates, VERDICT refresh10 ~93% predates M28/M29/R12/R13).
- S3.1 +COMP-R12 second-hand 24/24 + COMP-R13 legs (179
  ROW-IDENTICAL + 20/24 files, 4 diffs = E2c 3 + bandext 40
  ALL improvements, 0 regress); S3.3 R12/R13 no-wrap-rerun +
  tension #53/#58 third round + hunt LANE-LESS third round +
  u6v ABSENT + R12/R13 283 re-frozen; S3.12 N35 holds R12/R13;
  S3.13 +COMP-R12 second-hand + COMP-R13 E2b-CLOSED (21-cell 3
  flips + pin 11/11 x3 + sweep 5/5 + R-sweeps 13/14 + E2c 3 +
  bandext 40 + keptlegs 64/64 + 20/24) + BAT triply stale +
  baseline re-freeze, residual restated (E2b-TERM + moves +
  OVH/LENORD out; U25-HUF + j==0 + u27-wiring in); S4.2 m12proof
  R12/R13 + e2a/sliver8 reruns + BAT triply stale; S4.3 u6r +
  R12/R13 no-rerun tension third round + u6v ABSENT; S4.4
  R12/R13 no-rerun; S4.5 +R12/R13 283 frozen no-dec-merge M28/M29.
- S5.1 +R13 0-nondet + M28/M29 suites + PERF-R3 stalest-7; S5.2
  +R12 second-hand + R13 legs + residual restated (E2b-TERM +
  moves + OVH/LENORD out; E2b-HUF + j==0 + u27-wiring + n39-pins
  in; BAT triply stale + re-freeze); S5.3 u25 REFUTED-CLOSED +
  35B-ban + E2b-TERM CLOSED-MERGED+PROVEN + u27 IN-PROGRESS
  headers-only; S5.4 u25-removed + u28-keeps + E2c re-proof DONE
  M29/R13; S5.5 TOKREPEAT 40 rerun ROW-IDENTICAL R13,
  U23-watch carried; S5.7 u25-35B REFUTED + u28 n39-class CLOSED
  + u27 excludes L0; S5.8 F5-none + HB inherit u28 (no finder
  assumption) + u27 per plan + U25-HUF/j==0/U27-REM9/u27-wiring
  sub-gaps (OVH/LENORD refuted, moves now identities out); S5.9
  PB vindicated + u28 + u25-refuted + moves now IDENTITIES +
  BAT triply stale + re-freeze; S6.6 +R13 E2b x e09 legs
  (selector-independent); S7.3 +u28 live + E2c re-proof DONE +
  u27-wiring + E2b-HUF/j==0 + triply-stale remainder + re-freeze;
  MINORs re-verified R13/M28/M29.
- §C: smoke M29 PASS, unit 810/0 GREEN M28 + 807/3 M29 (G2 RED,
  m22 FIXED, m27 F5 3-pin NEW), COMP-R12 second-hand + COMP-R13
  legs, BAT-R5 triply stale + re-freeze, R13-bundle (R9/R6/
  PERF-R4/u27/COMP-R14 pending, R12/R13 done), DUT notes (R12
  M27 second-hand, R13 M29 enc, PERF-R3 stalest-7).
- §D: R3 now STALEST-7 by M29 (u28 unmeasured, R4 owed post-all).
  §E: unchanged.
- §F: mapped +M28/M29/R13/R12-second-hand/triage12/CLM-held/
  verdict10/u27-headers; OPENs +E2b-HUF/j==0/U27-REM9/u27-wiring,
  -E2b-take-459/-U25-OVH/LENORD/-E2b->E1-moves (now identities);
  round10 closed-list (E2b-TERM/u25-REFUTED/E2c-re-proof-DONE/
  m22-pins/R12-second-hand/triage12/u28-landed/u27-progressed/
  u6v-absent/CLM-held/verdict10); blockers 10 held (composition
  rotated: E2b-TERM + moves + OVH/LENORD + m22-pins out; m27-F5-
  pins + u27-wiring + HUF/j==0 + n39-pins in; R11+ -> R13+
  bundle); chain holds (1 MISSING limb narrowed +E2b-term; E2b
  CLOSED, E2c re-proof DONE).

Next: PROMOTE-CHECKLIST.md re-grade.

## Flush 3 (PROMOTE-CHECKLIST.md re-graded — DONE)
Grades (GREEN 8/21 HELD — was 8/21; G2 stays RED on pins via
GREEN intermediate):
- GREEN held: G1 (M29 zero-warn, u27 racer excluded verbatim),
  G3, G4 (smoke PASS 1232/0 M10-M29; corpus lacks E2b-term
  flippers + SUF/R12/R12B/sliver/TOKREPEAT/E2c flippers + 62881
  cells + E1/E2b/E2c textures), G7 (held: M28/M29 no-dec-merge,
  R12 second-hand 24/24 + R13 283 frozen; u6v ABSENT; s313 +
  spec answers ride G6/G16), G9 (E-B3 re-verified R13/M28/M29,
  E-B7/E-B4 proofs owed, E-B5 interim + U25-HUF-j==0/U27-REM9/
  g2b; U21-TOKREPEAT + E2b-TERM out, OVH/LENORD refuted, moves
  now identities out), G10 (revert holds M15-M29), G13 (MTF
  holds; V1/V2 M16-M29, N35 pins R13 verbatim, mtf green M29
  26/27), G15 (D-B7 holds; m12proof identical R9/R10/R11/R12/
  R13; boundary probe owed #14; C-NEW2 rides G6).
- G2 stays RED (test-lane owned, via GREEN intermediate): M29
  807/3 direct (3 m27-e2c-veto F5 pins BY DESIGN, M27-true
  45/RAW or 35/COMP vs 32B-COMP fix; M29 T5 + R13 §2 prove
  oracle-identical 32B COMP; `make unit` exits 2 at m27-e2c-veto
  under set -e) = R13 807/3 EXACT (26/27 bins identical). M28
  intermediate 810/0 GREEN (m22 42/0 FIXED + m27-e2c-veto 21/0
  + m27-tokrepeat 25/0) = R12 second-hand EXACT. Test-lane ask:
  repin F5 to 32/COMP (+ n39-shape pins now pin-able 32B). Path
  M25 691/0 -> M26 721/3 -> R10 761/3 -> M27 760/4 -> R11 760/4
  -> M28 810/0 GREEN -> R12 810/0 -> M29 807/3 -> R13 807/3.
- RED partial: G5 (still TWO files R4+R5, FAIL-ENC, single builds
  each; R5 M22-DUT triply stale for u21/u22/u23/u24/u26/u28,
  baseline must re-freeze; R6 owed post-M29 with E2b-459
  resolved + E2c-120 count + g2b growth), G6 (decode-green++++++:
  R13 20/24 + E2b/pin/sweep/R-sweeps + E2c/bandext/keptlegs +
  R12 second-hand 24/24 + R10/R11 legs carried + BAT-R5 decode-0
  + hunt lane-less third round + M28/M29 no-dec-merge;
  pads/wrap/K28/C14-C16 + ZA-415 + REV-e00-8 + s313-reprobe +
  row-level + C-NEW1 + spec answers + n39-pins open), G8 (runs +
  periodic + LONG + SUF + SHAPE-R 42/42 + E2a DOUBLE-CLOSED +
  SHAPE-R12 21/21 + LIT2 6/6 + SHAPE-R12B 21/21 + LIT3 15/15 +
  LEAD11 6/6 + TOKREPEAT-U21 21/21 compverify-PROVEN + E2c-veto
  LIVE+PROVEN + re-proof DONE + E2b-TERM CLOSED-MERGED+PROVEN
  21-cell 3 flips + pin + sweep + R-sweeps + bandext 40 +
  keptlegs 64/64 + M12-sched ident CLOSED + u27-wiring
  IN-PROGRESS headers-only; E1-remainder + R12C/D-wiring +
  E2b-HUF/j==0 + U10-CNT + seq/text + style deltas + n39-pins
  open), G16 (narrow: R8 SPLIT + hunt lane-less third round +
  u6v ABSENT + u6t/u6u second-hand + M28/M29 no-dec-merge + R12
  second-hand + R13 0-crash; spec answers + s313-reprobe +
  FUZZDEC-R9 + wrap-rerun + reruns + n39-pins owed; #53/#58
  STANDS third round; CLM-R3 #58/#59/#60 carried).
- RED: G11 (R-002; F5-none inherited by u23/u28-term-only, u27
  per plan headers-only), G12 (Q26; +U25-HUF/j==0/U27-REM9/u27-
  wiring/u27-disjointness, +E2c-re-proof-DONE, -E2b->E1-moves
  now identities, -U25-OVH/LENORD refuted, -u25-merge-watch done,
  +E2b-TERM CLOSED), G14 (R-130), G17 (PERF-R3 now STALEST-7
  M21-DUT 7 merges behind; (a) u19-u28 unmeasured; O5 open, PM
  STATIC, zeros-enc watch, R4 owed post-M29), G18 (no asserts),
  G19 (re-audit owed incl u28 + M28-refused + M29-racer + u6v
  note + u27 at merge; R4-R8 ~1.14M + BAT-R4/R5 + R10/R11/R13 +
  R12 second-hand clean interim), G20 (memo only), G21 (round10
  done in tmp/; README stale, shells, DOCS batch grows, E-B11
  unratified).
Coverage delta: §A S3.1/S3.13 +COMP-R12 second-hand + COMP-R13
legs (179 ROW-IDENTICAL, E2b 21-cell 3 flips + pin 11/11 x3 +
sweep 5/5 + R-sweeps 13/14 + E2c 3 + bandext 40 + keptlegs
64/64, 20/24 row-identical 4 improved 0 regress, BAT triply
stale + re-freeze), S3.3 hunt LANE-LESS third round + u6v ABSENT
+ R12/R13 283 re-frozen + tension #53/#58 third round, S3.12 N35
holds R12/R13, S4.2 m12proof + e2a/sliver8 R12/R13 reruns, S4.3/
S4.4 R12/R13 no-rerun tension third round, S4.5 +R12/R13-frozen;
§B S5.1 +R13 0-nondet + M28/M29 suites + PERF-R3 stalest-7, S5.2
+R12/R13 legs + residual restated (E2b-TERM/moves/OVH-LENORD out;
E2b-HUF/j==0/u27-wiring/n39-pins in), S5.3 u25-REFUTED + 35B-ban
+E2b-TERM-CLOSED +u27-IN-PROGRESS, S5.4 E2c-re-proof-DONE (u28
keeps veto-removal), S5.5 TOKREPEAT-40 R13-row-identical/U23-watch,
S5.7 u25-REFUTED/u28-n39-CLOSED/u27-excludes-L0, S5.8/S5.9
+u28-inherit/u27-per-plan/PB-vindicated/moves-now-identities/
u25-refuted/G8-veto-gated, S6.6/S7.3 +R13-legs/u28-live/u27-wiring/
E2b-HUF/triply-stale-remainder + re-freeze; §C unit 760/4->810/0
GREEN->807/3 RED (m22 FIXED, m27 F5 3-pin NEW) + smoke M28/M29 +
COMP-R12 second-hand + COMP-R13 legs + BAT-R5 triply stale +
re-freeze + R13-bundle; §D R3-STALEST-6->R3-STALEST-7; §F 10 open
held (E2b-TERM + moves + OVH/LENORD + m22-pins out; m27-F5-pins +
u27-wiring + HUF/j==0 + n39-pins in; R11+ -> R13+ bundle).
Gate set unchanged (21); M28 REFUSED + M29 merged (no new gate —
u25 REFUTED, u28 CLOSED); spec-answers tracked under G16 (+S3.3/
S4.3), s313 under G6/G16 (+S4.3/S4.4), u27-wiring/U27-REM9/HUF/
j==0/g2b/rem<9 under G8/G12, R13-bundle under G5/G6/G16/G17,
m27-F5-pins + n39-pins under G2 (test-lane owned). No new gates
added. No commits.
Wall kept (read_file on allowed lanes only; R7/COMP-R8/COMP-R12/
u6t/u6u/u25/u28-gaplogs second-hand via triage12/verdict10/M28-text/
M29-text, never opened; u27 headers-only (Task 1+2a+2b, hunk4 owed
region not beyond); writes to the 3 allowed files only).
Refresh COMPLETE.
