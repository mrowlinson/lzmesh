# REFRESH9-NOTES.md — verdict refresh9 checkpoint log

Task: refresh VERDICT-DRAFT.md with M26/M27 + COMP-R10 + APIFUZZ-R4
+ triage10 + MAILBOX-10 + re-grade gates (G2 pins?) + percent
+ done-def.
Wall: read_file ONLY on allowed lanes (verdict/ + portrepo-DECISIONS
+ compverify-round10 + apifuzz-round4 + triage/ + derivation +
MAILBOX.md). COMP-R11 ENOENT (absent, not skipped). No .c contact.
No commits.
Writes: ONLY tmp/verdict/VERDICT-DRAFT.md + this file.
Lane notes: M26 merged u23 (was merge-pending at R8); M27 closed
TOKREPEAT + E2c veto live (both merge-proof, R11 owes compverify
re-proof/census). COMP-R10 EXISTS (graded direct — triage10's
"COMP-R10 queued" SUPERSEDED). APIFUZZ-R4 EXISTS (graded direct,
API-axis GREEN, not perf-axis). Triage10 "u23 freeze+VERDICT owed"
is STALE — merged M26 + proven R10. Triage10 "u6t FLUSH1" is STALE
— u6t FINAL + SQ-u6t-1/2 (already stale at R8, carried). Triage10
"TOKREPEAT/E2c open" is STALE — closed/live M27. MAILBOX-10 folds
all (graded direct, not second-hand). G2 RED-ON-PINS again (test-
owned, code oracle-confirmed).

## Flush 1 (reads complete + header — task 1)

- DECISIONS M26 (round-14 enc-u23 SHAPE-R12B): u23 VERDICT Final
  (88/88 + 52/52, C11 clean, disjoint u19/u21; u24-nonfinal
  EXCLUDED, residual exactly 6 u24 edits; u6t/u6u zero-code, no
  dec merge). 8 surgical edits (no wholesale cp), 3007->3369
  lines, u23 bytes verbatim, zero logic edits. Gates: build
  zero-warning, unit 721/3 (3 m25-shaper12-veto adjacent-shorts
  BY DESIGN lead-[1,1]; all other 21 green), selftest OK, smoke
  PASS 1232/0 e05. T5 21/21 (7 cells x3 pre-RAW n+6 -> post COMP
  29/27/29/29/30/33/27 EXACT, SELF + ACCEPTS + p_dec_o; e00 RAW
  7/7; freeze holds; ident 18/21, g2b x3 reverse style delta) +
  lit3 leg oracle-VERIFIED (risk point closed merge-side). T6
  g2b-shape flips both-RAW -> ENC_DIFF (S5.9.a both-valid, style-
  delta reading not defect).
- DECISIONS M27 (round-15 enc-u24 TOKREPEAT + enc-u26 E2c S5.4
  take-gate): u24 Final (3287/0, 12/12 R9 deltas pinned, 9/9
  frozen) + u26 Final (8630/0, 173/173 sweep n24..37, witnesses
  oracle sizes); u25 reads-only (zero code); u6t/u6u zero-code
  (no dec merge). Racer 09:20->09:31 sweep caught by unit (m22
  42/0->38/4), E2c reverted+reapplied verbatim, final cmp-
  identical 3407 lines, zero logic edits. Gates: build zero-
  warning, unit direct 760/4 (4 m22-shaper E2c pins 4x8 RAW38 +
  6x6 RAW42 BY DESIGN, oracle-identical RAW; test lane re-pinned
  mid-round m25-shaper12 15/0 + veto 18/0 green, corroborating
  u23/u24 independently), selftest OK, smoke PASS e05. T5a 21/21
  (SELF + ACCEPTS + p_dec_o; ident 21/21 was 9/21; flips 12/12
  lane-EXACT lead1 26->25 / solo modes-only 24 / len 27->26 /
  esc 31->30; frozen 9/9; e00 RAW 7/7; modes 0x48/0x08; siblings
  frozen) + T5b 18/18 pins (F1/F2/F3/F4/F6/F5 at oracle sizes;
  SELF + ACCEPTS + p_dec_o; ident 15/18, F5 x3 NONIDENT port
  RAW45 vs oracle COMP32 = E2b->E1 class move count-neutral
  both-legs-exact, Apple-parse open). VERDICTS: TOKREPEAT CLOSED-
  at-merge, E2c veto LIVE-at-merge. R11 + R6 decide census.
- COMP-VERIFY-R10 (M26 DUT 5187e592, oracle 5bd4fef5 R3-R9-
  identical; frozen bin, ALL probes vs freeze; no source, no
  commits, no make clean): SHAPE-R12B 21/21 (COMP + pins 21/21
  lane-EXACT zero misses + SELF + ACCEPTS + p_dec_o + END-exact,
  0 crash/nondet; ident 18/21); LIT3 15/15 accepts 12/15 ident
  (risk CLOSED: identical wherever oracle frames COMP; 3 = g2b
  rev-delta, oracle accepts port COMP); LEAD11 6/6 accepts+ident
  (3 red pins oracle-REFUTED); g2b x3 reverse CONFIRMED S5.9.a;
  e00 RAW 7/7; vetoes 7/7 RAW; extras 6/6 legs (4 COMP ident incl
  202B long + 2 both-RAW agree incl shared-gate E-g11lead);
  freeze 4/4. Zero drift: 179 ROW-IDENTICAL (COMP 130 RAW 45 END
  4, self 130/130, o_dec_p/p_dec_o 175/175, ident 166) +
  SUMMARY/exp/m12proof identical. Cross-checks 16/16 files
  identical: SHAPE-R 124 (= u19/u21/u23 disjointness on merged
  bytes) + SHAPE-R12 40 (21/21 flips, LIT2 6/6, pins 18/21 same
  singleton3 miss, TOKREPEAT fdiffs [5,13], vetoes 6/6, extras
  5/6; CORRECTION: R9 V-intr2/V-adj do NOT flip — TIER-2 gate
  n26 vs n28, flipped pin is LEAD-[1,1] vetoadj different cell)
  + SHAPE-P-SUF 175 (143/144 + p31) + E2a 36 (34 ceiling + 2
  U10-CNT) + sliver-8 8/8 + e00/ZA 283 (37/37 + 246/246, decode
  frozen). Unit 761/3 direct (721 + 16 + 24; only red = 3 by-
  design pins). Verdict: M26 CONFIRMED. Residual: g2b reverse,
  U23-R12C/D, trailing, U23-TOKREPEAT (unobserved zero COMP/COMP
  non-ident), U21-TOKREPEAT (pre-M27 DUT), U10-CNT 2, k>10/e00-
  HUF, seq/text, U15-G4LONG 1B, p31, U18-PMAX, G8 split-sched,
  R-002 F5.
- COMP-VERIFY-R11: ABSENT (ENOENT at read time, not skipped).
  R11 owes u24/u26 census + wrap-probe rerun + M12 re-probe.
- APIFUZZ-R4 (M25 DUT; R3-vs-R4 workers+libs; ~5006 procs):
  GREEN contract, M25 ZERO-DELTA. 1526 lib keys ZERO delta
  (B1-B9 wall-stripped ident + B10 289/289 walk-EQ + 289/289
  decode-EQ + B12-S1 28/28 + S2 52/52) + 400 CLI keys ZERO diffs
  (B11 303 + ladders 45 + B12-S2 52, exit/outlen/sha-identical).
  7 R3-vs-R2 M17 keys exit0-exact BOTH CLIs (reach preserved).
  Zero crash/hang/OOM/chatter; CLI exits subset {0,10}. B10
  END-cut standing flag (same 4 mids, port==spec over apple;
  MUST NOT assert apple-parity). B12 empty-input RT artifact
  (both CLIs exit-10-on-empty, libs ret 0 — discipline not
  delta). Cap-behavior PASS (2G-1 exact, invalid-huge exit 10
  <=2MB <0.2s). SHAPE-R12 unobservable through battery =
  coverage boundary (S1 28/28 + S2 52/52 shape-equal; inputs cap
  1M; multi-GB rests on B11b-g zeros-COMP). R4 is API/CLI-axis,
  NOT perf-axis (G17 unaffected except contract support).
- OPEN-FIXES refresh10 + REFRESH10-NOTES: 6 closes (R5 FOLDED,
  COMP-R9 leg, M25 census, u21 compverify-PROVEN, E2a DOUBLE-
  CLOSED, CLAIMS-R3 integrated) + u23 PROGRESSED + u6t reads-
  only + R8-holds-R9. New: E2b-459 + E2c-120 + Adv-s313-4 +
  TOKREPEAT refinement + R10 rollover + #53/#58 STANDS. Open 19
  (0 P0, 3 P1). STALE at verdict read time (see lane notes):
  u23 freeze+VERDICT owed (merged+proven), u6t FLUSH1 (FINAL +
  queries), TOKREPEAT/E2c open (closed/live), COMP-R10 queued
  (ran). E1 18,189 / E2b/E2c counts are M22-DUT ceilings, NOT
  HEAD state (u21/u22/u23/u24/u26 narrowings unmeasured; R6
  re-census owed post-M27).
- CLAIMS-R3-NOTES (M22-M25 + R8/COMP-R8/COMP-R9): PROVEN 40
  (+#56/#57a/#59/#61/#63), LANE-ONLY 17 (+#58/#62), CONTRA 11
  (7 res incl #57b; 4 open: #39 #17b #53 #60), no-claim 7.
  Refresh9 audit 7-correct + 2-stale. "u23 no VERDICT" STALE
  (VERDICT live at R8, merged M26, proven R10). U23/u24/u26
  claims await R4 auditor (u23 merge-proof + R10 legs + u24
  merge-proof + E2c live all postdate R3).
- PROMOTE-CHECKLIST round7: 9/21 GREEN (G1/G2/G3/G4/G7/G9/G10/
  G13/G15; G2 691/0). STALE vs M26/M27 (G2 pins text, u23/u24/
  u26 unlisted, R5/R10/R4 filing). Verdict grades M26/M27/R10/
  R4 direct, not checklist second-hand.
- MAILBOX refresh #10 (round9; VERDICT-R8 + checklist-R7 +
  triage10 + DECISIONS-M27 + COMP-R10 + APIFUZZ-R4): folds all
  (graded direct here). 8/21 hard-green + wall/iOS = 10/23.
  Encoder 81->84%, verification 87->89%, publish 42->44%, net
  91-93% (not asserted there; re-derived here). Next steps
  adopted into proof bundle (G2 pins + u25 + R11 + R6 + R9 +
  finals).
- Header + OVERALL rewritten (decoder ~98% HOLD, encoder ~84%,
  G2 RED-ON-PINS flagged, NO-GO general).

## Flush 2 (gate table — task 2)

Gate count DOWN 9->8/21 hard-GREEN: G2 GREEN->RED-ON-PINS (M27
760/4, 4 m22-shaper E2c pins BY DESIGN asserting oracle-REFUTED
u19-COMP bytes; M27 proves oracle-identical RAW; M26's 3 veto
pins already re-pinned green mid-M27 corroborating u23/u24;
test-lane-owned, zero code risk; cheapest close). G1/G3/G4 hold
via M27 (smoke PASS M10-M27; corpus gaps +R12B/E2c notes). G7
holds (M26/M27 no-dec-merge, u6t/u6u zero-code, zero merge-
pending). G9/G10/G13/G15 hold (R10 16/16 row-identical byte-
freeze; mtf green at M27; m12proof identical R10). Partials: G5
(now R4+R5 both FAIL-ENC single, DUT doubly stale for
u21/u22/u23/u24/u26; R6 owed post-M27); G6 ~91%->~92% (R10
16/16 + R12B legs + u6t/u6u queries + APIFUZZ-R4 contract-green;
open: spec answers + s313 re-probe + #53/#58 row-level/tension +
killers + M12-tension + R-R15/R-116); G8 (u23 MERGED+PROVEN
compverify-grade + LIT3 VERIFIED + g2b reverse + TOKREPEAT
CLOSED-at-merge + E2c LIVE-at-merge + F5 move; E2b/u25 +
U23-R12C/D + trailing + U23-TOKREPEAT + E1-remainder/g2b-growth
+ seq/text open; (a) still M21-DUT); G16 ~96% HOLD (R8 SPLIT +
queries filed; APIFUZZ-R4 is API-axis not fuzz-axis; spec
answers + R9 + s313 + row-level + reruns owed); G17 RED with R3
now STALER by M26/M27 (R4 owed post-M27; gaps persist + may-grow
watch; R4 GREEN filed but perf-ungraded); G18 (A1 x3); G11/G12
(+U23/U24/U26 inherit, U23-R12C/D, U23-TOKREPEAT, E2b-arb, E2c-
floor, F5-move; U21-TOKREPEAT merge-closed reproof-owed, LIT3
CLOSED-CONFIRMED out; #60 CONTRA[open] carried, R-015 narrowed
PROBABLE, R-116 executable, SQ-u6t-1/2 spec-side); G14/G19
(+u23/u24/u26, R10 0-crash)/G20/G21 RED; wall + iOS GO.

## Flush 3 (blockers + percent — task 3)

§2: 9-blocker list rebuilt (decoder P1 holds #1 as spec-answers
+ s313-reprobe + #53/#58 row-level/tension; encoder docket #2
M27-measured with R12B-PROVEN + TOKREPEAT-CLOSED + E2c-LIVE +
u25-reads-only + F5-move + g2b-growth; proof bundle #3 leads
with G2-pin-flip cheapest close + COMP-R11 + fullbattery-R6 +
FUZZDEC-R9 + s313-reprobe — M26/R10 legs DONE out). CLOSED
preamble adds M26 merge, u23-compverify-PROVEN, LIT3-VERIFIED,
COMP-R10 leg, M27 merge, TOKREPEAT-CLOSED-at-merge, E2c-LIVE-
at-merge, APIFUZZ-R4 leg, veto-pin re-green. New rank: 1 decoder
P1 (spec answers + s313 + row-level/tension + HOLDs), 2 encoder
docket (M27 counts + u25 + R11/R6 decide), 3 proof bundle (G2
pins + R11 + R6 + R9 + s313 + wrap-rerun + M12 + R4 + finals;
R10/R4/M26/M27 DONE out), 4 killers ((b) still M21-DUT, COMP-R10
166/179 direct + 45-cell R12B + 283 spots + APIFUZZ contract),
5 models (+U23/U24/U26/R12C/D/TOKREPEAT-merge-closed/LIT3-out/
E2b-arb/E2c-floor/F5-move/SQ-u6t, +#60, C11 closed), 6 G5(two-
files doubly-stale)+R-130, 7 perf (R3 STALER, R4 owed post-M27,
R4-GREEN is API-axis), 8 G19+minors (u23/u24/u26 join), 9 G20/
G21+DOCS batch (+M26/M27/R10/R4/TOKREPEAT-closed/E2c-live/LIT3/
g2b-reverse/G2-pins notes).
§3: ~91% -> ~92% (decoder ~98% HOLD on spec-answers+R9+s313
owed, encoder ~81%->~84% on R12B compverify-PROVEN + TOKREPEAT
closed-at-merge + E2c live-at-merge, verification ~87%->~89% on
R10+R4 legs, publish ~42%->~44% on M26/M27/R10/R4 filed). Basis
rebuilt: M26 merge, COMP-R10 21/21 + LIT3 + 16/16 zero drift,
M27 T5a 21/21 + T5b 18/18 + mid-round re-pins, APIFUZZ-R4
1526+400 zero-delta, FUZZDEC-R8 425->423 SPLIT, R5 18,768
classified + decode-0 + adv-4, u6t/u6u negative + queries,
CLAIMS-R3 40-PROVEN. Gate sanity 10/23 ≈ 43% lower bound ->
~92% weighted. NOT-93% guard (E2b/u25 unmerged, R11 + R6 + R9
unrun, G2 pins red, s313 re-probe, two-build battery, license
all ~0%).

## Flush 4 (done-definition — task 4)

§4 rebuilt: boxes unchecked (re-verify on final tree), per-item
(Now: …) states. GREEN: G1/G3 (M27 baselines), G4, G7 (+M26/M27
no-dec-merge, u6t/u6u zero-code; s313 + 4th-mech ride G6/G16),
G9, G10, G13 (+M27 mtf green), G15 (+m12proof identical R10).
RED-ON-PINS: G2 (M27 760/4, 4 E2c pins BY DESIGN oracle-REFUTED;
M26 3 veto pins re-pinned green mid-M27; flip to RAW-pins
re-greens). RED NARROW: G16 ~96% HOLD (R8 SPLIT + queries filed;
API-R4 is API-axis; spec answers + R9 + s313 + row-level +
reruns owed). RED PARTIAL: G6 ~92% with s313 + row-level
caveats (was ~91%), G8 (R12B proven + TOKREPEAT closed + E2c
live merge-side, u25 reads-only, E1/E2b open). RED: G5 (two
files doubly stale, single builds), G11, G12 (OPEN-guess
narrowed: R-015 pinned PROBABLE, R-116 executable, LIT3 out,
TOKREPEAT merge-closed reproof-owed, #60 new-carried), G14, G17
(R3 STALER vs M27, R4 owed; R4-GREEN is API-axis not perf), G18
(A1 x3), G19 (+u23/u24/u26, R4-R8 ~1.14M + R10 0-crash), G20,
G21. Wall+iOS GO (no new runs). Waiver log empty.

## Flush 5 (this file — DONE)

Refresh9 COMPLETE. Gates DOWN 9->8/21 hard-GREEN (G2 RED-ON-
PINS, test-owned, code oracle-confirmed; M26 veto pins already
re-greened mid-M27). No commits. Wall kept (read_file on allowed
lanes only; R11 absent not skipped; R10/R4/M27 direct; writes
to the 2 allowed files). Net: ~91% -> ~92%.
Note on G2: RED-ON-PINS this round — M27 760/4 (4 m22-shaper
E2c pins 4x8->RAW38 + 6x6->RAW42 flipped BY DESIGN by the u26
fix itself; M27 proves oracle emits byte-identical RAW on those
cells) + M26 721/3 already re-pinned green mid-M27 (m25-
shaper12 15/0 + veto 18/0, corroborating u23/u24 bytes
independently). Test-lane-owned pin flip to RAW-pins re-greens.
Zero code risk. Close path: pin flip only.
Note on u23 PROVEN: SHAPE-R12B MERGED (M26 surgical 8 edits,
u24 excluded, zero logic edits) + PROVEN compverify-grade
(COMP-R10 independent 21/21 pins+legs on frozen M26 + vetoes/
extras/freeze, 16/16 zero drift). LIT3 VERIFIED (15/15 accepts,
identical wherever oracle frames COMP — extrapolation risk
CLOSED). LEAD-[1,1] VERIFIED (6/6 ident, red pins refuted).
g2b reverse style delta CONFIRMED (S5.9.a both-valid, both legs
exact both directions). R9 V-intr2/V-adj CORRECTION adopted
(TIER-2 gate n26 vs n28, different cell from vetoadj flip).
Note on TOKREPEAT CLOSED: M27 T5a 21/21 IDENT (was 9/21 at
M25/R10-DUT) with 12/12 flips lane-EXACT (lead1 26->25, solo
modes-only 24, len 27->26, esc 31->30) + frozen 9/9 + modes pins
+ siblings frozen. Merge-proof grade (transient probes, rm
after); compverify re-proof owed R11. Both-valid class
eliminated for merge-7. U23-TOKREPEAT watch carried (unobserved
in R12B corpus: zero COMP/COMP non-ident cells).
Note on E2c LIVE: M27 T5b 18/18 pins at oracle sizes (F1/F2/F3/
F4/F6/F5) + SELF/ACCEPTS/p_dec_o + ident 15/18. F6 n33 KEPT
COMP27 (veto correctly spares keep-gate pass). F5 x3 NONIDENT =
E2b->E1 class move (count-neutral ENC_DIFF, both legs exact;
oracle packing needs Apple-parse cells, u25/E2b-lane owned).
Racer timeline (09:20->09:31 sweep caught by unit, revert+
reapply verbatim) filed as merge-integrity proof, not risk.
Census (E2c-120 ident count + E1 growth) owed R11/R6.
Note on APIFUZZ-R4: GREEN contract on M25 (1526 lib + 400 CLI
zero-delta, M17 reach preserved, B12 80/80 shape-equal, END-cut
standing flag, empty-input artifact). API/CLI-axis only — does
NOT advance G17 perf (PM STATIC, O5 open, enc-2x unmeasured) or
G16 fuzz (different population from FUZZDEC pools). SHAPE-R12
unobservable through battery = coverage boundary, not defect.
Note on Adv-s313-4: R5 adv 0->4 mc+2-wrap over-accept on M22
DUT (M23 u6r landed AFTER DUT). Pending-reprobe posture HELD:
likely closed, NOT proven — re-probe on post-M23 binary decides
(standalone or in R6). Do NOT cite as open-on-HEAD or closed.
Forge-only shape; full-tier decode unaffected; NOT a fuzzdec-
pool row. R10 + R4 add no s313 legs (no wrap rerun either).
Note on u6t/u6u negative: u6t FINAL (NO v2 4th-mech for e00
REV-8; slack complete for its class; SQ-u6t-1 + SQ-u6t-2 filed;
zero code, compile OK) + u6u FINAL (R5 Class A closed by landed
u6r arm, discriminator proven; zero code). Never-guess held.
Carried P1s need spec-side answers (+ FUZZDEC-R9 after next dec
merge).
Note on #53/#58 tension standing: COMP-R10 covers 179+E2a+
shaper+shapesuf+sliver8+e00za+shaper12+shaper12b only — wrap
probes NOT rerun (same as COMP-R7 §5 + COMP-R8 + COMP-R9).
Verdict credits ONLY M23 T6 7/7 merge-proof; compverify-grade
7/7 + oracle cross-legs still owed in a decode round (#58 u6r
likewise LANE-ONLY until legs run). R11 is the queued close.
Note on claims: R3 counts HELD (40/17/11/7) — u23/u24/u26
postdate R3 (no R4 auditor yet). Verdict grades u23-PROVEN
(compverify-grade) + TOKREPEAT-CLOSED (merge-proof) + E2c-LIVE
(merge-proof) direct from M26/M27/R10, not claims second-hand
(same pattern as R8's u23 note).
Triage 19-open reconciled: 0 P0, 3 P1 (REV-e00-8 + ZA-mut-415,
both R8-confirmed post-u6q, u6t-negative + queries filed, +
Adv-s313-4 pending-reprobe) + encoder docket (E1 + E2b-459/u25
+ E2c-120/live + E-B2-gen + ENC-PARITY + TOKREPEAT-closed +
R12B-proven; E2a DOUBLE-CLOSED, u21 compverify-PROVEN, u23
compverify-PROVEN) + 1 test-pins (M27 4 E2c pins BY DESIGN;
M26 3 veto pins re-greened) + 1 rerun bundle (R11: u24/u26
census + wrap-probe rerun + M12 re-probe; R6; R9) + models
(+U23/U24/U26/R12C/D/E2b-arb/E2c-floor/F5-move, -LIT2/LIT3,
TOKREPEAT merge-closed, +#60) + batch-7 carry as verdict
blockers 1-9.
Top risks: SQ-u6t-1/2 spec answers, s313 re-probe, #53/#58 row-
level rerun (+tension), E1/E2b/E2c census (fullbattery-R6), u25
merge + COMP-R11 (TOKREPEAT re-proof + E2c count + F5 move),
FUZZDEC-R9, E2b arbitration, seq/text general 0%, killers,
models (+C-NEW1 docket), G2-pin flip (cheapest), G5 two-build,
PERFMUST-R4 (enc-2x may-grow check), re-audit, license/docs.
Live-misdecode class stays GONE on valid cells (R4+R5 valid-
DIFF 0 + R8 valid 2240/2240 + R10 e00/ZA 283 row-identical +
R4 API 1526+400 zero-delta); fixes land fail-closed (u6r
refuse-arm, u6q overlong-refuse/slack-accept per oracle, u26
veto fail-safe RAW, u6t/u6u zero-code never-guess).
