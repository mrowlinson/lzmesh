# VERDICT-R37 — DEF-2 FLIP (full in-wall chain Q23->Q27 + spec-bar + R113-row intake; R36-basis; 11/21 HOLD, DEF-2-FLIPPED, ~98%)

Date: 2026-09-18. Wall: verdict-lane. Reads (8 items):
VERDICT-R36.md full DIRECT (R36: 11/21 HOLD 0-flips ~98%;
DEF-2-HOLD on 3 blockers: bar-unstated + Q23-Q26-out-of-
wall + tension/(10,k)/6+/8; R34-carry-x4-upheld; P66-
RECORDED; R111/R112-row-folded; ends-L5112) + U34-Q23-LOG
full DIRECT (Q23: row-(a)-SELECTABLE 8/8 tc1 B-exact +
row-(b)-REFUTED-as-universal 11/12 non-emit + comparison-
REACHED 1B/4zero/7small + 67 refutation shapes 8-74 +
f37-lone-emit-owed) + U34-Q24-LOG full DIRECT (Q24: row-
(a)-CONFIRMED 30/30+178/178 26 cells + row-(b)-6/6-new-
non-emit-combined-17/18 + first-(9,4)->8 + locus-not-
lane1-fixed + draft-row-text) + U34-Q25-LOG full DIRECT
(Q25: GATE-REFINEMENT tc<=2 681/681 clean + LOCUS-PINNED
692 lanes flat + lastL9-ROW-COMPLETE + f37-EXPLAINED-
tc2 + band-sub-rule-13/13-small-n + final-row-text) +
U34-Q26-LOG full DIRECT (Q26: VERIFIED 750/750 tc<=2
clean + E1/E2/E3-PASS + pool-rule-786/786 + band-
extension-tc5/7-TENSION-vs-Q25 + patch-text + (10,k)-
0/1537) + U34-Q27-LOG full DIRECT (Q27: HOLDS 483/483
emit 3864-lane-trials 0-violations + E-ODD/E-BND/E-SAT-
PASS + tension-STANDS + lastL10-0/2050 + tok-RAW-f235)
+ SPECFINAL-v3 S5.6/R-058 DIRECT (bar-source: U3/GATE-
OPEN quote + RULE-PADHI + R-058; rest of spec carried
as background, never graded) + MAILBOX.md tail DIRECT
(L5050-5115: R92..R113 rows; R113-NEW-vs-R36; file ends
L5115). FORBID honored: no base search, no main LZMESH,
no evidence, no .c. No commits.

Basis: R36 11/21 0-flips ADOPTED whole. THIS round grades
DIRECT-IN-WALL: Q23+Q24+Q25+Q26-DEF-2-chain (R36-blocker-
2 CLOSED) + spec-flip-bar (R36-blocker-1 CLOSED) + R36-
blocker-3 disposition (tension/(10,k)/6+/8/(9,k)/tok-
RAW each CLOSED-or-SCOPED) + DEF-2-FLIP + R113-row-
intake + R112-A129/P66-unsat-CONFIRMED-resolved + R34-
carry-upheld + #107-carry + #108-PASS-42/42 + G21-80/20-
HOLDS. Bodies out-of-wall (R35-body-beyond-R36-record,
P64/P65/P66-bodies, XWALL-R63/R71..R79-bodies, A117..
A130-bodies, REFRESH106..113-NOTES, #107-zone-start,
#106-zone) graded carry-fidelity + cross-convergence
ONLY, never beyond grade.

## 1. Flip bar (quoted from spec — R36-blocker-1 CLOSED)

S5.6 L589-604 DIRECT: "Rule: S5.6.b pads-zero is REFUTED.
RULE-PAD1: for k=8L-C>0, pad bit 0 ... MUST be 1 iff lane
suffix-assigned ((distc>=8) OR (lane<distc)), else 0 ...
RULE-PADHI (L00 path): remaining pad bits follow
B-TAB(lastL,k): (7,6)->32 (7,7)->96 (9,4/5/6)->8 (9,7)->72
(10,4/5)->8 (10,6/7)->40 ... OPEN (MINOR U3/GATE): B-hi
gate = L00-path XOR distc=0 unresolved (non-L00 distc=0
unobserved anywhere). Implementer: gate on L00 path; run
the U3 discriminator (non-L00 distc=0 hunt) before
claiming generality."
R-058 L1087 DIRECT: "R-058 [MINOR/M]: non-L00 distc=0
discriminator (pads gate)."

BAR (verdict-grade paraphrase, merger decision): U3/GATE
flips iff (i) the U3 discriminator (non-L00 distc=0 hunt)
has RUN with pads==B-TAB-vs-0 comparison reached; (ii)
row-(a) SELECT rides >=500-scale zero-miss emit-path
evidence; (iii) row-(b) universal is REFUTED (non-emit
dominant + gate non-functional off-path); (iv) every
open edge is dispositioned INSIDE the certified scope
(SELECT-guard vs PROBABLE-band vs UNTESTED-fail-closed).
Bar-source: spec, in-wall, quoted verbatim above. Bar-
absent NO LONGER TRUE.

## 2. Q23->Q27 DIRECT grades (R36-blocker-2 CLOSED)

Q23 GRADED-DIRECT: row-(a)-SELECTABLE (8/8 tc1 listed
lanes B-exact U-u128-f0..f7 lane1 (7,6) P=32; other lanes
clean-zero) + row-(b)-REFUTED-as-universal (11/12 non-L00
multi-token listed lanes non-emit: 4 exact-0 + 7 small) +
comparison-REACHED (1 B-exact f37 / 4 zero / 7 small-
neither) + 67 refutation shapes 8-74 + same-(lastL,k)->
different-P (7,6)->{0,1,3,16} (7,7)->{0,1,65,96} + f37-
lone-emit-owed + PAD1-tc/L00-scoping. Calibration: 1099
encodes rt-ok, 98 TRUE-parsed, Kraft exact, replay 98/98,
bulletproof 20/20. Q23-FILED-CONFIRMED.

Q24 GRADED-DIRECT: row-(a)-CONFIRMED (30/30 listed exact:
(7,6)->32 x15 (7,7)->96 x14 (9,4)->8 x1; 178/178 unlisted
zero; 26 cells 5 textures; locus incl lane0) + row-(b)-
CONSOLIDATED (6/6 new non-emit 4 SMALL + 2 ZERO; combined
Q23+Q24 17/18 non-emit, sole f37, recurrence 0/6) + new-P
{48,6} + codebook-repro-48/48 + 42 shapes 75-116 + draft-
row-text (tc==1 guard; SUPERSEDED by Q25 tc<=2). Machine:
fresh decoder, 73/73 replay, PAD1 406/406 tc<=2.
Q24-FILED-CONFIRMED. NOTE: Q24 "sole emitter = tc=2"
EXPLANATION rides Q25 (Q25 S6), adopted Q24-log-S6-cite.

Q25 GRADED-DIRECT: GATE-REFINEMENT (emit path tc<=2, NOT
tc==1: 681/681 clean, 689 listed + 4759 unlisted, 0 miss,
tok-RAW+REPEAT alike; smear tc>=5 57/57; tc3/4 band 11/13
smear 2/13 clean both nff=1, sub-rule 13/13 small-n) +
LOCUS-PINNED (692 listed lanes flat 68-101/pos + 3 matched
pairs lane0-vs-lane1 same-P) + lastL9-COMPLETE ((9,4)x3
(9,5)x1 (9,6)x2 (9,7)x4 ALL exact; unlisted (9,0/1/2/3)
x18 zero) + f37-EXPLAINED (unrecorded tc=2, residue
CLOSED-not-open) + lastL10-0-lanes + B-mimicry noted
(smear 32/96 on UNLISTED lanes x2) + final-row-text.
Machine: 1090 encodes, 751 TRUE-parsed, Kraft exact all,
PAD1 0 violations. Q25-FILED-CONFIRMED.

Q26 GRADED-DIRECT: VERIFIED independent (990 fresh encodes
own seeds; 750/750 tc<=2 clean: 524 listed + 5476 unlisted
0 miss; locus flat 57-77/pos + 3 NEW pairs; lastL9 x3+
per key; 4 fresh B-mimicry) + E1/E2/E3-PASS (pairs / lastL9
/ tc2-boundary incl nff-irrelevance 41/41) + E4/E5a/E5b-
PASS (tc>=8 smear / tc3/4-clean-nff1 5/5-pooled / tc3/4-
smear) + NEW-E5c (3 tc5/7+nff1 CLEANS clean-by-zero, NO
listed-emission above tc4) + TENSION-FLAGGED (Q25 24+
tc>=5+nff<=1 smears conflict iff any sit tc5-7; apply MUST
recheck) + pool-rule-786/786-exact + patch-text-filed +
(10,k)-0/1537 + PAD1-GAP + cal-caveat (Q25 seeds unreplay-
able; structural validation instead: k-gate 6288/6288,
Kraft all, B-TAB reproduces). Q26-FILED-CONFIRMED.

Q27 GRADED-DIRECT (R36-adopted, reconfirmed HERE): HOLDS
(630 fresh, 483/483 emit clean: 473 listed + 3391 unlisted,
3864 lane trials 0 violations, breaking-vector NONE,
>=500 gate EXCEEDED 26%) + E-ODD/E-BND/E-SAT-PASS +
locus-(7,.)-flat + 6 fresh pairs + tok-RAW-f235 (Q26-gap-3
CLOSED) + band-11-cells-fit-pool-rule + tc>=8-19/19-smear
+ tension-STANDS + lastL10-0/2050. Q27-FILED-CONFIRMED
(stands).

POOLED (verdict-computed from DIRECT logs): emit-path
tc<=2 = 1948 cells (8+26+681+750+483), 1724 listed B-exact
(8+30+689+524+473), 13804+ unlisted zero, 0 MISSES.
Row-(b): Q23 11/12 + Q24 6/6 (comb 17/18) + Q25 70 tc>=3
+ Q26 27 smear + Q27 9 band + 19 tc>=8 smears; non-L00
(7,6)->{0,1,3,4,6,16,48} (7,7)->{0,1,65,96} non-functional.
Locus: 3 rounds flat + 12 matched pairs. lastL9: pooled
x3+ per key ALL exact + unlisted-9 ALL zero. f37: EXPLAINED.

## 3. JUDGMENT — DEF-2 gate: FLIP (R36-blocker-3 dispositioned)

R36-blocker-1 (bar): CLOSED §1 (spec-quoted, in-wall).
R36-blocker-2 (Q23-Q26): CLOSED §2 (all DIRECT).
R36-blocker-3 edges, each dispositioned:
- tc5/7-tension: STANDS but lives ENTIRELY inside the
  PROBABLE band (3..7+nff), NEVER inside the tc<=2 SELECT
  (no listed-emission clean above tc4 anywhere). Flip
  scope EXCLUDES the band from SELECT. Apply-lane recheck
  of Q25's 24+ tc-split still OWED — blocks ONLY band-text
  broadening, never the flip. DISPOSITIONED.
- (10,k): 0 lanes over 2050 combined; patch text carries
  UNTESTED + fail-closed implementer instruction. S5.6's
  (10,.) B-TAB rows stay SPEC-UNTOUCHED (no hunter leg
  either way; decoder-ignores-pads + encoder-must-emit
  unchanged). DISPOSITIONED (carve-out, not blocker).
- 6+/8 saturation: ceiling 5/8 over 483 emit cells, rate-
  consistent (~12% per-lane -> E[#5/8]~0.5, obs 2); row-(a)
  is per-lane CONDITIONAL, saturation-independent. NOT a
  row-(a) threat. DISPOSITIONED.
- (9,k) in-round-sparse (Q27 gap-1): pooled x3+ per key
  exact + unlisted-9 zero across Q24+Q25+Q26+Q27, same
  measurand, independent seeds/decoders — Q27 log itself
  rests flatness on the pools. CLOSED-BY-POOLING.
- tok-RAW tc2 single: Q25's 4 + Q27 f235 = 5 vectors,
  R36-graded gap-3-CLOSED-DIRECT. CLOSED.
- multi-HUF/dist exclusions: OUTSIDE patch scope (lit-HUF-
  only single-COMP); chained-substream extension owed as
  decoder work, never a DEF-2 leg. DISPOSITIONED.
- Q24 tc==1 vs Q25 tc<=2 guard: Q25 SUPERSEDES (681-cell
  basis + Q26/Q27 reconfirmation); Q24 draft text retired,
  Q24 NUMBERS stand. DISPOSITIONED.
- Q26 cal-caveat (no Q25 seed replay): structural
  validation (k-gate/Kraft/B-TAB-repro) + Q27 same-
  structure reconfirmation; independence is a STRENGTH
  (3 fresh decoders agree). DISPOSITIONED.

Bar-check: (i) discriminator RUN, comparison REACHED (Q23
1B/4zero/7small + Q24 ZERO-side x2) — MET; (ii) >=500-
scale zero-miss (Q27 630 fresh EXCEEDS + pooled 1948/0) —
MET; (iii) row-(b) universal REFUTED (pooled non-emit +
non-functional gate + smear/B-mimicry mechanism) — MET;
(iv) open edges dispositioned inside scope — MET §3.

FLIP-DEF-2: SELECT row-(a) [few-token emit gate tc<=2,
B-TAB (7,6)->32 (7,7)->96 (9,4/5/6)->8 (9,7)->72, locus-
free] + REJECT row-(b) [distc==0-alone universal] +
LOCUS-RULE [pure function of (lastL,k)+gate] + BAND-
PROBABLE [3..7+nff, tension-flagged] + (10,k)-UNTESTED-
FAIL-CLOSED. U3/GATE-OPEN -> RESOLVED-verdict-grade;
R-058 -> CLOSED-verdict-grade. Spec EDIT owned by apply
lane (patch text Q26-S4 + Q25-S6 as filed basis); verdict
certifies the DECISION, never the keystroke. DEFS-cert
rides apply-lane acceptance (never pre-claimed).

## 4. Since-R36 grades

- R113-row (L5114-5115 direct HERE — first-hand intake-
  verify, NEW-vs-R36): A129-CLOSED (R110-SOUND + R111-
  SOUND + R35-HOLDS + R34-CLOSED-22nd + 0-faults-6-INFO +
  #108-PASS-42/42) + A130-CLOSED (R111-SOUND + R112-
  scoped-out-SUPERSEDED-by-R112-FILED + R35-HOLDS + R34-
  23rd + 0-faults-6-INFO + #108-PASS-42/42) + P66-CLOSED-
  DIRECT (NO + NO-11/21-zero-flips-vs-P64 + XWALL-R63-fold
  + #108-R106..R110 + #108-STAGED-CARRIED + #107-CARRIED +
  P64-ADOPTED + G21-80/20; 1837 lines DIRECT) + XWALL-R79-
  INTAKE-CLOSED (R76-delta + P56-LANDED-fold-DIRECT-FIRST-
  NEW-resolves-R76-P56-unsat + R82-NEW-A83/A84 + R34-carry-
  3rd + XWALL-R44-STAGED + R77/R78-scope + tails + queue +
  checklist-1-8). Split 4+0 zero-unsat. Intake-verify ONLY;
  grades owed next (A129/A130-record-checks + P66-grade +
  R79-grade). R113-ROW-FOLDED.
- R112-unsats CONFIRMED-resolved (R36-row-resolved + R113-
  landed-converge): A129-body-landed (277 lines) + P66-
  body-landed (1837 lines) — R36's storm-timing-no-fault
  call VINDICATED. Verdict-immune.
- R88..R113 rows: chain-verified intact HERE (splits match
  closes, append-only, staging untouched, file ends L5115).
  R34-window-CLOSED upheld R88..R113 (rounds 5th..25th via
  R35/R113-record); R35-CONVERGENCE-HOLDS upheld every row.
  R34-CARRIED-UNSAT-via-R35 (never graded, never cite
  contents; window CLOSED-BY-SUPERSEDE).
- #107 (carried second-hand via R92..R113-row-records
  converging, no fork): REMAINS-latest-refresh (R36-record
  + R113-#107-INTACT-TAIL). Direct reverify owed next
  wider-allow. #107-CARRIED (carry rides #107 grade).
- #108-staging (carried second-hand via R92..R113
  converging, no fork): queue-5 INTACT (P35/P36-CLOSED +
  R33-CLOSED + XWALL-R31-STAGED + A72-STAGED-UNSAT).
  #108-PASS-5/5+42/42 (queue-5 + R70-R113 rows all present,
  splits match closes, append-only, file ends L5115).
  Staging-NOT-refresh. Grades owed next (queue-5 + R70-
  R113 closes ride NEXT staging).
- G21: 80/20-HOLDS-DECLARED-ACTUAL (P66-80/20 + R113-80/20
  reconverge, no fork). Next formal refresh declares 81/20.
  Never cite 79-or-earlier as current.
- M39 freeze: RE-CORROBORATED second-hand (tree UNMOVED
  via R113-carry; zero port-tree legs). Carried, never
  re-graded.

Counts: folds 6 direct (Q23+Q24+Q25+Q26 + spec-bar + R113-
row-intake) + DEF-2-FLIP + R112-unsats-confirmed + R34-
carry-upheld + G21-80/20-declared.

## 5. Verdict table — 11/21 HOLD + DEF-2-FLIPPED + dispositions + pins

GO (11, 0 flipped): G1 GO HOLDS + G2 GO HOLDS (T5-
EXTENDED caveat + pins still owed) + G3 GO HOLDS + G4
GO-STALE HOLDS + G6 GO HOLDS (§3-pins qualifier) + G7
GO HOLDS + G9 GO HOLDS + G10 GO HOLDS + G13 GO HOLDS +
G15 GO HOLDS (o79-guard MANDATORY; 62880B gap persists)
+ G16 GO UNQUALIFIED HOLDS + wall GO HOLDS + iOS GO
HOLDS (CAVEAT-A/B + u32-fire-ENC + u18-cap owed).
Joins: Q23/Q24/Q25/Q26-row-folds + spec-bar + R113-row-
intake lane-side-recorded, zero new verdict-graded
emission legs.

NO-GO (10, all HOLD): G5 NO-GO HOLDS, NARROWED-FURTHER
(blessed-run + decisions + full-battery still owed =
publish hard-blocker) + G8 NO-GO partial HOLDS, UP-in-
red + G11/G12/G14/G17/G18 NO-GO HOLD (carry; zero
legs) + G19 NO-GO HOLDS, UP-in-red + G20 NO-GO HOLDS
(B1 owner-decision blocks all) + G21 NO-GO HOLDS,
80/20-DECLARED (merger applies R33-block + R35-block +
R66/R67 + A70..A130 + P41..P66 + XWALL-R36..R79 +
#106/#107 + R70..R113; next refresh declares 81/20;
#108-staging owns queue, NOT the declaration).

DEF-2 (u34 definition gate, NOT a G-gate): FLIPPED
(SELECT-row-(a)-tc<=2 + REJECT-row-(b)-universal +
locus-rule + band-PROBABLE + (10,k)-UNTESTED-fail-
closed; U3/GATE-RESOLVED + R-058-CLOSED verdict-grade;
spec-edit + DEFS-cert ride apply lane). 11/21 count
UNCHANGED (definition-gate flip, never a G-flip).

Counts: GO 11/21 + wall + iOS; NO-GO 10/21; G-flips 0;
DEF-2-FLIPPED. Percent: dec99/enc94/ver99/pub55 carry.
Headline ~98% HOLDS (NOT 99%: R36 oweds + R113-notes-
body + R71..R79-tails + apply-lane-DEF-2-edit still owed).

F/I-dispositions:
- R112-A129/P66-UNSAT-1st: CONFIRMED-RESOLVED (bodies
  landed + R113-row-fold above; R36 storm-timing-no-fault
  VINDICATED). Verdict-immune.
- R113-zeros-unsat: RECORDED (all LANDED; A131/P67-owed-
  next-never-pre-staged). Verdict-immune.
- R69-F1..F7: DISPOSED-R33 (never re-open). R62-F1..
  F6: DISPOSED-supplement. R63..R68-F: CARRIED
  (bodies out-of-wall; disposition rides next full
  verdict). R34-F: NONE (no body, no F-list; unsat-
  carry stands in its place). 13/13-count-pin: STILL
  UNPINNED, verdict-immune.
- DEF-2 edges (band-tension/(10,k)/6+/8/multi-HUF):
  DISPOSITIONED §3 (never cite as refuted, never cite
  as flip-blockers-post-R37).

Tail pins still owed:
SATISFIED-HERE (struck): Q23/Q24/Q25/Q26-row-folds +
spec-bar-quote + DEF-2-FLIP + R113-row-intake + R112-
unsats-confirmed + #108-PASS-42/42 + G21-80/20-declared.
OWED (R36's 15 minus pin-13-satisfied + 2 new):
1.-12. R36-pins-1..12 CARRIED (= R35-pins-1..12; P56-
  grade newly satisfiable via R111-row + R79-P56-landed-
  fold — still owed next).
13. R36-pin-14 CARRIED (R111/R112/R113-notes-bodies +
  R71..R79-tail-grades + A117..A130-record-checks +
  P59..P66-grades — owed next-verdict/audit/probe).
14. R36-pin-15 CARRIED-advanced (A130-body LANDED via
  R113; now A131/P67-body-or-1st-round-carry-owed-next-
  never-pre-staged).
15. DEF-2-APPLY packet (spec-edit per Q26-S4/Q25-S6 patch
  basis + DEFS-cert + Q25-24+-tc-split recheck for band-
  broadening + (10,k)-hunt-or-accept; owed apply lane,
  verdict-grade decision stands regardless).
16. P66-grade + R79-grade + A129/A130-record-checks (owed
  next-verdict/audit; R113-row closes ride NEXT staging).

## 6. Reruns-owed R37 (priority order; extends R36 §4)

1. §3-PINS (4: N4-formal + N5 + N8/F2 + twin-blessed).
   Follow-ups, never re-opening. TOP-pins.
2. NEXT-VERDICT FULL (owns full OWNS-docket R36-§4-2 +
   Q23/Q24/Q25/Q26/Q27 + DEF-2-FLIPPED-record + R68..R79 +
   A87..A130 + P57..P66 + #107-window + R84..R113-
   row-records + 13/13-pin-basis + full re-derive).
   GRANTS (full tmp/ paths): R37-grants = R36-grants
   + U34-Q23/Q24/Q25/Q26/Q27-LOGS + REFRESH84..113-
   NOTES + A87..A130 + P57..P66 + XWALL-R46..R79 +
   #108-staging/audits + #109-when-filed to verdict allow.
3. Q11-CONSUME parse remainder (UNCHANGED-NARROWED;
   Q23..Q27/P66/R113 add ZERO emission-conclusion
   legs; enc-merge NO-CLAIM carried).
4. R1/R2/R3/PINSET-DIRECT -> G19 REAL + G2 banked
   (verdict-grade folds ride item-2).
5. Q15-ROUND probe half (NOW-SATISFIABLE-post-GREEN;
   DEF-2 legs are NOT Q15 legs).
6. NEXT-AUDIT FRESH = number-TBD (coordinator
   confirms; triage-A72..A130-numbers-do-NOT-
   advance-numbering. OWNS: R113-notes-grade +
   A117..A130-record-checks + R71..R79-tail-checks +
   P59..P66-checks + P66-count-convention-check +
   R36-§4-item-6 docket carried + Q23/Q24/Q25/Q26-
   record-checks).
7. Post-R11 confirmatory (carry R36-rerun-7 + Q23..Q26-
   recorded + DEF-2-FLIPPED + R113-row).
8. Publish? NO (NARROWED-further + R37-block: P0-
   blocker CLEARED; DEF-2-CHAIN CLOSED (was R36-block);
   REMAIN emission-grades-lane-RECORDED + H2/H3-parent-
   side + SPECAMEND-v3-N4-evidence+N5 + twin-blessed-
   owed + R34-carry + DEF-2-apply-edit; iOS-DROPS-OUT;
   B1+B5 gate. Next refresh per A48-F5-extended + R67/
   A70..A130/P41..P66/XWALL-R36..R79/#106/#107/
   R70..R113.)
9. Carries: M38/M39-commit PARENT-OWED + #108-
   staging-NOT-refresh (queue-5 + R70-R113 audits
   ride NEXT staging) + R34-CARRIED-UNSAT-via-R35
   (window CLOSED-BY-SUPERSEDE) + P-ordering
   UNASSERTED-except-asserted-chains (R36 chains +
   P65-vs-P66 UNASSERTED; P66-correct-at-P66) + R56-§
   absent + v3-adopt-N4-evidence+N5 parent-side + H53-
   owns-next ADVANCED (+R66/R67 +A70..A130 +P41..P66
   +R70..R113 rows queue; packets unfiled; additive
   H38..H53; merger applies) + H57..H65-record
   (packets unfiled; H66-follows-H65; merger applies)
   + H54-TBD-after-H53 + R57-F4-brief-nit + 739-
   accounting + u34-bar + T5-EXTENDED + COMP-R10 +
   solver/P2->P4 + L0+v2 (e00 LANE-OUT) + wrap #53/#58
   + M12 (ONLY M23-T6-7/7) + pins batch (TC1/trailing/
   R10/R11/R12 + iOS-absolute + u18-cap + R14-pins +
   L106-corrected-at-u34) + Q7 + N1-MAP-bytes-double-
   check + OBS-N3-1 + S3.13-re-proof + budget-cap +
   perf/docs/license + cleanup HELD (0 freed).

## 7. Scope / staleness / never-cites

- Scope: verdict-grade HERE covers Q23/Q24/Q25/Q26-row-
  folds-DIRECT + spec-bar-quote + DEF-2-FLIP + R113-row-
  intake + R112-unsats-confirmed + R34-carry-upheld +
  #107-carry + #108-PASS-5/5+42/42 + G21-80/20 ONLY. R36
  carried (never re-graded). All other bodies carried via
  convergence (never direct, never beyond grade).
- DEF-2: cite DEF-2-FLIPPED (SELECT-(a)-tc<=2 + REJECT-
  (b)-universal + band-PROBABLE + (10,k)-UNTESTED) ONLY.
  Never cite DEF-2-as-G-gate / 12/21 / flip-as-spec-edit /
  DEFS-cert-closed / band-as-SELECTED / (10,k)-tested /
  6+/8-probed / tc5/7-resolved / Q24-tc==1-as-current /
  brief-as-evidence.
- G21: 80/20-ACTUAL (next refresh declares 81/20).
  Never cite 79-or-earlier as current mailbox /
  audits-as-declaring / 81/20-as-current.
- R34: never cite R34-body / R34-graded / R34-
  contents / R34-F; cite R34-UNSAT-carry-via-R35
  ONLY. VERDICT-R34-distinct-from-XWALL-R34-never-
  conflate. VERDICT-R36/R37-distinct-from-XWALL-
  R36/R37-never-conflate.
- Never cite: P0-closed-bare / R8-pins-waived / N5-
  accepted-bare / second-vendor-done / twin-blessed
  / G5-closed / 99%-bare / u34-closed / R4-as-merged-
  tree / enc-merged-bare / M39-closes-u34 / merged-
  as-GREEN-sequenced / T5-waived / B3-graded / B6-
  graded-bare / R7-closes-G19 / v3-adopted-formal /
  v2-superseded-bare / SPECAMEND-closed / spec-final-
  closed / N4-formal-CLOSED-bare / N2-closed-without-
  testlane-pin / N2-GAP1-open / G8-verdict-graded /
  P59..P66-graded-HERE / R71..R79-graded-HERE /
  A117..A130-graded-HERE / R113-notes-graded-HERE /
  #108-as-refresh / audits-as-refresh / inverted-P0-
  direction (R37-ERRATUM governs) / G16-with-pools-
  legs / wrap-proven / 469-as-leg / floors-unprobed /
  scope-ruling-gating / P66-unsat-as-current / 513-
  or-1492-or-1837-count-bare.

READS: 8/8 hit (R36, Q23, Q24, Q25, Q26, Q27, SPECFINAL
S5.6/R-058, MAILBOX tail L5050-5115). 1 write (this
file). No LZMESH/contact. R37-CLOSED.
