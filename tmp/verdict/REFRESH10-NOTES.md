# REFRESH10-NOTES.md — verdict refresh10 checkpoint log

Task: refresh VERDICT-DRAFT.md with M27/M28-check + COMP-R11 + R5
re-read + triage11 + MAILBOX-11 + re-grade gates + percent
+ done-def.
Wall: read_file ONLY on allowed lanes (verdict/ + portrepo-DECISIONS
+ compverify-round11 + fullbattery-round5 + triage/ + derivation +
MAILBOX.md). M28 ABSENT (ENOENT at read time, not skipped — u25
merging per brief, not landed). No .c contact. No commits.
Writes: ONLY tmp/verdict/VERDICT-DRAFT.md + this file.
Lane notes: COMP-R11 EXISTS (graded direct — R9's "R11 owes
re-proof/census" CLOSED: TOKREPEAT compverify-PROVEN + E2c
mechanism-PROVEN + 46 moves mapped + M27 CONFIRMED). DIVERGENCE-R5
re-read direct (folded, triply stale, re-census owed). Triage11
"COMP-R10 fold owed" NOT owed at verdict — R10 graded direct R9
(its only staleness; rest current). Checklist round8 "G2 721/3 /
u26-absent / u25-unlisted" is STALE — G2 760/4, u26 merged+proven,
u25 VERDICT lane-side. MAILBOX-11 folds all (graded direct, not
second-hand). G2 still RED-ON-PINS (test-owned, code
oracle-confirmed, R11 §3 proves oracle-RAW byte-identical).

## Flush 1 (reads complete + header + OVERALL — task 1)

- DECISIONS.md tail re-read: M27 current (enc-u24 TOKREPEAT + enc-u26
  E2c, T5a 21/21 IDENT, T5b 18/18 pins, unit 760/4 BY DESIGN).
  NO M28 entry — file ends at M27 remaining; u25 merging per brief.
- COMP-VERIFY-R11 (M27 DUT 1712c060, oracle 5bd4fef5 R3-R10-identical;
  frozen bin, ALL probes vs freeze; PRE=R10-frozen for E2c flips; no
  source, no commits, no make clean): TOKREPEAT §2 21/21 ident (pins
  21/21 incl corrected singleton3 32, modes 12/12, legs 21/21,
  END-exact, 0 crash/nondet; flips 12/12 sizedelta [0]; frozen 9/9;
  e00 7/7 + vetoes 6/6 RAW + extras 6/6 with E-long UNPROMPTED
  generalization ident 25B; all 24 R10 HEX lines deleted — zero
  non-ident COMP/COMP remain). E2c §3: witnesses 21/21 pins, flips
  18/21 (F6 x3 kept = last-run gating proof), legs 21/21, identmatch
  21/21 (F5 x3 move); sweep 2132: 316->143, flips 173/173 ident+legs
  = lane EXACT, VETOEXACT 173/173, kept min-rlast 10 badkept 0;
  bandext 116: flips 82 (39 ident thru n37 + 43 F5-class moves),
  kept 24/24, legs 82/82; knife-edge rlast 9/10 on 2248 cells, 0
  violations. 179 corpus ROW-IDENTICAL (ident 166, self 130/130,
  legs 175/175). Cross-checks 16/18 row-identical (movers = exactly
  TOKREPEAT rows; pinok 9/21 = stale-R10-pin artifact, new pins 21/21
  in §2). R12B/SHAPE-R/SUF/E2a/sliver8/e00ZA/EXP/M12 all row-identical.
  Unit 760/4 = merge T4 EXACT (25 binaries past abort, XPASS 6 XFAIL
  14 gate-neutral; `make unit` exits 2 at m22-shaper under set -e).
  Verdict: M27 CONFIRMED.
- DIVERGENCE-R5 (M22 DUT dc32d2bb, re-read direct): 59752/59752 cells,
  skipped 0, valid campaign (cache audit 112/112 + 18768/18768 +
  per-cell sha). ENC 18768 = E1 18189 + E2b 459 + E2c 120 + E2a 0;
  decode buckets ALL 0; adv s313-4 (mc+2-wrap over-accept, u6p-suspect
  at write time, M23 u6r landed after DUT); byte-match 38.7% (was
  32.3%); per-selector e00 -234 (exactly E2a) + e01/e05/e09 -535.
  Triply stale for u21/u22/u23/u24/u26 — ceilings, not HEAD state.
- OPEN-FIXES refresh11 + REFRESH11-NOTES: 8 closes (M26, u23
  merge-PROVEN, M27, u24 compverify-PROVEN, u26 live+proven, R11 leg,
  m25 pins, + u25 LANDED E2b-term VERDICT merge-pending M28 with
  merge-watch: Hunk2 REMOVES u26 veto -> E2c re-proof) + u6t/u6u
  zero-code Final (hunt lane-less) + R11 drift-confined. New: E2b->E1
  moves (F5 x3 + 43 bandext, S5.9.a both-valid count-neutral,
  legs-exact) + g2b reverse carried + m22 4-pin row + R11-bundle
  rollover (R6 post-M27 + COMP-R12 u25 + COMP-R10 fold + FUZZDEC-R9 +
  wrap-probe + M12 carried) + #53/#58 STANDS (R11 also no wrap rerun).
  Open 18 (was 19): 0 P0, 3 P1 lane-less (REV-e00-8 + ZA-415 + s313).
  Reruns owed 1-11 adopted into proof bundle. Staleness traps held
  (R5 counts M22-DUT; E2c-120 count unmeasured; TOKREPEAT 21/21 cited
  CLOSED; u25 veto-removal = re-proof not hold; Adv-4 neither-way).
- CLAIMS-R3-NOTES (M22-M25 + R8/COMP-R8/COMP-R9): PROVEN 40
  (+#56/#57a/#59/#61/#63), LANE-ONLY 17 (+#58/#62), CONTRA 11
  (7 res; 4 open: #39 #17b #53 #60), no-claim 7. "u23 no VERDICT"
  still STALE (merged M26 + proven R10). u23/u24/u25/u26 postdate R3
  (no R4 auditor; verdict grades direct).
- PROMOTE-CHECKLIST round8 (8/21 GREEN, M26+R10 basis, G2 721/3 text):
  STALE vs M27/R11/u25 (G2 pins text, u26 ABSENT, u25 unlisted, R11/R5
  filing). Verdict grades M27/R11/u25 direct, not checklist second-hand.
- MAILBOX refresh #11 (VERDICT-R9 + checklist-R8 + triage11 + COMP-R11
  + u25): folds all (graded direct here). 8/21 hard-green + wall/iOS =
  10/23. Encoder 84->85% lane-side, verification 89->90%, publish
  44->46%, net 92-93% (not asserted there; re-derived here). G2
  pin-churn note + next steps adopted into proof bundle.
- Header + OVERALL rewritten (decoder ~98% HOLD lane-less, encoder
  ~85% lane-side, G2 RED-ON-PINS with R11 §3 proof, NO-GO general).

## Flush 2 (gate table — task 2)

Gate count HOLDS 8/21 hard-GREEN: G2 still RED-ON-PINS (M27 760/4,
R11 §3 proves oracle-identical RAW on all 4 cells; `make unit` exits
2 at m22-shaper under set -e, direct 760/4 = merge T4 EXACT;
test-lane-owned, zero code risk; cheapest close). G1/G3/G4 hold via
M27 (NO M28 entry noted). G7 holds (M27 no-dec-merge, u6t/u6u
zero-code, R11 e00/ZA 283 re-frozen). G9/G10/G13/G15 hold (R11 16/18
byte-freeze with movers = TOKREPEAT rows only; mtf green at M27+R11;
m12proof identical R10/R11). Partials: G5 (R4+R5 both FAIL-ENC
single, R5 triply stale re-read direct; R6 launched/owed post-M27
with E2c-120 count + F5/g2b/43-bandext growth); G6 ~92%->~93% (R11
16/18 + TOKREPEAT/E2c legs + decode-frozen; open: spec answers +
s313 re-probe + #53/#58 row-level/tension through R11 + killers +
M12-tension + R-R15/R-116); G8 (TOKREPEAT compverify-PROVEN + E-long
generalization + zero non-ident COMP/COMP + E2c mechanism-PROVEN on
2248 + 46 moves mapped + u25 VERDICT lane-side with merge-watch +
R12B rerun row-identical; open: M28 + E2c re-proof/census + U25-gaps
+ rem<9 analogs + E1-remainder + seq/text; (a) still M21-DUT); G16
~96% HOLD (R8 SPLIT + queries filed + R11 decode-frozen; spec answers
+ R9 + s313 + row-level + reruns owed; hunt lane-less); G17 RED with
R3 STALER vs M27 (R4 owed post-M27; R11 green is census-axis not perf;
may-grow watch +u25); G18 (A1 x3); G11/G12 (+u25 term-gate inherits
F5-none; +U25-OVH/LENORD/HUF + 46-moves + rem<9 analogs + E2c-live
floor; TOKREPEAT compverify-CLOSED out, #62 closed; #60 CONTRA[open]
carried, R-015 PROBABLE, R-116 executable, SQ-u6t-1/2 spec-side);
G14/G19 (+u25 VERDICT lane-side joins at M28, R11 0-crash)/G20/G21
RED; wall + iOS GO.

## Flush 3 (blockers + percent — task 3)

§2: 9-blocker list rebuilt (decoder P1 holds #1 as lane-less spec
answers + s313-reprobe + #53/#58 row-level/tension through R11;
encoder docket #2 M27-measured + R11-proven with u25 VERDICT
lane-side merge-pending M28 + merge-watch + 46 moves mapped; proof
bundle #3 leads with G2-pin-flip cheapest close + M28 + COMP-R12 +
R6 + R9 + s313 + wrap-rerun + M12 + R4 + finals — R11 DONE out).
CLOSED preamble adds R11 leg, TOKREPEAT compverify-PROVEN, E2c
mechanism-PROVEN, 46 moves mapped, u25 LANDED lane-side, R5 re-read
direct (R9 detail carried verbatim below). New rank: 1 decoder P1
(lane-less + s313 + row-level/tension + HOLDs), 2 encoder docket (R11
counts + M28 + R12/R6 decide), 3 proof bundle (G2 pins + M28 + R12 +
R6 + R9 + s313 + wrap-rerun + M12 + R4 + finals; R11 DONE out), 4
killers (COMP-R11 166/179 + 16/18 + 40-cell TOKREPEAT + 21-witness
E2c + 2248 sweep + R12B/R12/283 + APIFUZZ contract), 5 models
(+U25-gaps/+46-moves/+rem<9/E2c-live-floor, -TOKREPEAT done, +#60,
C11 closed), 6 G5 (two-files triply-stale)+R-130, 7 perf (R3 STALER,
R4 owed post-M27, R11-GREEN is census-axis), 8 G19+minors (u25 joins
at M28), 9 G20/G21+DOCS batch (+R11/u25/moves/pin-churn notes,
mailbox past #11).
§3: ~92% -> ~93% (decoder ~98% HOLD on spec-answers+R9+s313 owed,
encoder ~84%->~85% lane-side on TOKREPEAT compverify-PROVEN + E2c
mechanism-PROVEN + 46 moves mapped + u25 VERDICT lane-side,
verification ~89%->~90% on R11 leg, publish ~44%->~46% on R11/u25/
triage11 filed). Basis rebuilt: R11 21/21 + 173/173 + 16/18 +
E-long + 46 moves + 760/4 = T4 EXACT, R5 18,768 re-read direct,
u25 VERDICT lane-side, FUZZDEC-R8 425->423 SPLIT, u6t/u6u negative
lane-less + queries, CLAIMS-R3 40-PROVEN. Gate sanity 10/23 ≈ 43%
lower bound -> ~93% weighted. NOT-94% guard (M28/u25 unmerged,
R6+R12+R9 unrun, G2 pins red, s313 re-probe, two-build battery,
license all ~0%).

## Flush 4 (done-definition — task 4)

§4 rebuilt: boxes unchecked (re-verify on final tree), per-item
(Now: …) states. GREEN: G1/G3 (M27 baselines, NO-M28 note), G4, G7
(+M27 no-dec-merge, R11 e00/ZA re-frozen, u6t/u6u zero-code lane-less;
s313 + 4th-mech ride G6/G16), G9, G10, G13 (+M27+R11 mtf green), G15
(+m12proof identical R10/R11). RED-ON-PINS: G2 (M27 760/4, 4 E2c pins
BY DESIGN oracle-REFUTED, R11 §3 proves oracle-RAW byte-identical;
flip to RAW-pins re-greens). RED NARROW: G16 ~96% HOLD (R8 SPLIT +
queries filed + R11 decode-frozen; R4 is API-axis; spec answers + R9
+ s313 + row-level + reruns owed; hunt lane-less). RED PARTIAL: G6
~93% with s313 + row-level caveats (was ~92%), G8 (TOKREPEAT proven
+ E2c proven + 46 moves mapped, u25 VERDICT lane-side merge-pending,
E1/E2b-pack open). RED: G5 (two files triply stale, single builds;
R6 launched/owed), G11, G12 (OPEN-guess narrowed: R-015 pinned
PROBABLE, R-116 executable, LIT2/LIT3 out, TOKREPEAT compverify-CLOSED
out, +U25-gaps/+46-moves/+rem<9, #60 carried), G14, G17 (R3 STALER vs
M27, R4 owed; R4-GREEN is API-axis + R11-GREEN is census-axis, not
perf), G18 (A1 x3), G19 (+u25 VERDICT lane-side joins at M28, R10/R11
0-crash), G20, G21 (+R11/u25/moves/pin-churn/NO-M28 notes, mailbox
past #11). Wall+iOS GO (no new runs). Waiver log empty.

## Flush 5 (this file — DONE)

Refresh10 COMPLETE. Gates HOLD 8/21 hard-GREEN (G2 RED-ON-PINS,
test-owned, code oracle-confirmed + R11 §3 proof). No commits. Wall
kept (read_file on allowed lanes only; M28 absent not skipped; R11/
R5/triage11/checklist-R8/mailbox-11 direct; writes to the 2 allowed
files). Net: ~92% -> ~93%.
Note on G2: RED-ON-PINS this round — M27/R11 760/4 (4 m22-shaper
E2c pins 4x8->RAW38 + 6x6->RAW42 flipped BY DESIGN by the u26 fix
itself; R11 §3 proves oracle emits byte-identical RAW on those
cells) + `make unit` exits 2 at m22-shaper under set -e (direct runs
760/4 = merge T4 EXACT). Test-lane-owned pin flip to RAW-pins
re-greens. Zero code risk. Close path: pin flip only (fix in flight).
Note on TOKREPEAT PROVEN: COMP-R11 §2 independent re-proof on frozen
M27 (21/21 COMP SIZE-pins 21/21 zero-miss + MODES 12/12 + legs 21/21
+ END-exact, 0 crash/nondet; flips 12/12 sizedelta [0]; frozen 9/9;
E-long extra FLIPPED ident 25B unprompted generalization; vetoes
fail-safe RAW; all 24 R10 HEX lines deleted — zero non-ident
COMP/COMP remain). #62 LANE-ONLY -> compverify-CLOSED. Double-confirms
M27 T5a exactly. U23-TOKREPEAT watch carried (unobserved in R12B
corpus: zero COMP/COMP non-ident cells).
Note on E2c PROVEN: COMP-R11 §3 independent proof on frozen M27
(PRE=R10-frozen): witnesses 21/21 pins + flips 18/21 (F6 x3 kept =
last-run gating proof, not min-run) + legs 21/21 + identmatch 21/21;
sweep 2132: 316->143 flips 173/173 ident+legs = lane EXACT, VETOEXACT
173/173, kept min-rlast 10 badkept 0; bandext 116: flips 82 (39 ident
thru n37 + 43 F5-class moves legs-exact) + kept 24/24; knife-edge
rlast 9/10 on 2248 cells 0 violations. Mechanism PROVEN; battery
120-cell ident count owed R6. M28 re-proof owed (u25 removes veto).
Note on 46 moves: F5 x3 (M27 T5b) + 43 bandext (long-first-run shapes
k=2 a>=24 / k=3 a>=18, Apple keeps different COMP packing) = E2b->E1
class moves, S5.9.a both-valid count-neutral still-ENC_DIFF, legs
exact both directions. Root = E2b oracle packing needs Apple-parse
cells (S5.7/S5.8 arbitration); u25 term targets n39-class. Mapped +
legs-exact, not defects. E1 growth from F5/g2b/43-bandext unmeasured
until R6.
Note on u25 VERDICT: E2b-TERM LIVE lane-side (first flush after 2
reads-only attempts): S5.4 9B-blocked trailing-take skip + S5.3.a
terminator (rep0 len-2 0xC0, lit R+2 zero-overhang, len [R-1,C0]);
n39 COMP27->COMP35 (R5 oracle size pin, bo24); n29 E2c preserved (HUF
veto -> RAW35); C11 clean. Gaps UNPROVEN: U25-OVH zeros + U25-LENORD
order + U25-HUF litc>10 term. Merge-pending M28 with merge-watch
(Hunk2 REMOVES u26 broad veto as too broad E2b->E1; term+TIER decides;
R11 witness/sweep/bandext pins must still flip post-merge). COMP-R12
decides census. Byte-ident UNPROVEN until merge + legs.
Note on R5 re-read: DIVERGENCE-R5 read direct this round (was folded
via triage10/R9 before): 59752/59752 valid campaign, ENC 18768 =
E1 18189 + E2b 459 + E2c 120 + E2a 0, decode-0 holds R4->R5, adv
s313-4, byte-match 38.7%. Triply stale for u21/u22/u23/u24/u26 —
ceilings, never HEAD state. Re-census owed R6 post-M27.
Note on Adv-s313-4: pending-reprobe posture HELD: likely closed by
M23 u6r, NOT proven — re-probe on post-M23 binary decides (standalone
or in R6). Do NOT cite as open-on-HEAD or closed. Forge-only shape;
full-tier decode unaffected; NOT a fuzzdec-pool row. R11 adds no
s313 legs (census round, no battery rerun — same as R10 + R4).
Note on u6t/u6u lane-less: u6t FINAL (NO v2 4th-mech for e00 REV-8;
slack complete for its class; SQ-u6t-1 + SQ-u6t-2 filed; zero code,
compile OK) + u6u FINAL (R5 Class A closed by landed u6r arm,
discriminator proven; zero code). Never-guess held. NO active hunt
lane — carried P1s need spec-side answers (+ FUZZDEC-R9 after next
dec merge).
Note on #53/#58 tension standing: COMP-R11 covers 179+E2a+shaper+
shapesuf+sliver8+e00za+shaper12+shaper12b+tokrepeat+e2c only — wrap
probes NOT rerun (same as COMP-R7 §5 + COMP-R8 + COMP-R9 + COMP-R10).
Verdict credits ONLY M23 T6 7/7 merge-proof; compverify-grade 7/7 +
oracle cross-legs still owed in a decode round (#58 u6r likewise
LANE-ONLY until legs run). Tension STANDS through R11.
Note on claims: R3 counts HELD (40/17/11/7) — u23/u24/u25/u26
postdate R3 (no R4 auditor yet). Verdict grades u23-PROVEN +
TOKREPEAT-proven + E2c-proven + u25-VERDICT direct from M26/M27/R10/
R11/triage11, not claims second-hand (same pattern as R8/R9).
Note on M28: NO M28 entry at read time (DECISIONS.md ends at M27;
ENOENT, not skipped). u25 merging per brief. Verdict asserts nothing
about M28 bytes — merge-proof + COMP-R12 owed next round.
Triage 18-open reconciled: 0 P0, 3 P1 lane-less (REV-e00-8 + ZA-415,
both R8-confirmed post-u6q, u6t-negative + queries filed, + Adv-s313-4
pending-reprobe) + encoder docket (E1 + E2b-term-pending-M28/u25 +
E2c-proven + E-B2-gen + ENC-PARITY + 46-moves; E2a DOUBLE-CLOSED, u21
compverify-PROVEN, u23 compverify-PROVEN, TOKREPEAT compverify-PROVEN)
+ 1 test-pins (M27/R11 4 E2c pins BY DESIGN) + 1 merge-pending (u25,
in docket, not double) + 1 rerun bundle (R12/R6/R9 + wrap-probe + M12)
+ models (+U25-gaps/+46-moves/+rem<9/E2c-live-floor, -TOKREPEAT-done)
+ batch-7 carry as verdict blockers 1-9.
Top risks: SQ-u6t-1/2 spec answers (lane-less), s313 re-probe,
#53/#58 row-level rerun (+tension through R11), E1/E2b/E2c census
(fullbattery-R6), M28 u25 merge + E2c re-proof + COMP-R12 (n39-class
byte-ident? OVH/LENORD?), FUZZDEC-R9, E2b-pack arbitration, seq/text
general 0%, killers, models (+C-NEW1 docket), G2-pin flip (cheapest),
G5 two-build, PERFMUST-R4 (enc-2x may-grow check +u25), re-audit,
license/docs.
Live-misdecode class stays GONE on valid cells (R4+R5 valid-DIFF 0 +
R8 valid 2240/2240 + R11 e00/ZA 283 row-identical + 16/18 frozen +
R4 API 1526+400 zero-delta); fixes land fail-closed (u6r refuse-arm,
u6q overlong-refuse/slack-accept per oracle, u26 veto fail-safe RAW,
u25 term+TIER lane-side, u6t/u6u zero-code never-guess).
