# REFRESH8-NOTES.md — verdict refresh8 checkpoint log

Task: refresh VERDICT-DRAFT.md with R5-battery + M25 + COMP-R9 + FUZZDEC-R8
+ CLAIMS-R3 + u6t-negative + u23 + re-grade gates (G2 re-green?) + percent
+ done-def.
Wall: read_file ONLY on allowed lanes (verdict/fullbattery-round5/
compverify-round9/fuzzdec-round8/triage/derivation/portrepo-DECISIONS/
impldec-u6t-headers/implenc-u23-headers). GAPLOG-u6t/u23 headers-only per
brief (FLUSH headers + VERDICT headers; code sections unread). No .c
contact. No commits.
Writes: ONLY tmp/verdict/VERDICT-DRAFT.md + this file.
Lane notes: NO M26 — DECISIONS.md ends at M25 close (absent, not
skipped); merge-pending one (u23). FUZZDEC-R8 EXISTS (graded direct —
refresh7's ABSENT note SUPERSEDED). COMP-R9 EXISTS (graded direct —
refresh9's OWED note SUPERSEDED). Triage10 "u23 freeze+VERDICT owed" is
STALE — Task3 + VERDICT FLUSHED at verdict read time. Triage10 "u6t
FLUSH1" is STALE — u6t FINAL + SQ-u6t-1/2 at verdict read time.
CLAIMS-R3 "u23 no VERDICT" is STALE (same).

## Flush 1 (reads complete + header — task 1)

- DECISIONS M25 (round-13 enc-u21 SHAPE-R12): u21 VERDICT Final (83/83
  lane probe, C11 clean, disjoint from u19, U21-LIT2 oracle-decides;
  no dec merge — lane == port + 1 port-newer M23 comment, u6s
  planning-only, u6q already M24). Enc wholesale cp lane->port, cmp
  identical (3007 lines); delta exactly 8 u21 hunks; zero merge edits.
  Gates: build zero-warning, unit 691/0 GREEN (first 0-FAIL since M20;
  5 m22-e2a pins flipped test-lane-side + m24-e2a-tail 18/0 +
  m24-u6q-dec 19/0; 654+37=691 exact, byte-freeze holds), selftest OK,
  smoke PASS 1232/0 e05. Proofs transient: T5 21/21 (7 cells x e01/e05/
  e09 pre-RAW n+6 -> post COMP at lane sizes EXACT, SELF + ACCEPTS +
  p_dec_o; e00 RAW 7/7; u19 frozen 6/6; determinism 5/5; ident 9/21,
  12 lead1-family style deltas -> U21-TOKREPEAT) + T6 U21-LIT2
  CONFIRMED (6/6 accepts + 6/6 ident, no REFUTED record).
- DIVERGENCE-R5 (M22 DUT dc32d2bb; oracle stable + cache audit 112/112
  + 18768/18768 re-encode + per-cell sha -> VALID): 59752/59752 cells,
  ENC_DIFF 20607->18768 (-1839 net) = E1 20372->18189 (-2183 SHAPE-R/
  SUF conversions; R4 floor s03-n24 now PASSES via SHAPE-R, new floor
  s14-n24-runs-v1; e00 floor UNCHANGED s01-n43-zeros) + E2a 234->0
  CLOSED by u20 alone (all 579 p<o e01/e05/e09; o53/o79-vs-p27 absent;
  S5.4/S5.4c/S2.8/P-E2 satisfied) + E2b 1->459 (+458 SHAPE-R take-point:
  port bo=fo=16 vs oracle 24, firstdiff@5, both legs 459/459 exact,
  S5.7/S5.8 arbitration) + E2c 0->120 NEW (port COMP below TIER-1/TIER-2
  keep gates, firstdiff@0, both legs exact, S5.3 floor review,
  M22-T5-predicted G8-class). Decode full-tier ZERO holds (R4->R5, no
  DEC/DIFF/CROSS/NONDET; S5.1 holds). Adv 0->4 REGRESSION s313-maxlen
  (dec-s313-maxlen all sels, 27B mc+2-u32-wrap forge: port rc=0
  16777216B S2.7-min2 bytes vs oracle rc=10 refused; u6p-suspect; M22
  DUT predates M23 u6r — re-probe owed post-M23, pending neither way).
  COMP match 32.3%->38.7% (11784/30432). DUT=M22: u22/u6q/u21
  narrowings unmeasured (R6 re-census owed post-M25). Per-selector:
  e00 -234 (exactly E2a), e01/e05/e09 -535 each.
- COMP-VERIFY-R9 (M25 DUT 64325ad9, built 08:54; oracle pinned
  R3-R8-identical; frozen bin, ALL probes vs freeze; no source read,
  no commits, no make clean): SHAPE-R12 21/21 (COMP + SELF + ACCEPTS +
  p_dec_o + END-exact, 0 crash/nondet; size pins 18/21 — 3 singleton3
  misses = layout guess vs deleted transient probe, both sides 32B
  ident, not-port); U21-LIT2 independently CONFIRMED (6/6 accepts +
  6/6 ident on frozen binary); LEAD2 3/3 ident; LEAD1-family 12/21 =
  U21-TOKREPEAT REFINED (9x 1B-shorter fdiff=5 + 3x lead1solo SAME-size
  modes-only 0x40-vs-0x48 fdiff=13, G8-class, both legs exact); e00
  RAW 7/7; vetoes 6/6 RAW; extras legs 6/6. Zero drift: 14/14 rerun
  files ROW-IDENTICAL (179 + 124 + 175 + 36 + 8 + 283 + EXP + M12).
  Unit 691/0 re-confirmed (single log). Verdict: M25 CONFIRMED.
- FUZZDEC-R8 (M24 DUT beef761f; oracle pinned R2->R8 bit-identical;
  u6s/u21 planning-only zero code ignored; enc-u22 immaterial dec-only):
  PASS-WITH-KNOWN-REMAINDER (2-row delta). 107,520 mutants + 2,240 valid
  (109,760 pairs, ~221k execs). Findings 425->423 (added 0 rows);
  both-ok 27,785->27,787 (+2 flips) + both-refused 81,550 exact
  standstill; 0 crash/timeout/nondet/valid. REV 8/8 still REV
  (plen==raw, R8-port == R7-port) — 5B-overlong hypothesis FALSIFIED
  for carried rows; exclusion chain cap + wrap-lit/decode_len +
  wrap-match + overlong-5B ALL silent. ZA 417->415 (closes s06-n64 +
  s10-n63, both redrive both-ok-equal byte-exact) — slack arm
  BEHAVIORALLY CONFIRMED narrowly (2/417 ~0.5%, arm-direction
  elimination); remainder 415 non-slack (e00 288 / e01 49 / e05 44 /
  e09 34; 10/10 smallest ZA-CONFIRMED). Overlong arm SILENT (0 flips
  either way; live per M24 T6 P1 forged REFUSE). Repros R8R1==R7R1,
  R8R2==R7R2. TRUNC/REV-1024/lookalikes GONE; valid 2240/2240;
  expansion GONE; C11 holds. Lane: 4th-mech hunt + R9 rerun same pools.
- OPEN-FIXES refresh10: 6 closes (R5 FOLDED, COMP-R9 leg, M25 census,
  u21 compverify-PROVEN, E2a DOUBLE-CLOSED, CLAIMS-R3 integrated) +
  u23 PROGRESSED + u6t LANDED reads-only + R8-holds-R9. New: E2b-459 +
  E2c-120 + Adv-s313-4 pending-reprobe + TOKREPEAT refinement + R10
  rollover (FUZZDEC-R9 + fullbattery-R6 owed post-M25; u23 COMP-R10
  queued; wrap-probe + M12 carried) + #53/#58 tension STANDS (COMP-R9
  also no wrap rerun; credit M23 T6 only; #58 LANE-ONLY). Open 19
  (0 P0; 3 P1 incl s313-pending; encoder docket 7; 0 test-pins;
  1 merge-pending u23; 1 rerun bundle R10; models lump; batch-7).
  Claim table adopted (E1 18,189 OPEN, E2a DOUBLE-CLOSED, E2b/E2c
  OPEN, s313 pending-reprobe, u21 compverify-PROVEN, pins FIXED,
  TOKREPEAT refined OPEN, u23 merge-pending, u6t TOP).
- REFRESH9-NOTES: M25 + FUZZDEC-R8 + COMP-R8 folded (7 closes); u23/u6t
  gaplogs ABSENT at its read time (both SUPERSEDED — gaplogs exist,
  graded direct here); "COMP-R9 owed" SUPERSEDED (R9 ran); G2 pin-churn
  now CLOSED-FIXED 691/0; DUT traps (R8-DUT M24, COMP-R8-DUT M24, R4-DUT
  M16) carried + R5-DUT M22 added.
- CLAIMS-R3-NOTES (M22-M25 + R8/COMP-R8/COMP-R9): UPGRADE #56 u19 +
  #57a u20-sched to PROVEN; SPLIT #57 (57a PROVEN + 57b CONTRA[resolved]
  TAIL13); NEW PROVEN #59 u6q-slack + #61 u21+LIT2 + #63 u22-slivers;
  NEW LANE-ONLY #58 u6r + #62 TOKREPEAT; NEW CONTRA[open] #60
  overlong-carried-REV; HOLD #19b/#38/#39/#47/#52/#53/#17b. Counts
  40/17/11(7res,4open: #39 #17b #53 #60)/7. Triage audit: refresh9's
  7 closes CORRECT + #53-STANDS correct; 2 STALE (u23-absent, COMP-R9-
  owed — both folded HERE); TOKREPEAT refinement adopted. Re-verify
  priority adopted into proof bundle (item 11 = this refresh10 fold).
- PROMOTE-CHECKLIST round7: 9/21 GREEN (G2 re-greened 691/0, R9
  re-verifies); G5 RED (BAT-R4 only, R5 owed per its text — stale,
  R5 ran, verdict grades R5 direct); G6 RED partial decode-green++++
  (R5/R6/R7 second-hand + R8 direct); G8 RED partial (+u21 PROVEN,
  remainder E1/TOKREPEAT/U10-CNT/seq-text); G16 RED narrow (R8 SPLIT,
  4th-mech + row-level owed); G17 R3 STALER; G19 +u21; G21 batch grows.
- GAPLOG-u6t headers (FLUSH1-4 + file tail): Docket R8 P1 remainder
  (REV-8 + ZA-415, exclusion chain + C21). FLUSH1 reads done (R8 +
  dec.c 1515 lines + v2 S1-S7 + appendices + AMENDLOG + AUDIT + h +
  M1-M25 + u6* gaplogs; v2 map ALL MAJORs closed, code enforces every
  MUST-reject, extra arms fuzz-neutral battery-held). FLUSH2 e00
  4th-mech: NO v2 MECHANISM (all MUST-reject gates enumerated +
  enforced; G-u6h-DUP Huffman-only DIFF-shaped; C21 never tc1) — NO
  IMPLEMENT, SPEC-QUERY SQ-u6t-1 filed (R8R1-family CR battery;
  v2-unlisted L0 exactness rule or misimplemented gate?). FLUSH3 ZA
  bulk: slack COMPLETE for its class, remainder non-slack (R8 2/417);
  prime suspect S3.3.d index-check-when-unused BUT v2 mandates it —
  NO IMPLEMENT, SPEC-QUERY SQ-u6t-2 filed (skip-vs-validate cell +
  R-018/R-010/R-119 sweep). FLUSH4 FINAL: zero code delta (no-regress
  BY CONSTRUCTION), arms re-verified by re-read, in-lane proofs cited
  (u6q 5/5, u6r 8/8, u6k 7/7, u6l 5/5, u6h 25/25, u6i V1/V2),
  Task5 compile cc -std=c11 -Wall -Wextra OK zero warnings. Negative
  result + 2 spec-queries; never-guess rule held.
- GAPLOG-u23 headers (Tasks 1/2a/2b/2c/5/4/3 + VERDICT): Task1 reads
  done (R4 E1 + bridge + refresh8 + u19/u21/u22 + v2 S5/S3/S4 + u12
  first-token lit esc3; SHAPE-R12B PICKED: >=1 interior G==2 gap [r2]/
  [r1,r1] + u21-style shorts + lead L<=2 incl adjacent [1,1] + last
  long, non-first lit3+extra0 S4.3-pinned, disjoint u19/u21). Task2a
  plan + 2b hunks1-3 seam wiring (decls + want arm u21->u23 + seam
  route, prior bytes verbatim) + 2c hunk4 ~300-line section FLUSHED.
  Task5 compile-check PASS zero warnings. Task4 flips FLUSHED: 88
  checks 0 fails (6 E1-trigger golden families e01/e05/e09-ident, e00
  RAW; vetoes trailing/G3/L3/TIER-2/C6/lit-HUF; disjointness PROVEN
  u23/u21/u19; C7 caveat same-reading coherence, merge COMP-VERIFY
  decides; lit3 leg risk point). Task3 freeze FLUSHED: 52 checks 0
  fails (u9-u22 funcs untouched, bytes ident incl u19 n24 + u21 n25 +
  L0 79B/53B/41B). VERDICT: SHAPE-R12B LIVE (88/88 + 52/52, C11
  clean, no commits); gaps U23-R12C/D + trailing + U21-LIT2-inherit +
  k>10/HUF + e00-E1 + seq/text + U19-REP1/L9S/L1VIS/R-002 + PMAX;
  byte-identity NOT claimed (S5.9.a). Merge-pending M26.
- Header + OVERALL rewritten (decoder ~98% HOLD with u6t-queries +
  s313 caveats, encoder ~81%, G2 RE-GREENED flagged, NO-GO general).

## Flush 2 (gate table — task 2)

Gate count UP 8->9/21 hard-GREEN: G2 re-green? YES — RED->GREEN
(M25 691/0, 654+37 exact, byte-freeze holds, COMP-R9 re-verifies on
frozen M25; zero red pins anywhere; first 0-FAIL since M20). G1/G3/G4
hold via M25 (smoke PASS M10-M25; corpus gaps +R12/E1/E2 notes). G7
holds (M25 no-dec-merge, u6t no-code, zero merge-pending). G9/G10/G13/
G15 hold (R9 14/14 row-identical byte-freeze; mtf green at M25; m12proof
identical). Partials: G5 (now TWO files R4+R5, FAIL-ENC, single builds
each; R5 DUT M22 staler for u22/u21; R6 owed); G6 ~90%->~91% (R5
decode-0 + R8 valid + R9 14/14 + R12 proven + SPLIT-verdict + u6t
queries; open: spec answers + s313 re-probe + #53/#58 row-level/tension
+ killers + M12-tension + R-R15/R-116); G8 (u21 MERGED+PROVEN
compverify-grade + TOKREPEAT refined + E2a DOUBLE-CLOSED + E1/E2b/E2c
R5-measured + u23 VERDICT-live merge-pending; E1-remainder + E2b + E2c
+ TOKREPEAT + U10-CNT + seq/text open; (a) still M21-DUT); G16 ~95%->
~96% (R8 SPLIT-verdict + u6t queries filed; spec answers + R9 + s313 +
row-level + reruns owed); G17 RED with R3 now STALER by M24/M25 (R4
owed post-M25; gaps persist + may-grow watch); G18 (A1 x3); G11/G12
(+U23/E2b/E2c/TOKREPEAT sub-gaps, U21-LIT2 CLOSED-CONFIRMED out, #60
CONTRA[open] new, R-015 narrowed PROBABLE, R-116 executable, SQ-u6t-1/2
spec-side); G14/G19 (+u21, u23 joins at merge, R4-R8 ~1.14M + R9
0-crash)/G20/G21 RED; wall + iOS GO.

## Flush 3 (blockers + percent — task 3)

§2: 9-blocker list rebuilt (decoder P1 holds #1 as 4th-mech-negative +
s313-reprobe + #53/#58 row-level/tension; encoder docket #2 R5-measured
with E2a DOUBLE-CLOSED + u23 merge-pending; proof bundle #3 leads with
FUZZDEC-R9 + fullbattery-R6 + u23/COMP-R10 + s313-reprobe — G2-pins
item GONE, cheapest closes now verify legs). CLOSED preamble adds M25
merge, u21-compverify-PROVEN, COMP-R9 leg, FUZZDEC-R8 leg, R5 leg,
E2a-DOUBLE-CLOSED, G2-RE-GREENED, CLAIMS-R3 integrated, u23-VERDICT,
u6t-queries, R8-holds-R9. New rank: 1 decoder P1 (spec answers + s313
+ row-level/tension + HOLDs), 2 encoder docket (R5 counts + u23 + R6
decides), 3 proof bundle (R9 + R6 + u23/R10 + s313 + wrap-rerun + M12 +
R4 + finals; R8/R9/R5 DONE out), 4 killers ((b) still M21-DUT, COMP-R9
166/179 direct + 40-cell R12 + 283 spots), 5 models (+U23/E2b/E2c/
TOKREPEAT/SQ-u6t, -LIT2, +#60, C11 closed), 6 G5(two-files)+R-130, 7 perf
(R3 STALER, R4 owed post-M25), 8 G19+minors (u23 joins at merge),
9 G20/G21+DOCS batch (+M25/R9/R8/R5/CLAIMS-R3/TOKREPEAT/u6t/u23/G2
notes).
§3: ~89% -> ~91% (decoder ~98% HOLD on spec-answers+R9+s313 owed,
encoder ~78%->~81% on u21 compverify-PROVEN + E2a-double-close + R5
re-measure + u23 VERDICT-live, verification ~85%->~87% on R8+R9+R5
legs + G2-regreen, publish ~40%->~42% on CLAIMS-R3 + triage10 filed).
Basis rebuilt: M25 merge, COMP-R9 21/21 + LIT2 + 14/14 zero drift,
FUZZDEC-R8 425->423 SPLIT, R5 18,768 classified + decode-0 + adv-4,
u6t negative + queries, u23 88/88 + 52/52, CLAIMS-R3 40-PROVEN, G2
691/0. Gate sanity 11/23 ≈ 48% lower bound -> ~91% weighted. NOT-92%
guard (E1 remainder, s313 re-probe, R9 + R6 unrun, u23 merge + R10
owed, G5, license all ~0%).

## Flush 4 (done-definition — task 4)

§4 rebuilt: boxes unchecked (re-verify on final tree), per-item (Now: …)
states. GREEN: G1/G2/G3 (G2 RE-GREENED 691/0, R9 re-confirms), G4 (M25
baselines), G7 (+M25 no-dec-merge, u6t no-code; s313 + 4th-mech ride
G6/G16), G9, G10, G13 (+M25 mtf green), G15 (+m12proof identical R9).
RED NARROW: G16 ~96% (R8 SPLIT + queries filed; spec answers + R9 +
s313 + row-level + reruns owed). RED PARTIAL: G6 ~91% with s313 +
row-level caveats (was ~90%), G8 (u21 proven, u23 merge-pending, E1/
E2b/E2c open). RED: G5 (two files, single builds), G11, G12
(OPEN-guess narrowed: R-015 pinned PROBABLE, R-116 executable,
U21-LIT2 out, #60 new), G14, G17 (R3 STALER vs M25, R4 owed), G18
(A1 x3), G19 (+u21/u6t, R4-R8 ~1.14M + R9 0-crash), G20, G21. Wall+iOS
GO (no new runs). Waiver log empty.

## Flush 5 (this file — DONE)

Refresh8 COMPLETE. Gates UP 8->9/21 hard-GREEN (G2 RE-GREENED, zero
red pins). No commits. Wall kept (read_file on allowed lanes only +
u6t/u23 headers-only; R5/COMP-R9/FUZZDEC-R8/CLAIMS-R3 direct; writes
to the 2 allowed files). Net: ~89% -> ~91%.
Note on G2: GREEN this round — M25 691/0 (5 m22-e2a sliver pins flipped
test-lane-side to oracle-confirmed split shapes + m24-e2a-tail 18/0 +
m24-u6q-dec 19/0; 654+37=691 exact, byte-freeze holds, no hidden swap)
re-verified by COMP-R9 on the frozen M25 binary (single unit.log). First
0-FAIL gate since M20. Close path: none — DONE (re-verify on final tree).
Note on E2a DOUBLE-CLOSED: battery axis (R5 234->0 by u20 alone, M22
DUT — all 579 p<o e01/e05/e09, split shapes absent) + corpus axis
(COMP-R8/R9 34/36 ceiling by u22, sliver-8 8/8) agree; only U10-CNT 2
cells carried (#39 CONTRA[open]). No fullbattery reconcile needed on
E2a (R6 still owes the E1/E2b/E2c re-census incl u21).
Note on E2b/E2c NEW classes: R5 classifies what refresh7's ceiling
could not see — E2b 459 SHAPE-R take-point packing deltas (firstdiff@5,
both legs 459/459 exact, S5.7/S5.8 arbitration, cf p31e01 note) + E2c
120 SHAPE-R superset below TIER gates (firstdiff@0, both legs exact,
S5.3 floor review, M22-T5-predicted). Both decode-clean both sides —
byte-identity gaps only, no replay impact. Enc-lane owned.
Note on Adv-s313-4: R5 adv 0->4 mc+2-wrap over-accept on M22 DUT
(u6p-suspect per report; M23 u6r match-FAIL landed AFTER DUT). Verdict
adopts triage10's pending-reprobe posture verbatim: likely closed, NOT
proven — re-probe on post-M23 binary decides (standalone or in R6). Do
NOT cite as open-on-HEAD or closed. Forge-only shape; full-tier decode
unaffected; NOT a fuzzdec-pool row.
Note on u6t negative: u6t FINAL (FLUSH4) finds NO v2 4th-mech for
carried e00 REV-8 (every MUST-reject gate enforced; extra arms
fuzz-neutral battery-held; DUP/Huffman-only + C21-never-tc1 excluded)
and closes slack theory for its class (ZA-bulk suspect S3.3.d-unused-
skip, but v2 mandates the check). Never-guess rule held: zero code,
SQ-u6t-1 (e00 gate CR battery) + SQ-u6t-2 (unused-skip cell + R-018/
R-010/R-119 sweep) filed, compile OK. Carried P1s now need spec-side
answers (+ FUZZDEC-R9 after the next dec merge).
Note on u23 VERDICT LIVE: triage10 ("freeze+VERDICT owed") + CLAIMS-R3
("no VERDICT") are STALE — Task3 52/52 freeze + VERDICT FLUSHED at
verdict read time (SHAPE-R12B LIVE: 88/88 flips/vetoes/disjointness,
C11 clean, C7 caveat, lit3 leg risk point, merge-pending M26 + COMP-R10
queued). Verdict grades the encode axis from gaplog headers direct, not
triage/claims second-hand (same pattern as refresh7's COMP-R8 note).
Note on TOKREPEAT refinement: COMP-R9 §2 refines M25-T5 text (12/21
lead1 1B-shorter) — 9x lead1/lead1len/lead1esc 1B shorter (fdiff=5,
bo/fo differ 1) + 3x lead1solo SAME-size modes-only (0x40 vs 0x48,
fdiff=13). Still 12/21 lead1, G8-class, both legs exact. Enc-lane owned
(#62 LANE-ONLY).
Note on #53/#58 tension standing: COMP-R9 covers 179+E2a+shaper+
shapesuf+sliver8+e00za+shaper12 only — wrap probes NOT rerun (same as
COMP-R7 §5 + COMP-R8). Verdict credits ONLY M23 T6 7/7 merge-proof;
compverify-grade 7/7 + oracle cross-legs still owed in a decode round
(#58 u6r likewise LANE-ONLY until legs run).
Note on CLAIMS-R3: PROVEN 40 (+5 this round), LANE-ONLY 17 (+#58/#62),
CONTRA 11 (7 resolved incl #57b TAIL13; 4 open: #39 U10-CNT, #17b, #53
forged-vector, #60 overlong-carried-REV). Refresh9's 7 closes audited
CORRECT. Re-verify priority adopted into proof bundle.
Triage 19-open reconciled: 0 P0, 3 P1 (REV-e00-8 + ZA-mut-415, both
R8-confirmed post-u6q, u6t-negative + queries filed, + Adv-s313-4
pending-reprobe) + encoder docket 7 (E1 + E2b-459 + E2c-120 + E-B2-gen +
ENC-PARITY + u23 merge-pending + TOKREPEAT-refined; E2a DOUBLE-CLOSED,
u21 compverify-PROVEN) + 0 test-pins (ALL green) + 1 rerun bundle (R10:
FUZZDEC-R9 + fullbattery-R6 + u23 COMP-R10 + wrap-probe rerun) + models
(+U23/E2b/E2c/TOKREPEAT/SQ-u6t, -LIT2, +#60) + batch-7 carry as verdict
blockers 1-9.
Top risks: SQ-u6t-1/2 spec answers, s313 re-probe, #53/#58 row-level
rerun (+tension), E1-remainder census (fullbattery-R6), u23 merge +
COMP-R10 (lit3 leg), FUZZDEC-R9, E2b arbitration + E2c floor review,
TOKREPEAT close, seq/text general 0%, killers, models (+C-NEW1 docket),
G5 two-build, PERFMUST-R4 (enc-2x may-grow check), re-audit,
license/docs. Live-misdecode class stays GONE on valid cells (R4+R5
valid-DIFF 0 + R8 valid 2240/2240 + R9 e00/ZA 283 row-identical); fixes
are landed in the fail-closed direction (u6r refuse-arm, u6q overlong-
refuse/slack-accept per oracle, u6t zero-code never-guess).
