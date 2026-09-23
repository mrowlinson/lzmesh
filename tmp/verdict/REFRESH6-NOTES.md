# REFRESH6-NOTES.md — verdict refresh6 checkpoint log

Task: refresh VERDICT-DRAFT.md with M22/M23 + COMP-R7 + FUZZDEC-R7 +
APPENDIX-G + triage7 + re-grade gates + percent + done-def.
Wall: read_file ONLY on allowed lanes (verdict/portrepo-DECISIONS/
compverify-round7/fuzzdec-round7/triage/derivation/specfinal).
No .c contact. No commits.
Writes: ONLY tmp/verdict/VERDICT-DRAFT.md + this file.
Lane notes: NO M24 — DECISIONS.md ends at M23 close (absent, not
skipped); zero merge-pending. COMP-R7 + FUZZDEC-R7 read DIRECT.
Triage refresh7 "no R7 fuzzdec" is STALE — FUZZDEC-R7.md EXISTS at
verdict read time (M23 DUT, null-delta, #53 fuzz leg closed).

## Flush 1 (reads complete + header — task 1)

- DECISIONS M22 (round-10 enc-u19 + enc-u20): u19 selective 6-edit
  script first (u20 code present but not final — held per brief),
  then u20 FINAL mid-round -> wholesale cp, cmp identical (2660
  lines); full delta vs R9 = u19 + u20 hunks exactly, zero merge
  edits. Dec lane == port (u6p) so no dec merge; u6q gaplog reads-
  only. Gates: build zero-warning, unit 569/4 (4 = m19-m12 stale
  even-split pins asserting oracle-REFUTED bytes), selftest OK,
  smoke PASS 1232/0. SHAPE-R proof 52/52 (n24 12+12 COMP25B layout
  EXACT + byte-ident oracle; 4x8 n32 G8-superset flip while oracle
  stays RAW38). E2a proof o53 EXACT + o79 IDENT (U20-B1 CONFIRMED
  ds1=32768); slivers 16394-16397 + 49165 = TAIL13 policy delta,
  valid every leg both directions (port-dec-oracle-sliver exact).
- DECISIONS M23 (round-11 dec-u6r #53): wholesale cp (diff EXACTLY
  the 2 u6r hunks: match_len comment + wrapped||mc>MAX-2 FAIL arm)
  + 1 merge-lane comment fix (u6r-flagged stale "match clamps"
  line). u6q still reads-only -> no merge; enc == port -> no enc
  merge. #53 proof on port binary 7/7 ALL-PASS (P1 lit-refuse
  holds, P2/P4 now refuse, P2b/P6 accept exact, P5 roundtrip).
  Unit 636/6 = 4 pre-existing m12 stale + 2 m21-wrap P2/P4
  accept-pins flipped to refuse BY DESIGN (sizer=18 dec=0 both);
  16 other binaries green incl m22-e2a 27/0 + m22-shaper 42/0.
- COMP-VERIFY-R7 (M22-frozen DUT, pinned mid-run after 08:19
  sibling dec relink dc32d2bb -> 34960235; freeze sha256
  re-verified, shaper rerun byte-identical): SHAPE-R 42/42 COMP
  byte-identical ZERO style delta (2 fams, 7 patterns, 3 sels;
  sweep 96/96 ident; vetoes all agree-RAW ident; lane pin
  k2-12+12-e05 25B EXACT = Apple's own bytes; e00-Huffman + k>10
  gaps lane-predicted; 0 crash/nondet in 124 cells). E2a 29/36
  ident (o53 exact, U20-B1 confirmed 75B/79B ident, boundaries
  agree, L1/5/9 guards 6/6); TAIL13 FALSIFIED (oracle RAW
  tiny-tail split 9..12, 41-44B/67-70B windows; port absorbs
  tail<13, frames legal). 179-corpus 162->166 (EXACTLY 4 E2a rows
  flip, other 175 byte-identical); EXP 6 rows plen-only, all legs
  PASS; m12proof legs PASS (62881 now 79B ds0=16385); U15/N35/EXP
  pins hold. Shapesuf rerun BYTE-IDENTICAL file (R6 claims hold;
  txt 69-vs-72 = committed-filter artifact, no action). HEAD-vs-
  freeze sweep byte-identical (decode change zero valid-shape
  effect). Wrap probes NOT rerun (decode-owned; 79B 3-block
  offsets need lane update). Unit 638/4 (m12 stale only; +69 =
  m22 suites exact). e2a.py blocks() mis-fire caveat (verdict
  rests on byte-identity + ds0 + frame hex).
- FUZZDEC-R7 (M23 DUT 34960235, oracle pinned R2->R7):
  PASS-WITH-KNOWN-REMAINDER null-delta. 107,520 mutants + 2,240
  valid (109,760 pairs, ~221k execs). Findings 425 -> 425
  IDENTICAL SET (added 0 removed 0; both-ok 27,785 + both-refused
  81,550 exact standstill). TRUNC stays GONE, expansion stays
  GONE, valid-DIFF 0, 0 crash/timeout/nondet. e00 REV-8 NOT
  closed (match-wrap hypothesis FALSIFIED — with M21 lit
  exclusion the wrap family is FULLY excluded); ZA-417 NOT closed
  (set-identical R4->R5->R6->R7). #53 fuzz leg: 0 flips + 0 new
  rows MET EXACTLY (arm silent on this family = no-regress leg).
  Repros R7R1/R7R2 == R6R1/R6R2 bytes. Forged-vector leg belongs
  to comp-verify (M23 T6 7/7 pre-covers).
- OPEN-FIXES refresh7: 7 closed (M22-merge, M23-merge, u19 SHAPE-R
  PROVEN, u20 E2a-schedule PROVEN, u6r match-FAIL MERGED, COMP-R7
  leg, APPENDIX-G docket) + R6 closures hold R7; 4 new rows
  (E2a-7/36, u21, test-pins, R-116) + R-R15 narrowing + C-NEW1
  docket + 2 carried notes (M12-tension vs 3-block, fullbattery
  staler). Open 18 (0 P0; 2 P1; encoder docket 6; 1 test-pins;
  0 merge-pending; 1 rerun bundle; models lump; batch-7).
- REFRESH7-NOTES: P1-mech TOP by elimination (divergence reversed,
  last decode axis = hunt + #53 row-level); encoder shrunk
  (u19/u20 proven); proof bundle third (test-pins cheapest close);
  12 reruns owed; staleness traps (R7 DUT = M22 not M23; +4 ident
  exactly E2a; 7-vs-8 sliver reconcile; shapesuf artifact; blocks()
  mis-fire; unit totals cohere; R4 ceilings; App-G confidence
  levels; M12 moved frames).
- PARITY-BRIDGE: re-read, no new revision — 0/288 explained
  per-fam, periodic line DONE, u19/u20 gates. Both lanes now
  merged+proven per its steer (u19 fires last, u20 split-only).
  u19 single-pass-after-fast-path gate targets the R3 §3.1 enc-2x
  overhead class (unmeasured until PERFMUST-R4).
- PROMOTE-CHECKLIST round5: 9/21 GREEN, unit 474/0 baseline —
  stale vs M22/M23 (G2 says exit 0, G16 says R7 owed, G17 says R4
  owed — verdict re-grades independently).
- APPENDIX-G-EDGE (docket CLOSED): R-C11-CLOSE binds C11 (caller-
  cap D-G1 NEW PROBABLE + cap-stop-first reaffirmed PROVEN;
  R4R1/R4R2/R4R3 pinned gate); R-R15-EDGE pins ds-only-cap512
  behavior (IMPL-DEVIATION fail-closed TOLERATED interim;
  normative cap-prefix, cap-stop PREEMPTS end-checks PROBABLE
  interim + §G-2 discriminating cell; mechanism OPEN); R-Q13-CELL
  keeps Q13 + prescribes dual-fault battery (R-116 executable;
  wrap shapes excluded until C-NEW1); C-NEW1 OPEN (interim
  FAIL-both matches u6r; CR-battery docket prescribed); C-NEW2
  WATCH (no action). D-G1..D-G4 coordinator-owned; SPECFINAL
  unedited.
- Header + OVERALL rewritten (decoder ~98% with row-level caveat,
  encoder ~76%, NO-GO general; unit RED pin-only flagged).

## Flush 2 (gate table — task 2)

Gate count 9/21 -> 8/21 hard-GREEN: G2 FLIPS RED (narrow, pin-only:
M23 636/6 = 4 m19-m12 stale even-split + 2 m21-wrap P2/P4 by-design
refuse-flips; reporters cohere 569+4/638+4/636+6; test-lane owned,
zero code risk — NOT a code regression). G1/G3/G4 hold via M23
(smoke PASS M10-M23; corpus gaps +k-run/sliver note). G7 holds
(+u6r merged, u6q reads-only/u6s absent, zero merge-pending).
G9/G10/G13/G15 hold (byte-freeze confirmed by R7 shapesuf
row-identical; mtf green at M23). Partials: G5 (still only R4
file, FAIL-ENC, staler build); G6 decode-green+++ WITH row-level
caveat (~88%: match LANDED 7/7 + R7 no-regress + HEAD-vs-freeze
identical + App-G rulings; open: #53 row-level + killers +
wrap-excluded P1 + M12-tension vs 3-block + R-R15/R-116 cells);
G8 (u19 PROVEN zero-delta 42/42 + u20 schedule PROVEN 29/36 +
u21 in-progress + TAIL13 falsified -> E2a-7/36; o79 IDENT kills
the 53-vs-79 style delta at E2a sizes; stale-high E1/E2a/E2b +
seq/text + U10-CNT + style deltas open; (a) still M21-DUT);
G16 narrow ~94% (R7 null-delta + wrap FULLY excluded + #53 fuzz
leg closed; row-level + reruns owed); G17 RED with R3 now STALE
vs M22/M23 (R4 owed; gaps persist); G18 (A1 x3); G11/G12
(+U19/U20 sub-gaps, R-015 narrowed PROBABLE, R-116 executable,
C-NEW1 docketed); G14/G19 (+u19/u20/u6r lanes, ~919k clean)/G20/
G21 RED; wall + iOS GO.

## Flush 3 (blockers + percent — task 3)

§2: 9-blocker list rebuilt (decoder P1 holds #1 by elimination —
reversed divergence + hunt + #53 row-level; encoder docket #2
shrunk; proof bundle #3 leads with test-pins cheapest close).
CLOSED preamble adds M22/M23 merges, u19-PROVEN, u20-schedule,
u6r-MERGED + #53-fuzz-leg, COMP-R7/FUZZDEC-R7/APPENDIX-G legs,
R6-closures-hold-R7, C11-binding. New rank: 1 decoder P1
(#53 row-level + hunt, no active lane writer), 2 encoder docket
(E1-remainder + E2a-7/36 + u21 + PARITY-BRIDGE steer), 3 proof
bundle (test-pins + fullbattery-R5 + #53 rerun + M12 re-probe +
PERFMUST-R4 + finals incl R-R15/R-116), 4 killers ((b) still
M21-DUT, COMP-R7 166/179 direct), 5 models (+U19/U20/R-015-mech/
R-116/C-NEW1, C11 closed), 6 G5+R-130, 7 perf (R3 STALE, R4 owed),
8 G19+minors (u21 joins at merge), 9 G20/G21+DOCS batch (+D-G1..D-G4).
§3: ~84% -> ~87% (decoder ~97%->~98% on match reversal, encoder
~70%->~76% on u19 zero-delta + u20 schedule, verification
~78%->~83% on COMP-R7 + FUZZDEC-R7 + APPENDIX-G, publish
~36%->~38%). Basis rebuilt: M22/M23 merges, R7 425->425 + wrap
fully excluded + #53 fuzz leg, COMP-R7 42/42 + 29/36 + 162->166
+ row-identical shapesuf + HEAD-vs-freeze, App-G rulings, u21
Task-1. Gate sanity 10/23 ≈ 43% lower bound -> ~87% weighted.
NOT-90% guard (E1 remainder, E2a-7/36, test-pins red,
fullbattery-R5 + PERFMUST-R4 unrun, G5, license all ~0%).

## Flush 4 (done-definition — task 4)

§4 rebuilt: boxes unchecked (re-verify on final tree), per-item (Now: …)
states. GREEN: G1/G3/G4 (M23 baselines), G7 (+u6r merged, row-level
rides G6/G16), G9, G10, G13 (+M23 mtf green), G15 (+audit #14).
RED NARROW: G2 pin-only (was GREEN — 6 pins), G16 ~94% (R7 leg
done, row-level + reruns owed). RED PARTIAL: G6 ~88% with row-level
caveat (was ~85% with match-divergence caveat), G8 (u19/u20 proven,
u21 + E2a-7/36 + E1-remainder open). RED: G5 (staler build), G11,
G12 (OPEN-guess narrowed: R-015 pinned PROBABLE, R-116 executable),
G14, G17 (R3 STALE vs M22/M23, R4 owed), G18 (A1 x3), G19
(+u19/u20/u6r, ~919k clean), G20, G21. Wall+iOS GO (no new runs).
Waiver log empty.

## Flush 5 (this file — DONE)

Refresh6 COMPLETE. Gates 9/21 -> 8/21 hard-GREEN (G2 pin-only flip;
no code regression). No commits. Wall kept (read_file on allowed
lanes only; COMP-R7 + FUZZDEC-R7 direct; writes to the 2 allowed
files). Net: ~84% -> ~87%.
Note on G2: the flip from GREEN to RED is a test-pin artifact, not
a code regression — all 6 FAILs assert oracle-REFUTED bytes (m12
even-split pins want 27/53 where Apple emits 79B 3-block; P2/P4
accept-pins assert the pre-u6r fail-open bytes COMP-R6 refuted
0/7). Merge correctly refused to revert oracle-confirmed bytes to
satisfy them. Close path: test-lane pin updates -> G2 GO.
Note on triage7 staleness: OPEN-FIXES refresh7 + REFRESH7-NOTES say
"no R7 fuzzdec" — FUZZDEC-R7.md EXISTS at verdict read time (M23
DUT, 425->425 null-delta, wrap FULLY excluded, #53 fuzz leg
closed-as-predicted). Verdict grades the fuzz axis from R7 direct,
not triage second-hand (same pattern as refresh5's u20-gaplog
note). Triage open-18 composition otherwise adopted verbatim.
Note on 7-vs-8: COMP-R7 describes 8 L0-run sliver window cells
(r1/r2 9..12) but its corpus non-ident counts 7/36 — triage does
not guess, verdict does not guess; fullbattery-R5 reconciles.
Note on "decode gates should close": decode EVIDENCE keeps growing
(R4 59,752 decode-0 + adv-0, R7 +0 rows, COMP-R7 179-corpus +4
ident / 175 frozen, HEAD-vs-freeze identical) and wrap is now
FULLY excluded for REV-8 — but #53 row-level (wrap-probe rerun +
oracle cross-legs) sits unrun in a decode round, P1-mech-hunt has
no active lane writer, and killer cells stay unproven. Close path:
test-pins -> #53 row-level -> killer proofs + P1-mech hunt +
R-R15/R-116 cells -> G6/G16 GO.
Triage 18-open reconciled: 0 P0, 2 P1 (REV-e00-8 + ZA-mut-417,
both R7-confirmed carried wrap-excluded) + encoder docket 6 +
test-pins + rerun bundle + models (+R-116, +C-NEW1, R-015
narrowed) + batch-7 carry as verdict blockers 1-9.
Top risks: test-pin re-green, #53 row-level rerun, E1-remainder +
E2a-7/36 census (fullbattery-R5), u21 shape landing, P1-mech hunt
(writer-less), seq/text general 0%, killers, models (+C-NEW1
docket), G5 two-build, PERFMUST-R4 (enc-2x check), re-audit,
license/docs. Live-misdecode class stays GONE on valid cells
(R4+R7 valid-DIFF 0); the fresh divergence is reversed and the
reversal is fail-closed.
