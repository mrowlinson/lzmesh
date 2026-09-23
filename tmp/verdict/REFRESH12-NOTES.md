# REFRESH12-NOTES.md — verdict refresh12 checkpoint log

Task: refresh VERDICT-DRAFT.md with M30 + COMP-R13/R14 + triage13 +
CLAIMS-R4 + mailbox-14 + re-grade gates + percent + done-def.
Wall: read_file ONLY on allowed lanes (verdict/REFRESH11 + portrepo-
DECISIONS + compverify-round13 (+round14 probe ENOENT) + triage/ +
derivation-checklist + MAILBOX tail). COMP-R14 ABSENT (probe
returned ENOENT, not skipped). COMP-R10/R11/R12, DIVERGENCE-R5,
GAPLOG-u27, CLAIMS-R3 NOT in allow — R12/R10 folded second-hand via
triage13 (no-numbers-beyond-restatement), R11/R5/R10-grades carried
from verdict10/verdict9 direct reads, u27-lane-side SUPERSEDED by
M30 merge, R3 SUPERSEDED by R4. No .c contact. No commits.
Writes: ONLY tmp/verdict/VERDICT-DRAFT.md + this file.
Lane notes: M30 EXISTS (u27-R12CD MERGED wholesale 4219, T5 163/163
18/18 ident, 827/3). COMP-R13 re-read direct no-change vs refresh11
grade (E2b-CLOSURE CONFIRMED stands). Triage13 "COMP-R10 fold owed"
NOT owed at verdict (R10 graded direct R9); 35B-ban HELD; rest
current. Checklist round10 "G2 807/3 / u27-wiring-hunk4-owed /
u6v-ABSENT / m26-unlisted" is STALE — G2 827/3 m26 pins, u27 merged,
u6v EXISTS reads-only, F5 FIXED + m29 suite NEW. G2 still
RED-ON-PINS (test-owned, code oracle-confirmed, M30 T5 proves
oracle-COMP30 byte-identical on the veto cell).

## Flush 1 (reads complete + header + OVERALL — task 1)

- DECISIONS.md tail read direct: M30 MERGED (enc-u27 SHAPE-R12CD
  wholesale cp cmp-identical 4219 lines, 15 u27 refs, u28 intact,
  zero merge edits; pre-diff EXACTLY 9 u27 hunk headers, zero
  term-region changes; R12C interior-G>=3 + R12D lead-L>=3 one
  mechanism lit-esc3 + 255-chain, tok all-eq->REPEAT incl tc==1,
  U27-REM9 rlast>=10 native; T5 163/163 ALL-PASS: 6 flip cells
  pre-RAW->post COMP lane-EXACT + SELF/oracle-dec-port/port-dec-
  oracle 18/18 + byte-ident 18/18 incl veto + e00 RAW + freeze
  byte-identical + determinism; T6 R12CD LIVE, exact-end rep-chain
  closed except trailing-shorts + lit-HUF; unit 827/3 m26-pins BY
  DESIGN + m29-e2b-term 20/0 NEW + m27-e2c-veto 21/0 repinned-32B;
  dec untouched, u6v FLUSH1 reads-only zero code). No M31 entry.
- COMP-VERIFY-R13 re-read direct: no-change vs refresh11 grade
  (M29 DUT E2b-CLOSURE CONFIRMED: 21-cell exactly-3-flips +
  pin 11/11 x3 + sweep 5/5 + RSW2 13/14 + E2c sweep untouched
  VETOEXACT 173/173 + bandext 82->42 + kept-legs 64/64 + 179
  ROW-IDENTICAL 166 + 20/24 files row-identical + unit 807/3 =
  T4 EXACT). COMP-R14 probe: ENOENT absent.
- OPEN-FIXES refresh13 + REFRESH13-NOTES: 8 closes (M29 + M30 +
  u28->compverify-PROVEN + u27->merge-grade-PROVEN + R13 leg +
  F5/n39-FIXED + E2c-re-proof-CLOSED + u6v-EXISTS) + 5 new (m26-
  3pin + R12CD-closed + moves-reclass + R13-bundle + #53/#58
  STANDS). Open 17 (was 18): 0 P0, 3 P1 reads-active; 0 merge-
  pending. Reruns owed 1-11 adopted into proof bundle (R14/R6/R9
  queued; M30/R4 done). Staleness traps held (R5 counts M22-DUT
  +u27 now; 35B banned; F5/bandext = identities; badkept=40 stale
  label; E2c-120 count unmeasured; u27 merge-grade not compverify;
  Adv-4 neither-way; R10 fold still owed at triage, NOT owed at
  verdict).
- CLAIMS-R4-NOTES read direct: PROVEN 44 / LANE-ONLY 18 / CONTRA
  12 (8 res, 4 open: #39 #17b #53 #60) / no-claim 8. #62->PROVEN,
  #64 CONTRA[resolved] + #65 PROVEN (u25 split), #66/#67 PROVEN
  (u28), #68/#69 LANE-ONLY (U25-HUF/u27). Audit: triage12 4 closes
  + 3 landings CORRECT + #53/#58 STANDS + 35B-ban correct; 5 STALE
  post-refresh12 (u28 merged+R13, u27 Final, u6v FLUSH1, F5 pins,
  R10 fold) — all folded HERE except R10-fold-not-owed-at-verdict.
  u23/u24/u26 stay triage-graded (out of R4 allow; verdict grades
  direct from M26/M27/R10/R11/R13).
- PROMOTE-CHECKLIST round10 (8/21 GREEN, M28+M29+R13 basis, G2
  807/3 text): STALE vs M30/R4/u6v (G2 pins text, u27 wiring-only,
  u6v ABSENT, m26 pins unlisted, R14 owed). Verdict grades M30/R4/
  u6v direct, not checklist second-hand.
- MAILBOX.md refresh #14 read direct (tail): M30/R4/triage13
  folded, 8/21 + wall/iOS, G2 827/3, decoder ~98% reads-active,
  encoder ~88-89% at-merge, verification ~92%, publish ~50-52%,
  net ~94-95% asserted-not-here. Supersessions adopted (verdict11
  M30-absent/u27-pending/G2-807/3/u6v-absent/R3-basis all
  superseded HERE).
- Header + OVERALL rewritten (decoder ~98% HOLD reads-active,
  encoder ~89% lane-side, G2 RED-ON-PINS m26 with M30 T5 proof,
  NO-GO general).

## Flush 2 (gate table — task 2)

Gate count HOLDS 8/21 hard-GREEN: G2 still RED-ON-PINS (M30 827/3,
m26-shaper12b-veto interior-G3-12 n31 pins BY DESIGN oracle-
CONFIRMED COMP30 tag 01, M30 T5 proves byte-identical incl veto
cell; F5 row FIXED + m29-e2b-term 20/0 NEW = independent u28
corroboration, M28-T4 blind gate CLOSED; test-lane-owned, zero code
risk; cheapest close = m26 pin flip). G1/G3/G4 hold via M30
(wholesale 4219 cmp-identical; smoke corpus-identical; R12CD shapes
merged-not-smoke). G7 holds (M30 no-dec-merge, u6t/u6u zero-code +
u6v FLUSH1 reads-only zero code, R13 e00/ZA 283 re-frozen; 0 merge-
pending). G9/G10/G13/G15 hold (M30 T5 freeze byte-identical; mtf
green at 827/3; m12proof identical R10/R11/R13, M30 re-proof rides
R14). Partials: G5 (R4+R5 both FAIL-ENC single, R5 staler +u27 +
E2b/bandext moved — baseline must re-freeze; R6 owed post-M30
re-baselined with E2b-459 + E2c-120 counts + g2b-only growth); G6
~93% HOLD (R13 166/179 + 20/24 + E2b legs + M30 T5 freeze no-valid-
shape-move + #62/#66/#67 PROVEN R4; open: u6v code + spec answers +
s313 re-probe + #53/#58 row-level/tension through R13 + killers +
M12-tension + R-R15/R-116); G8 (u27 MERGED merge-grade 163/163
18/18 ident, R12C/D closed, U27-REM9 live, exact-end rep-chain
closed except trailing/lit-HUF, compverify pending R14 #69; open:
R14 census + U25-HUF/j==0 #68 + trailing + rem<9 analogs +
E1-remainder + seq/text; (a) still M21-DUT); G16 ~96% HOLD
reads-active (R8 SPLIT + queries filed + u6v EXISTS reads-only code-
owed + R13 decode-frozen; u6v code + spec answers + R9 + s313 +
row-level + reruns owed; no dec merge M26-M30); G17 RED with R3
STALER vs M30 (R4 owed post-M30; R13 green is census-axis not perf;
may-grow watch +u27); G18 (A1 x3); G11/G12 (u27 inherits F5-none
MERGED; R12C/D + n39-gap CLOSED-OUT, +#68/#69 LANE-ONLY, +#64/#65/
#66/#67 posture, #62 PROVEN out; #60 CONTRA[open] carried, R-015
PROBABLE, R-116 executable, SQ-u6t-1/2 spec-side); G14/G19 (+u27
merged 4219 + u6v reads-only + m29 suite, R13 0-crash)/G20/G21 RED;
wall + iOS GO.

## Flush 3 (blockers + percent — task 3)

§2: 9-blocker list rebuilt (decoder P1 holds #1 as reads-active
fourth round u6v-code + spec answers + s313-reprobe + #53/#58
row-level/tension through R13 (R4 holds #53 open); encoder docket #2
M30-measured + R13-proven with R12CD MERGED + E2b CLOSED + E2c
re-proof CLOSED + 40 identities; proof bundle #3 leads with m26-pin-
flip cheapest close + COMP-R14 + R6 + R9 + s313 + wrap-rerun + M12 +
R4 + finals — M30/R4 DONE out).
CLOSED preamble adds M30 merge, u27 merge-grade PROVEN, F5/n39 FIXED
(+m29 suite), u6v EXISTS reads-only, CLAIMS-R4 leg, moves-reclass
recorded, mailbox-14 folded (R11/R10 detail carried verbatim below,
R3 SUPERSEDED by R4 noted). New rank: 1 decoder P1 (reads-active +
s313 + row-level/tension + HOLDs), 2 encoder docket (R13 counts +
R14/R6 decide, 0 merge-pending), 3 proof bundle (G2 pins + R14 + R6
+ R9 + s313 + wrap-rerun + M12 + R4 + finals; M30/R4 DONE out),
4 killers (COMP-R13 166/179 + 20/24 + 40-cell TOKREPEAT + 21-witness
E2c + 2248 sweep + R12B/R12/283 + 36-cell E2b + 7-cell R2 + 64-cell
kept-legs + M30 T5 freeze + APIFUZZ contract), 5 models
(+#68/#69/+u27-merged/+R12CD-closed-out/-n39-gap, #64/#65/#66/#67
posture, +#60, C11 closed), 6 G5 (two-files staler+moved)+
R-130, 7 perf (R3 STALER vs M30, R4 owed post-M30, R13-GREEN is
census-axis), 8 G19+minors (u27 merged joins audit now), 9 G20/G21+
DOCS batch (+M30/R4/u6v/F5-fixed/moves-reclass notes, mailbox
through #14).
§3: ~94% -> ~95% (decoder ~98% HOLD on u6v-code+spec-answers+R9+s313
owed, encoder ~87%->~89% on R12CD-MERGED 163/163 18/18 ident +
exact-end rep-chain closed except trailing/lit-HUF, verification
~91%->~92% on CLAIMS-R4 leg 44-PROVEN + F5-pin independent
corroboration, publish ~48%->~50% on M30/R4/triage13/mailbox14
filed). Basis rebuilt: M30 T5 163/163 + freeze byte-identical, R13
21-cell 3-flips + 32B pins + 20/24 + 64/64 kept-legs, R5 18,768
carried, M28 refusal proves merge gate, FUZZDEC-R8 425->423 SPLIT,
u6t/u6u negative + u6v reads-only + queries, CLAIMS-R4 44-PROVEN.
Gate sanity 10/23 ≈ 43% lower bound -> ~95% weighted. NOT-96% guard
(R14+R6+R9 unrun, G2 pins red, s313 re-probe, two-build battery,
license all ~0%).

## Flush 4 (done-definition — task 4)

§4 rebuilt: boxes unchecked (re-verify on final tree), per-item
(Now: …) states. GREEN: G1/G3 (M30 baselines), G4 (+R12CD-merged
gap note, n39-pins LANDED blind-gate CLOSED), G7 (+M30 no-dec-merge,
R13 e00/ZA re-frozen, u6t/u6u zero-code + u6v reads-only code-owed,
0 merge-pending; s313 + 4th-mech ride G6/G16), G9, G10 (+holds M30),
G13 (+M16-M30 re-verified), G15 (+M30 re-proof rides R14). RED-ON-
PINS: G2 (M30 827/3, 3 m26 pins BY DESIGN oracle-CONFIRMED COMP30,
M30 T5 proves byte-identical incl veto; F5 row FIXED + m29 suite
NEW; M28 810/0 interim; flip to COMP re-greens). RED NARROW: G16
~96% HOLD reads-active (R8 SPLIT + queries filed + u6v reads-only +
R13 decode-frozen; R4 is API-axis; u6v code + spec answers + R9 +
s313 + row-level + reruns owed). RED PARTIAL: G6 ~93% with s313 +
row-level caveats (through R13, R4 holds #53 open), G8 (R12CD merged
merge-grade #69, E2b closed #66/#67, E2c re-proof closed, 40
identities, U25-HUF #68 open, R14 + census open). RED: G5 (two files
staler+moved, single builds; R6 owed post-M30 re-baselined), G11,
G12 (OPEN-guess narrowed: R-015 pinned PROBABLE, R-116 executable,
LIT2/LIT3/OVH/LENORD(#65)/E2b-TERM(#66/#67)/E2c-re-proof/R12C/D/n39-
gap out, TOKREPEAT #62 PROVEN out, u25-35B #64 resolved out, +#68/
#69 LANE-ONLY, #60 carried), G14, G17 (R3 STALER vs M30, R4 owed;
R4-GREEN is API-axis + R11/R13-GREEN is census-axis, not perf), G18
(A1 x3), G19 (+u27 merged + u6v reads-only + m29 suite, R10/R11/R13
0-crash), G20, G21 (+M30/R4/u6v/F5-fixed/moves-reclass batch, mailbox
through #14, R3 superseded). Wall+iOS GO (no new runs). Waiver log
empty.

## Flush 5 (this file — DONE)

Refresh12 COMPLETE. Gates HOLD 8/21 hard-GREEN (G2 RED-ON-PINS,
test-owned, code oracle-confirmed + M30 T5 proof). No commits. Wall
kept (read_file on allowed lanes only; COMP-R14 absent not skipped;
M30/R13/triage13/checklist-R10/R4/mailbox-14 direct; R12/R10
second-hand via triage13; R11/R5/R10-grades carried from verdict10/
verdict9; u27-lane-side superseded by M30; R3 superseded by R4;
writes to the 2 allowed files). Net: ~94% -> ~95%.
Note on G2: RED-ON-PINS this round — M30 827/3 (3 m26-shaper12b-
veto interior-G3-12 n31 pins 37/RAW stale, behavior 30/COMP tag 01
= the u27 fix itself; M30 T5 proves oracle emits byte-identical
COMP30 on that exact cell incl veto) + F5 row FIXED (m27-e2c-veto
21/0 GREEN repinned 32B + NEW m29-e2b-term 20/0 = independent u28
corroboration, M28-T4 blind gate CLOSED). Test-lane-owned pin flip
to COMP re-greens. Zero code risk. Close path: pin flip only (fix
in flight). 0 merge-pending (triage13).
Note on M30: enc-u27 SHAPE-R12CD wholesale 4219 lines cmp-identical
u28-intact, pre-diff EXACTLY 9 u27 hunk headers, zero merge edits,
zero logic edits; dec untouched (u6v FLUSH1 reads-only). T5 163/163
ALL-PASS (6 flip cells lane-EXACT + 18/18 legs + 18/18 byte-ident
incl veto + e00 RAW + freeze byte-identical + determinism). T6
R12CD LIVE (R12C + R12D closed; exact-end rep-chain closed except
trailing-shorts + lit-HUF). No REFUSE (all legs green; M17/M28
precedent not triggered). Merge-grade PROVEN; compverify-grade
pending COMP-R14 (#69 LANE-ONLY).
Note on COMP-R14: ABSENT at read time (probe ENOENT). R14 decides:
R12CD flips byte-ident vs LIVE oracle? TIER/HUF legs? U27-REM9/U27-
gaps? 0 other rows move vs 20/24+4 baseline? → #69 compverify-grade.
Note on R13 re-read: no-change vs refresh11 grade (E2b-CLOSURE
CONFIRMED: 21-cell exactly-3-flips + pin 11/11 x3 + sweep 5/5 +
RSW2 13/14 + E2c sweep untouched VETOEXACT 173/173 + bandext 82->42
+ kept-legs 64/64 + 179 ROW-IDENTICAL 166 + 20/24 files row-identical
zero regressions + unit 807/3 = M29 T4 EXACT). DUT=M29 predates u27
(adds zero u27 rows).
Note on 40 identities: F5 x3 + 40 bandext flip->kept-COMP oracle-
identical (flips 82->42: 39 ident + 3 HUF-boundary fail-safe; kept
64/64 + keptlegs.py closure 64/64 ident+self+o_dec_p+p_dec_o+o_self).
"badkept=40" is a stale E2c-model label (rlast<10 must-flip predates
E2b-term COMP; oracle agrees byte-exact on all 40). Never cite F5/
bandext as E2b->E1 growth (triage13 reclassification recorded).
3 ODDFLIP (trailing 15/19/19) = U25-HUF boundary, fail-safe RAW,
legs PASS (#68 LANE-ONLY).
Note on R5 staleness: DIVERGENCE-R5 NOT re-read this round (not in
allow) — verdict10 direct re-read carried (59752/59752, ENC 18768 =
E1 18189 + E2b 459 + E2c 120 + E2a 0, decode-0, adv s313-4, 38.7%).
Now staler for u21/u22/u23/u24/u26/u28/u27 — ceilings, never HEAD
state. R13 §5: E2b/bandext ident counts moved, battery baseline must
re-freeze. Re-census owed R6 post-M30 (E1 drop incl u23+u27 + E2b-459
+ E2c-120 counts + g2b-only growth + s313 confirm + E2a hold).
Note on Adv-s313-4: pending-reprobe posture HELD: likely closed by
M23 u6r, NOT proven — re-probe on post-M23 binary decides (standalone
or in R6). Do NOT cite as open-on-HEAD or closed. Forge-only shape;
full-tier decode unaffected; NOT a fuzzdec-pool row. R12 + R13 add no
s313 legs (census rounds, no battery rerun — same as R10 + R11 + R4).
Note on u6v reads-active: u6v EXISTS FLUSH1 (P1-ANSWERS Q1+Q2 + R8 +
dec.c 1-100 read, zero code, no VERDICT) — lane-less third round
ENDS, reads-active fourth round, code owed. u6t FINAL (NO v2 4th-mech
for e00 REV-8; slack complete for its class; SQ-u6t-1 + SQ-u6t-2
filed; zero code, compile OK) + u6u FINAL (R5 Class A closed by
landed u6r arm, discriminator proven; zero code) + never-guess held.
NO dec bytes yet (no dec merge M26-M30) — decoder holds ~98%, no
upgrade until u6v code + R9 + s313 land.
Note on #53/#58 tension standing: COMP-R13 covers 179+E2a+shaper+
shapesuf+sliver8+e00za+shaper12+shaper12b+tokrepeat+e2c+bandext+e2b-R13+
rsw2+keptlegs only — wrap probes NOT rerun (same as COMP-R7 §5 + COMP-R8
+ COMP-R9 + COMP-R10 + COMP-R11 + COMP-R12). Verdict credits ONLY M23 T6
7/7 merge-proof; compverify-grade 7/7 + oracle cross-legs still owed in
a decode round (#58 u6r likewise LANE-ONLY until legs run). Tension
STANDS through R13; CLAIMS-R4 holds #53 open.
Note on claims: R4 counts HELD (44/18/12/8) — #62->PROVEN, #64
CONTRA[resolved] + #65 PROVEN (u25 split), #66/#67 PROVEN (u28),
#68/#69 LANE-ONLY (U25-HUF/u27). u23/u24/u26 stay triage-graded
(out of R4 allow). Verdict grades u23-PROVEN + TOKREPEAT-proven +
E2c-proven + E2b-CLOSED + u27-merge-grade direct from M26/M27/M28/
M29/M30/R10/R11/R13/triage13/mailbox14, not claims second-hand (same
pattern as R8/R9/R10/R11). R4 audit of triage12 CORRECT (4 closes +
3 landings + #53/#58 STANDS + 35B-ban); its 5 STALE notes folded
HERE (R10-fold-not-owed-at-verdict excepted).
Triage 17-open reconciled: 0 P0, 3 P1 reads-active (REV-e00-8 + ZA-415,
both R8-confirmed post-u6q, u6t-negative + queries filed + u6v EXISTS
reads-only code-owed, + Adv-s313-4 pending-reprobe) + encoder docket
(E1 with u27-MERGED + E2b-CLOSED + E2c-re-proof-CLOSED + ENC-PARITY;
E2a out, u21/u23/u24/u26/u27/u28 out, TOKREPEAT out, u25-35B out,
F5/bandext-moves out) + 1 test-pins (m26 3-pin, unit 827/3 BY DESIGN)
+ 0 merge-pending + 1 rerun bundle (R14/R6/R9 + wrap-probe + M12) +
models (+#68/#69 LANE-ONLY, -R12C/D-merged, -n39-gap, -OVH/LENORD/
-E2b/-E2c-re-proof/-moves-done, +#60, C11 closed) + batch-7 carry as
verdict blockers 1-9.
Top risks: u6v code (reads-active fourth round), SQ-u6t-1/2 spec
answers, s313 re-probe, #53/#58 row-level rerun (+tension through R13),
E1/E2b/E2c census (fullbattery-R6 post-M30 + baseline re-freeze),
COMP-R14 u27 census (wide-gap esc legs? 0 other rows move? → #69),
FUZZDEC-R9, U25-HUF litc>10 terms (#68), seq/text general 0%, killers,
models (+C-NEW1 docket), G2-pin flip (cheapest), G5 two-build,
PERFMUST-R4 (enc-2x may-grow check +u27), re-audit, license/docs.
Live-misdecode class stays GONE on valid cells (R4+R5 valid-DIFF 0 +
R8 valid 2240/2240 + R13 e00/ZA 283 row-identical + 20/24 frozen + 43
improvement-only drift rows + M30 T5 freeze byte-identical + R4 API
1526+400 zero-delta); fixes land fail-closed (u6r refuse-arm, u6q
overlong-refuse/slack-accept per oracle, u26 veto fail-safe RAW, u28
term+TIER lane-side, u27 TIER/HUF/REM9 vetoes merged, u6t/u6u zero-code
never-guess + u6v reads-only, M28 refusal gate).
