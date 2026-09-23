# REFRESH11-NOTES.md — verdict refresh11 checkpoint log

Task: refresh VERDICT-DRAFT.md with M28/M29 + COMP-R13 + triage12 +
u27-VERDICT + CLAIMS-R3 + checklist-R9 + re-grade gates + percent
+ done-def.
Wall: read_file ONLY on allowed lanes (verdict/REFRESH10 + portrepo-
DECISIONS + compverify-round13 + triage/ + derivation-checklist +
implenc-GAPLOG-u27 headers). M30 ABSENT (u27 merging per log, not
landed). COMP-R10/R11/R12, DIVERGENCE-R5, MAILBOX.md NOT in allow —
R12/R10 folded second-hand via triage12 (no-numbers-beyond-restatement),
R11/R5 carried from verdict10 direct reads. No .c contact. No commits.
Writes: ONLY tmp/verdict/VERDICT-DRAFT.md + this file.
Lane notes: M29 EXISTS (u28-32B MERGED selective u27-excluded, T5
145/145, 807/3). COMP-R13 EXISTS (graded direct — triage12's "COMP-R13
census queued" CLOSED: E2b-CLOSURE CONFIRMED + E2c re-proof CLOSED + 40
identities + M29 CONFIRMED). M28 refusal folded direct from DECISIONS
+ second-hand R12 via triage12. Triage12 "u28 merge-pending / n39-pins-
before-M29 / hunk4-owed / E2b-OPEN-pending / 810/0 GREEN" SUPERSEDED by
M29/R13/u27-Final graded direct (its only staleness batch; 35B-ban HELD;
rest current). Checklist round9 "G2 760/4 / u28-absent / u27-wiring-only
/ E2b-pending / bandext-82 / 46-moves" is STALE — G2 807/3, u28 merged+
proven, u27 VERDICT, E2b CLOSED, bandext 42, moves->identities. G2 still
RED-ON-PINS (test-owned, code oracle-confirmed, R13 §2 proves oracle-32B
byte-identical).

## Flush 1 (reads complete + header + OVERALL — task 1)

- DECISIONS.md tail read direct: M28 REFUSED (u25 35B merged 3834 ->
  T5 111/9 refuted SELF+ORACLE-refuse + oracle-32B T5b pin full-hex ->
  exact reverse + veto restore 3407/127544 M27-green, unit 810/0;
  U25-OVH/LENORD REFUTED S5.9.a). M29 MERGED (enc-u28 E2b-TERM 32B
  rework selective 3826 lines, u27 racer excluded per M26 precedent,
  zero logic edits; T5 145/145 ALL-PASS x3 runs 32B-hex-ident + sweeps
  + E2c-coherence + freeze; unit 807/3 F5-pins BY DESIGN; E2b CLOSED
  at merge as oracle-identical roundtrip).
- COMP-VERIFY-R13 (M29 DUT, oracle 5bd4fef5 R3-R12-identical; frozen
  bin, ALL probes vs freeze; E2b PRE=R12-frozen; no source, no commits,
  no make clean): E2b §2 CLOSED (merge-21 exactly-3-flips F5-RAW45->
  COMP32 flipmatch 21/21 + pins/self/legs/ident 21/21; P32 pin 11/11
  x3 selectors full-hex-ident; sweep 5/5 oracle-sizes-EXACT; RSWEEP
  (32,3,R) 6/7 ident + R9 fail-safe U25-HUF; R2 (32,R) 7/7 ident legs
  7/7; E2b-459 resolved). Full corpus 20/24 row-identical, 4 improved,
  ZERO regressions (179 ROW-IDENTICAL 166; E2c witnesses diffrows
  EXACTLY 3 = fix; sweep 2132 UNTOUCHED VETOEXACT 173/173; bandext 116
  diffrows EXACTLY 40 all flip->kept-COMP identities, flips 82->42,
  kept 64/64 + kept-legs 64/64; 3 ODDFLIP HUF-boundary fail-safe).
  Cross-checks TOKREPEAT-40/SHAPE-R/R12/R12B/SUF/E2a/sliver8/e00-ZA ALL
  row-identical. Unit 807/3 = merge T4 EXACT (26/27 identical vs R12).
  0 crash/nondet. Verdict: M29 E2b-CLOSURE CONFIRMED.
- OPEN-FIXES refresh12 + REFRESH12-NOTES: 4 closes (M28 refusal
  CLOSED-REFUSED; u25-35B REFUTED-CLOSED; COMP-R12 leg
  M28-REFUSAL-CONFIRMED; m22 4-pin CLOSED-FIXED, unit 810/0 GREEN) +
  u28 LANDED (32B VERDICT 78/78 real-decode, merge-pending M29 — now
  SUPERSEDED: merged+proven) + u27 PROGRESSED (wiring hunks1-3, hunk4
  owed — now SUPERSEDED: hunk4 landed + VERDICT) + u6v ABSENT (hunt
  lane-less third round) + R12 24/24 drift-confined. New: u28
  merge-watch (CLOSED by R13 re-proof), n39-shape pins (still owed,
  now answerable — did NOT land before M29), 35B staleness ban (HELD),
  R12-bundle rollover, #53/#58 STANDS (R12 also no wrap rerun; R13
  also none — tension STANDS through R13). Open 18 (was 18): 0 P0,
  3 P1 lane-less. Reruns owed 1-11 adopted into proof bundle (items
  2/6 updated: M29/R13 done, M30/R14 queued). Staleness traps held
  (R5 counts M22-DUT; 35B banned; E2c-120 count unmeasured; TOKREPEAT
  CLOSED; veto-removal = re-proof CLOSED; Adv-4 neither-way; R10 fold
  still owed at triage, NOT owed at verdict).
- CLAIMS-R3-NOTES re-read: no change (R3 counts 40/17/11/7 stand;
  u23/u24/u25-refuted/u26/u28/u27 postdate R3; no R4 auditor; verdict
  grades direct).
- PROMOTE-CHECKLIST round9 (8/21 GREEN, M27+R11 basis, G2 760/4 text):
  STALE vs M29/R13/u27 (G2 pins text, u28 ABSENT, u27 wiring-only, E2b
  pending, bandext-82, 46-moves, R13 filing). Verdict grades M29/R13/
  u27 direct, not checklist second-hand.
- GAPLOG-u27 headers (R12CD only): SHAPE-R12CD VERDICT LIVE (hunk4
  ~360-line section + compile clean + Task3 7946/0 + 5/5 goldens
  memcmp-EXACT x3 + 185/185 sweep flips lane-decoded-exact black-box +
  vetoes incl REM9 knife-edge 9/10 + Task4 byte-freeze all priors EXACT
  + U27-REM9 native; terminator untouched u28-owned; merge-pending M30;
  byte-identity NOT claimed S5.9.a). Supersedes triage12 "hunk4 owed".
- Header + OVERALL rewritten (decoder ~98% HOLD lane-less third round,
  encoder ~87% lane-side, G2 RED-ON-PINS with R13 §2 proof, NO-GO
  general).

## Flush 2 (gate table — task 2)

Gate count HOLDS 8/21 hard-GREEN: G2 still RED-ON-PINS (M29 807/3,
R13 §2 proves oracle-identical 32B on all 3 cells; `make unit` stops
at first fail, all post-fail binaries run clean with set -e bypassed,
direct 807/3 = merge T4 EXACT; test-lane-owned, zero code risk;
cheapest close + n39-shape pins now answerable). G1/G3/G4 hold via M29
(M28 merged+reverted green, M29 selective u28 verbatim). G7 holds (M29
no-dec-merge, u6t/u6u zero-code + u6v ABSENT, R13 e00/ZA 283 re-frozen).
G9/G10/G13/G15 hold (R13 20/24 byte-freeze with 4 diffs = E2b-closure
improvements only; mtf green at M29+R13; m12proof identical R10/R11/
R13). Partials: G5 (R4+R5 both FAIL-ENC single, R5 staler + E2b/bandext
moved — baseline must re-freeze; R6 owed post-M29 with E2b-459 + E2c-120
counts + g2b growth); G6 ~93% HOLD (R13 166/179 + 20/24 + E2b legs +
decode-frozen; open: spec answers + s313 re-probe + #53/#58 row-level/
tension through R13 + killers + M12-tension + R-R15/R-116); G8 (E2b
CLOSED compverify-grade + E2c re-proof CLOSED + 40 identities + u27
VERDICT lane-side + R13 reruns row-identical; open: M30 + census +
U25-HUF/j==0 + trailing + rem<9 analogs + E1-remainder + seq/text; (a)
still M21-DUT); G16 ~96% HOLD (R8 SPLIT + queries filed + u6v ABSENT +
R13 decode-frozen; spec answers + R9 + s313 + row-level + reruns owed;
hunt lane-less third round); G17 RED with R3 STALER vs M29 (R4 owed
post-M29; R13 green is census-axis not perf; may-grow watch +u28/u27);
G18 (A1 x3); G11/G12 (+u28 term-gate + u27 inherit F5-none; +U25-HUF/
j==0/R-3-5B + U27-R12CD + n39-pin-gap, -OVH/LENORD refuted-closed,
-E2b-TERM closed, -E2c-re-proof closed, -F5/bandext-moves now identities,
-TOKREPEAT done; #60 CONTRA[open] carried, R-015 PROBABLE, R-116
executable, SQ-u6t-1/2 spec-side); G14/G19 (+u28 merged + u27 VERDICT
joins at M30, R13 0-crash)/G20/G21 RED; wall + iOS GO.

## Flush 3 (blockers + percent — task 3)

§2: 9-blocker list rebuilt (decoder P1 holds #1 as lane-less third
round spec answers + s313-reprobe + #53/#58 row-level/tension through
R13; encoder docket #2 M29-measured + R13-proven with E2b CLOSED +
E2c re-proof CLOSED + 40 identities + u27 VERDICT merge-pending M30;
proof bundle #3 leads with G2-pin-flip cheapest close + M30 + COMP-R14 +
R6 + R9 + s313 + wrap-rerun + M12 + R4 + finals — R13 DONE out).
CLOSED preamble adds M28-refusal record, R12 leg (second-hand), m22
4-pin fix, M29 merge, E2b CLOSED compverify-grade, R13 leg, E2c
re-proof CLOSED, 40 identities + kept-legs, u27 VERDICT lane-side, u6v
ABSENT (R11/R10 detail carried verbatim below, u25-lane-side SUPERSEDED
noted). New rank: 1 decoder P1 (lane-less + s313 + row-level/tension +
HOLDs), 2 encoder docket (R13 counts + M30 + R14/R6 decide), 3 proof
bundle (G2 pins + M30 + R14 + R6 + R9 + s313 + wrap-rerun + M12 + R4 +
finals; R13 DONE out), 4 killers (COMP-R13 166/179 + 20/24 + 40-cell
TOKREPEAT + 21-witness E2c + 2248 sweep + R12B/R12/283 + 36-cell E2b +
7-cell R2 + 64-cell kept-legs + APIFUZZ contract), 5 models
(+U25-HUF/j==0/+U27-R12CD/+n39-pin-gap/E2c-live-floor, -OVH/LENORD/-E2b/
-E2c-re-proof/-moves, +#60, C11 closed), 6 G5 (two-files staler+moved)+
R-130, 7 perf (R3 STALER, R4 owed post-M29, R13-GREEN is census-axis),
8 G19+minors (u27 joins at M30), 9 G20/G21+DOCS batch (+R13/u28/u27/
35B-ban/pin-churn notes, mailbox past #11).
§3: ~93% -> ~94% (decoder ~98% HOLD on spec-answers+R9+s313 owed,
encoder ~85%->~87% on E2b-CLOSED + E2c-re-proof-CLOSED + 40 identities
+ u27 VERDICT lane-side, verification ~90%->~91% on R13 leg, publish
~46%->~48% on M28/M29/R13/u27/triage12 filed). Basis rebuilt: R13
21-cell 3-flips + 32B pins + 20/24 + 64/64 kept-legs + 807/3 = T4 EXACT,
R5 18,768 carried, u27 VERDICT lane-side, M28 refusal proves merge gate,
FUZZDEC-R8 425->423 SPLIT, u6t/u6u negative + u6v ABSENT lane-less +
queries, CLAIMS-R3 40-PROVEN. Gate sanity 10/23 ≈ 43% lower bound ->
~94% weighted. NOT-95% guard (M30/u27 unmerged, R6+R14+R9 unrun, G2
pins red, s313 re-probe, two-build battery, license all ~0%).

## Flush 4 (done-definition — task 4)

§4 rebuilt: boxes unchecked (re-verify on final tree), per-item
(Now: …) states. GREEN: G1/G3 (M29 baselines), G4 (+R12CD/E2b gap
notes, n39-pins owed), G7 (+M29 no-dec-merge, R13 e00/ZA re-frozen,
u6t/u6u zero-code + u6v ABSENT; s313 + 4th-mech ride G6/G16), G9, G10
(+holds M29), G13 (+M29+R13 mtf green), G15 (+m12proof identical
R10/R11/R13). RED-ON-PINS: G2 (M29 807/3, 3 F5 pins BY DESIGN
oracle-CONFIRMED 32B, R13 §2 proves oracle-byte-identical; M28 810/0
interim; flip to 32B-COMP (+n39 pins) re-greens). RED NARROW: G16 ~96%
HOLD (R8 SPLIT + queries filed + u6v ABSENT + R13 decode-frozen; R4 is
API-axis; spec answers + R9 + s313 + row-level + reruns owed; hunt
lane-less third round). RED PARTIAL: G6 ~93% with s313 + row-level
caveats (through R13), G8 (E2b closed + E2c re-proof closed + 40
identities, u27 VERDICT lane-side merge-pending, E1/E2-census open).
RED: G5 (two files staler+moved, single builds; R6 owed post-M29), G11,
G12 (OPEN-guess narrowed: R-015 pinned PROBABLE, R-116 executable,
LIT2/LIT3/OVH/LENORD/E2b-TERM/E2c-re-proof out, TOKREPEAT
compverify-CLOSED out, +U27-R12CD/+residuals/+pin-gap, #60 carried),
G14, G17 (R3 STALER vs M29, R4 owed; R4-GREEN is API-axis + R11/R13-GREEN
is census-axis, not perf), G18 (A1 x3), G19 (+u28 merged + u27 VERDICT
joins at M30, R10/R11/R13 0-crash), G20, G21 (+R13/u28/u27/35B-ban/pins/
NO-M30 notes, mailbox past #11). Wall+iOS GO (no new runs). Waiver log
empty.

## Flush 5 (this file — DONE)

Refresh11 COMPLETE. Gates HOLD 8/21 hard-GREEN (G2 RED-ON-PINS,
test-owned, code oracle-confirmed + R13 §2 proof). No commits. Wall
kept (read_file on allowed lanes only; M30 absent not skipped; R13/
M28/M29/triage12/checklist-R9/u27/CLAIMS-R3 direct; R12/R10 second-hand
via triage12; R11/R5 carried from verdict10; writes to the 2 allowed
files). Net: ~93% -> ~94%.
Note on G2: RED-ON-PINS this round — M29/R13 807/3 (3 m27-e2c-veto
F5 pins 45/RAW-or-35/COMP stale, behavior 32/COMP = the u28 fix itself;
R13 §2 proves oracle emits byte-identical 32B on those cells) + make-run
log stops at first fail (direct runs with set -e bypassed 807/3 = merge
T4 EXACT, 26/27 identical vs R12). Test-lane-owned pin flip to 32B-COMP
(+ n39-shape pins, now answerable) re-greens. Zero code risk. Close path:
pin flip only (fix in flight).
Note on M28 refusal: u25 35B merged 3834 -> T5 111/9 REFUTED (COMP35
lane-layout-EXACT but SELF-refused x3 + ORACLE-REFUSED x3 + NONIDENT x3;
live oracle 32B) -> exact 4-hunk reverse + u26 veto restore 3407/127544
M27-green, unit 810/0. U25-OVH + U25-LENORD REFUTED S5.9.a (merge
decides; hand-replay no substitute for real decoders). T5b oracle-32B
pin (tag 01 ds39 bo21 fo21, lit R=8 zero-overhang, tok 07 C0, len ONE
0x04, modes 0 tokc2 lenc2 litc8 + END, full hex) is the rework target
u28 hit exactly. Merging would have flipped E2b-459 ENC_DIFF ->
ROUNDTRIP/CROSS_FAIL. The refusal proves the merge gate works (M17
precedent). 35B text BANNED — never cite as oracle size.
Note on E2b CLOSED: M29 u28 rework (lit ZERO overhang litc=j+R, tok
0xC0 kept, len ONE term extra R-3) MERGED selective 3826 lines
u27-excluded; T5 145/145 ALL-PASS x3 runs (32B-hex-ident to T5b pin +
n39 ABC x3 + sweep 32/32/36B + E2c coherence + freeze). COMP-R13
independent confirmation on frozen M29: 21-cell exactly-3-flips
(flipmatch 21/21) + P32 pin 11/11 x3 full-hex-ident + sweep 5/5 +
RSWEEP 6/7 (R9 fail-safe U25-HUF) + R2 7/7 — u28's all-7 claim confirmed
with live-oracle byte-identity. E2b-459 ENC_DIFF resolved. U25-OVH/
LENORD closed per pin.
Note on E2c re-proof CLOSED: M29 u28 KEEPS veto-removal direction;
merge-side E2c coherence x3 HELD + R13 sweep 2132 UNTOUCHED VETOEXACT
173/173 + witnesses diffrows EXACTLY 3 = F5 fix rows. Veto-removal SAFE.
Battery 120-cell ident count still owed R6 (mechanism proven on 2248 +
21 witnesses + revert 21 + R13 re-proof).
Note on 40 identities: F5 x3 + 40 bandext flip->kept-COMP oracle-identical
(flips 82->42: 39 ident + 3 HUF-boundary fail-safe; kept 64/64 +
kept-legs.py closure 64/64 ident+self+o_dec_p+p_dec_o+o_self). "badkept=
40" is a stale E2c-model label (rlast<10 must-flip predates E2b-term
COMP; oracle agrees byte-exact on all 40). R11's "46 moves mapped" is
SUPERSEDED: F5/bandext now identities; only g2b reverse carried as a
style delta. 3 ODDFLIP (trailing 15/19/19) = U25-HUF boundary, fail-safe
RAW, legs PASS, UNCHANGED from R12.
Note on u27 VERDICT: SHAPE-R12CD LIVE lane-side (first full VERDICT
after triage12 wiring-only): hunk4 ~360-line section + compile clean +
Task3 7946/0 (round-1 158 fails were a probe-side assertion bug, zero
code touched) + 5/5 golden pins memcmp-EXACT x3 + 185/185 sweep flips
lane-decoded-exact black-box + vetoes (TIER/lit-HUF/REM9 knife-edge 9/10
exact) + Task4 byte-freeze (all priors EXACT, u27_want==0 on every prior
cell) + U27-REM9 native. Terminator region untouched (u28-owned).
Merge-pending M30. Byte-identity NOT claimed (S5.9.a). u27 was the M29
mid-merge racer — timed wholesale achieved selective state (port holds
0 u27 occurrences + rework-u28 present).
Note on R5 staleness: DIVERGENCE-R5 NOT re-read this round (not in
allow) — verdict10 direct re-read carried (59752/59752, ENC 18768 =
E1 18189 + E2b 459 + E2c 120 + E2a 0, decode-0, adv s313-4, 38.7%).
Now staler for u21/u22/u23/u24/u26/u28 — ceilings, never HEAD state.
R13 §5: E2b/bandext ident counts moved this round, battery baseline must
re-freeze. Re-census owed R6 post-M29.
Note on Adv-s313-4: pending-reprobe posture HELD: likely closed by
M23 u6r, NOT proven — re-probe on post-M23 binary decides (standalone
or in R6). Do NOT cite as open-on-HEAD or closed. Forge-only shape;
full-tier decode unaffected; NOT a fuzzdec-pool row. R12 + R13 add no
s313 legs (census rounds, no battery rerun — same as R10 + R11 + R4).
Note on u6t/u6u/u6v lane-less: u6t FINAL (NO v2 4th-mech for e00 REV-8;
slack complete for its class; SQ-u6t-1 + SQ-u6t-2 filed; zero code,
compile OK) + u6u FINAL (R5 Class A closed by landed u6r arm,
discriminator proven; zero code) + u6v ABSENT (ENOENT, no-show — third
round). Never-guess held. NO active hunt lane — carried P1s need
spec-side answers (+ FUZZDEC-R9 after next dec merge).
Note on #53/#58 tension standing: COMP-R13 covers 179+E2a+shaper+
shapesuf+sliver8+e00za+shaper12+shaper12b+tokrepeat+e2c+bandext+e2b-R13+
rsw2+keptlegs only — wrap probes NOT rerun (same as COMP-R7 §5 + COMP-R8
+ COMP-R9 + COMP-R10 + COMP-R11 + COMP-R12). Verdict credits ONLY M23 T6
7/7 merge-proof; compverify-grade 7/7 + oracle cross-legs still owed in
a decode round (#58 u6r likewise LANE-ONLY until legs run). Tension
STANDS through R13.
Note on claims: R3 counts HELD (40/17/11/7, re-read no-change) —
u23/u24/u25-refuted/u26/u28/u27 postdate R3 (no R4 auditor yet). Verdict
grades u23-PROVEN + TOKREPEAT-proven + E2c-proven + E2b-CLOSED +
u27-VERDICT direct from M26/M27/M28/M29/R10/R11/R13/triage12, not claims
second-hand (same pattern as R8/R9/R10).
Note on M30: NO M30 entry at read time (u27 VERDICT lane-side,
merge-pending). Verdict asserts nothing about M30 bytes — merge-proof +
COMP-R14 owed next round. n39-shape pins (test lane) should land so the
re-merge gates on something (M28-T4 blind-gate lesson).
Triage 18-open reconciled: 0 P0, 3 P1 lane-less (REV-e00-8 + ZA-415,
both R8-confirmed post-u6q, u6t-negative + queries filed + u6v ABSENT,
+ Adv-s313-4 pending-reprobe) + encoder docket (E1 with u27-VERDICT +
E2b-CLOSED + E2c-re-proof-CLOSED + E-B2-gen + ENC-PARITY; E2a out, u21
out, u23 out, TOKREPEAT out, u25-35B out) + 1 test-pins (F5 3-pin +
n39-shape, unit 807/3 BY DESIGN) + 1 merge-pending (u27, in docket, not
double) + 1 rerun bundle (R14/R6/R9 + wrap-probe + M12) + models
(+U25-HUF/j==0/+U27-R12CD/+n39-pin-gap, -OVH/LENORD/-E2b/-E2c-re-proof/
-moves-done) + batch-7 carry as verdict blockers 1-9.
Top risks: SQ-u6t-1/2 spec answers (lane-less third round), s313
re-probe, #53/#58 row-level rerun (+tension through R13), E1/E2b/E2c
census (fullbattery-R6 post-M29 + baseline re-freeze), M30 u27 merge +
COMP-R14 (wide-gap esc legs? 0 other rows move?), FUZZDEC-R9, U25-HUF
litc>10 terms, n39-shape pins (test lane), seq/text general 0%, killers,
models (+C-NEW1 docket), G2-pin flip (cheapest), G5 two-build,
PERFMUST-R4 (enc-2x may-grow check +u28/u27), re-audit, license/docs.
Live-misdecode class stays GONE on valid cells (R4+R5 valid-DIFF 0 +
R8 valid 2240/2240 + R13 e00/ZA 283 row-identical + 20/24 frozen + 43
improvement-only drift rows + R4 API 1526+400 zero-delta); fixes land
fail-closed (u6r refuse-arm, u6q overlong-refuse/slack-accept per oracle,
u26 veto fail-safe RAW, u28 term+TIER lane-side, u27 TIER/HUF/REM9 vetoes,
u6t/u6u zero-code never-guess, M28 refusal gate).
