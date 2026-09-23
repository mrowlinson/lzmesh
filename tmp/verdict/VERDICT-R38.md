# VERDICT-R38 — Q28 GAP-CLOSURE GRADE ((10,k)->SELECT + band-pool-rule ADOPTED/tension-RESOLVED/PROBABLE-held; R37-basis; 11/21 HOLD, DEF-2-EXTENDED, ~98%)

Date: 2026-09-18. Wall: verdict-lane. Reads (4 items):
VERDICT-R37.md full DIRECT (R37: 11/21 HOLD 0-flips ~98%;
DEF-2-FLIPPED on spec-quoted-bar + Q23-Q27-DIRECT-chain;
(10,k)-UNTESTED-fail-closed + band-PROBABLE-tension-flagged
carve-outs; R113-row-folded; ends-L5115) + U34-Q28-LOG full
DIRECT (Q28: (10,k)-CLOSED-exact 556 lanes 0 viol + band-
CLOSED-pool-rule 289 cells 0 exceptions tension-RESOLVED-
Q26-side + row-(a)-HOLDS 481 cells + row-(b)-HOLDS 162/162
+ tc7+nff1-flagged) + PUBLISH-R73 full DIRECT (P73: NO-GO
0-flips-vs-P70; P70-ADOPTED + R70-docket + R117-row-fold;
ends-L5127) + MAILBOX.md tail DIRECT (R114-L5117/5118 +
R115-L5120/5121 + R116-L5123/5124 + R117-L5126/5127 +
R118-L5129/5130; file ends L5130). FORBID honored: no base
search, no main LZMESH, no evidence, no .c. No commits.

Basis: R37 11/21 + DEF-2-FLIPPED ADOPTED whole. THIS round
grades DIRECT-IN-WALL: Q28-gap-closures ((10,k)-exact +
band-pool-rule vs the R37 §1 bar, direct reading) + P73-
fold + R114..R118-row-intake + #107-carry + #108-PASS +
G21-80/20-HOLDS. Bodies out-of-wall graded carry-fidelity
+ cross-convergence ONLY, never beyond grade.

## 1. Q28 GRADED-DIRECT

(10,k)-EXACT (Gap-1): 556/556 fresh emit-path (tc<=2)
lastL=10 lanes exact, 0 violations: (10,4)->8 x68 (10,5)->
8 x73 (10,6)->40 x77 (10,7)->40 x57 (10,0/1/2/3)->0 x281
(k=0 vacuous); P-value sets singleton per key; x3 vectors
per key filed (distinct cells, showcase28.txt). Locus flat
(every key hits all 8 lanes, counts filed S2) + 4 same-
cell same-key pairs. Independent band-path confirmation:
band nff<=1 cells conform to same values, band nff>=2
cells smear them ((10,7)->100/65/64 (10,6)->42 (10,4)->
3/4) — same physics as (7/9,k). Matches SPEC-UNTOUCHED
candidates exactly (zero spec tension).
BAND-POOL-RULE (Gap-2): 289/289 fresh band cells, 0
exceptions: nff<=1 -> clean 48/48 (tc3/4 36/36, tc5/6
12/12), nff>=2 -> smear 241/241 (tc3/4 120/120, tc5-7
121/121). Crux x12 tc5/6+nff1 CLEAN filed by cell (7
texture-chunks; 7 with zero (10,k) lanes = verdict
candidate-independent, NO circularity with Gap-1). Q25's
24+ tc>=5+nff<=1 smears contradicted 12-0 fresh (+ Q26's
3 -> 15); tc-split alternate (tc>=5 always smears)
REFUTED; nff is the discriminator, tc bounds the band.
x3 vectors per class filed, full 8-lane tables.
ROW-(a)-HOLDS: 481 fresh emit cells x8 = 3848 lane trials
557 listed-exact + 3291 unlisted-zero ((10,k) incl), 0
violations. ROW-(b)-HOLDS: tc>=8 162/162 smear, 0 clean;
no listed-emission clean above tc6; no clean above tc4
except the 12 band-rule cleans. Breaking vector NONE.
CALIBRATION: fresh decoder decode28.py (own, from Q27-log
S1 + SPECFINAL S3.3/S3.5/S3.7/S3.8) + fresh seeds f3000+
(1580 encodes, 1580/1580 rt-ok, 932 TRUE-parsed, Kraft
exact all, k-gate exact all 7456 lanes, 0 decode fails) +
selftests T1/T2/T3 PASS + 12/12 Q27 vectors reproduced
lane-exact. 4th independent decoder agrees (Q25/Q26/Q27/
Q28). Q27-E-ODD-prose-erratum RECORDED (f0/f1/f3 not
f0/f1/f2; verdict-unaffecting under either reading).
RESIDUALS (flagged-not-gated): tc7+nff1 0 lanes combined
Q25-Q28 (37 fresh tc7 cells all nff>=2; interpolation
covers) + saturation ceiling unrecomputed (D-cells run
5-6 listed routinely; apply-lane census if needed) +
multi-HUF/dist scope-excluded + A3/A4-u256-RAW texture
note (hunter-internal). Q28-FILED-CONFIRMED.

## 2. JUDGMENT — (10,k) PROMOTE / band ADOPT+HOLD (vs R37 §1 bar)

R37-bar (carried, quoted R37 §1): SELECT rides >=500-
scale zero-miss emit-path evidence + per-key replication
+ locus-freedom + independence + open edges dispositioned
inside scope.
(10,k)->SELECT — PROMOTED (bar MET on direct reading):
(i) scale 556 fresh zero-miss lanes EXCEEDS 500; (ii) per-
key 57-77 lanes + singleton P-sets + x3 vectors/key;
(iii) locus flat all-8-lanes every key + 4 pairs (joins
R37 LOCUS-RULE); (iv) fresh decoder + fresh seeds + 12/12
Q27 repro (independence is strength, 4th decoder); (v)
band-path cross-confirmation (independent path, same
values); (vi) exact-match to SPEC-UNTOUCHED candidates
(no spec edit tension). Fail-closed clause DISCHARGED.
(10,4/5)->8 (10,6/7)->40 JOIN SELECT row-(a). NO
UNTESTED remainder on the emit path.
BAND-pool-rule — ADOPTED + TENSION-RESOLVED + PROBABLE-
HELD (split decision): pool rule tc<=2-or-(3..7-and-
nff<=1) ADOPTED as the band rule (289/289 0-exceptions,
crux-12 candidate-independent, tc-split-alternate
REFUTED 12-0); tension-flag LIFTED; R37-pin-15 Q25-24+-
tc-split-recheck MOOTED (settled by contradiction, NO
recheck needed — Q28 S4 adopted). Status stays PROBABLE
(NOT SELECT): EXACT-GAP = (i) 289 cells < 500-scale R37
bar; (ii) tc7+nff1 matrix cell unfilled (0 lanes combined
Q25-Q28). Promotion to SELECT-grade needs >=500-scale
band pool + tc7+nff1 fill (low priority, interpolation
covers; hunter Q29-or-later, never a DEF-2 blocker).
DEF-2-EXTENDED (definition-gate, NOT a G-gate): SELECT
row-(a) [tc<=2, B-TAB + (10,4/5)->8 (10,6/7)->40, locus-
free] + REJECT row-(b)-universal + LOCUS-RULE + BAND-
pool-rule-PROBABLE [tension-RESOLVED-Q26-side, tc7+nff1-
flagged] + (10,k)-fail-closed-DISCHARGED. R37-FLIP
STANDS; this round EXTENDS it. 11/21 count UNCHANGED.

## 3. POOLED (verdict-computed from DIRECT logs)

Emit-path tc<=2 = 2429 cells (R37-1948 + Q28-481), 2281
listed-exact (1724+557), 17095+ unlisted zero, 0 MISSES.
(10,k): 556/556 exact. Band: 289/289 pool-rule + Q26 3
crux + Q27 11 cells fit + Q25 sub-rule superseded-by-
contradiction (Q25 NUMBERS stand, tc-split reading
REFUTED). Row-(b): +162 tc>=8 smears. Locus: 4 rounds
flat + 16 matched pairs. 6+/8: R37-disposition STANDS
(rate-consistent, saturation-independent; D-cell 5-6
routine unthreatening either way).

## 4. P73-fold + R114..R118-row-intake

- P73-FOLDED (docket record, never re-graded): P70-
  ADOPTED-wholesale + R70-docket (R68-adopt + P55-LANDED
  + R78-NEW + #107-INTACT + #108-queue-5 + H-queue-
  EXTENDED) + R117-row (P69-CLOSED-DIRECT NO zero-flips-
  vs-P68 + R83-INTAKE + A135-unsat-1st) + 0-flips-vs-P70
  + ends-L5127. Converges HERE (R117 L5126-5127 present,
  same substance, no fork). P69-grade + R83-grade + A135-
  carry-check ride NEXT dockets (A135-CLOSED-via-R118
  below converges the unsat).
- R114-row (L5117-5118 direct HERE, NEW-vs-R37): P67-
  CLOSED-DIRECT (NO, zero-flips-vs-P65, R64-fold, R109/
  R110/R111-audits, 1548L) + R80-INTAKE-CLOSED (R77-adopt
  + R83-NEW-A85 + P56-CLOSED-DIRECT + R45-STAGED, 490L)
  + A131-STAGED-UNSAT-1st. Split 2+0+1unsat. INTAKE-
  VERIFY ONLY; grades owed next.
- R115-row (L5120-5121 direct HERE, NEW): A131-CLOSED
  (R111/R112-SOUND, 221L) + A132-CLOSED (R113-SOUND,
  154L) + R81-INTAKE-CLOSED (R79-delta + P57-unsat-1st +
  R83/R84-mailbox-grade, 722L) + A133-STAGED-UNSAT-1st.
  Split 3+0+1unsat. Intake-verify ONLY.
- R116-row (L5123-5124 direct HERE, NEW): A133-CLOSED
  (R113-SOUND + R114-notes-SOUND, 220L) + A134-CLOSED
  (R114/R115-SOUND, 121L) + P68-CLOSED-DIRECT (NO, zero-
  flips-vs-P66, R65-fold, R111-audit, ~1360L) + R82-
  INTAKE-CLOSED (R78-adopt + P57-unsat + R83/R84-NEW-
  intake-A85..A88, 1198L). Split 4+0. Intake-verify ONLY.
- R117-row (L5126-5127 direct HERE, NEW): P69-CLOSED-
  DIRECT (NO, zero-flips-vs-P68, R66-1505L-fold, R112/
  R113-intake, 1650L; mid-§§-structure-carry) + R83-
  INTAKE-CLOSED (R80-delta + P57-UNSAT + R70-R85-audits,
  134L) + A135-STAGED-UNSAT-1st. Split 2+0+1unsat.
  Intake-verify ONLY; P69-mid-§§-DIRECT-if-challenged.
- R118-row (L5129-5130 direct HERE, NEW): A135-CLOSED
  (R115-SOUND + R37-NEW-BASIS-cited, 229L) + A136-CLOSED
  (R116-SOUND, 185L) + A137-CLOSED (R116/R117-RECORD-
  SOUND + A133/A134/P68/R82-record-checks-DONE-THERE,
  227L) + R84-INTAKE-CLOSED (P57-LANDED-1584L-RESOLVES-
  R81-P57-UNSAT + R85/R86/R87-NEW + R34-rounds-1-4-
  SUPERSEDED, 920L) + A138-STAGED-UNSAT-1st. Split
  4+0+1unsat. Intake-verify ONLY; A137-record-checks
  converge A133/A134/P68/R82 second-hand (never beyond
  grade).
- Chain: R88..R118 verified intact HERE (splits match
  closes, append-only, staging untouched, file ends
  L5130). R34-window-CLOSED upheld R88..R118 (rounds
  5th..30th via R35/R37-record; R37-record-check now in
  gap chain). R35/R37-CONVERGENCE-HOLDS upheld every row.
  R34-CARRIED-UNSAT-via-R35 (never graded, never cite
  contents; window CLOSED-BY-SUPERSEDE).
- #107: REMAINS-latest-refresh (R114-row-record +
  converging carries, no fork). #107-CARRIED.
- #108-staging: queue-5 INTACT (P35/P36/R33/R31-STAGED/
  A72-STAGED-UNSAT) + R70..R118 rows all present, splits
  match closes, append-only, file ends L5130. #108-PASS-
  5/5+46/46-there (R118-row-record convention, second-
  hand). Staging-NOT-refresh. Grades owed next.
- G21: 80/20-HOLDS-DECLARED-ACTUAL (P73-80/20 + R114..
  R118-80/20 reconverge, no fork). Next formal refresh
  declares 81/20. Never cite 79-or-earlier as current.
- M39 freeze: RE-CORROBORATED second-hand (tree UNMOVED
  via R114..R118-carry; zero port-tree legs). Carried.

Counts: folds 7 direct (Q28 + P73 + R114 + R115 + R116 +
R117 + R118-intakes) + (10,k)-SELECT-PROMOTION + band-
rule-ADOPTION + tension-RESOLUTION + R34-carry-upheld +
G21-80/20-declared.

## 5. Verdict table — 11/21 HOLD + DEF-2-EXTENDED + dispositions + pins

GO (11, 0 flipped): G1 GO HOLDS + G2 GO HOLDS (T5-
EXTENDED caveat + pins still owed) + G3 GO HOLDS + G4
GO-STALE HOLDS + G6 GO HOLDS (§3-pins qualifier) + G7
GO HOLDS + G9 GO HOLDS + G10 GO HOLDS + G13 GO HOLDS +
G15 GO HOLDS (o79-guard MANDATORY; 62880B gap persists)
+ G16 GO UNQUALIFIED HOLDS + wall GO HOLDS + iOS GO
HOLDS (CAVEAT-A/B + u32-fire-ENC + u18-cap owed).
Joins: Q28-fold + P73-fold + R114..R118-row-intakes lane-
side-recorded, zero new verdict-graded emission legs.

NO-GO (10, all HOLD): G5 NO-GO HOLDS, NARROWED-FURTHER
(blessed-run + decisions + full-battery still owed =
publish hard-blocker) + G8 NO-GO partial HOLDS, UP-in-
red + G11/G12/G14/G17/G18 NO-GO HOLD (carry; zero
legs) + G19 NO-GO HOLDS, UP-in-red + G20 NO-GO HOLDS
(B1 owner-decision blocks all) + G21 NO-GO HOLDS,
80/20-DECLARED (merger applies R33-block + R35-block +
R37-record + R66/R67 + A70..A137 + P41..P69 + XWALL-
R36..R84 + #106/#107 + R70..R118; next refresh declares
81/20; #108-staging owns queue, NOT the declaration).

DEF-2 (u34 definition gate, NOT a G-gate): EXTENDED
(SELECT-row-(a)-tc<=2-B-TAB+(10,k) + REJECT-row-(b) +
locus-rule + band-pool-rule-PROBABLE-tension-RESOLVED +
(10,k)-fail-closed-DISCHARGED; U3/GATE-RESOLVED + R-058-
CLOSED verdict-grade STAND). 11/21 count UNCHANGED
(definition-gate extension, never a G-flip).

Counts: GO 11/21 + wall + iOS; NO-GO 10/21; G-flips 0;
DEF-2-EXTENDED. Percent: dec99/enc94/ver99/pub55 carry.
Headline ~98% HOLDS (NOT 99%: R37 oweds + R114..R118-
notes-bodies + R71..R84-tails + apply-lane-DEF-2-edit
still owed).

F/I-dispositions:
- R113-zeros-unsat: CONFIRMED-RESOLVED (all LANDED;
  A131-owed-next SUPERSEDED-by-A131-CLOSED-via-R115).
  Verdict-immune.
- R114..R118-unsats: RECORDED (A131/A133/A135 resolved
  in-window per rows above; A138-owed-next-never-pre-
  staged). Verdict-immune.
- R69-F1..F7: DISPOSED-R33 (never re-open). R62-F1..
  F6: DISPOSED-supplement. R63..R68-F: CARRIED
  (bodies out-of-wall; disposition rides next full
  verdict). R34-F: NONE (no body, no F-list; unsat-
  carry stands in its place). 13/13-count-pin: STILL
  UNPINNED, verdict-immune. P65-COUNT-TENSION-700-vs-
  2520: CARRIED (never cite bare).
- DEF-2 edges: (10,k)-DISCHARGED-SELECTED §2 + band-
  tension-RESOLVED §2 (never cite as open) + band-
  SELECT-gap-RECORDED §2 (289<500 + tc7+nff1-unfilled;
  cite as gap, never as refuted, never as flip-
  blocker) + 6+/8-DISPOSITIONED (R37 stands) + multi-
  HUF-DISPOSITIONED (R37 stands).

Tail pins still owed:
SATISFIED-HERE (struck): Q28-fold + (10,k)-SELECT +
band-rule-adoption + tension-resolution + tc-split-
recheck-MOOTED + P73-fold + R114..R118-row-intakes +
#108-PASS-46/46-there + G21-80/20-declared.
OWED (R37's 16 minus satisfied + advances):
1.-12. R37-pins-1..12 CARRIED (= R36-pins-1..12; P56-
  grade newly satisfiable via R111-row + R79-P56-landed-
  fold + R80-P56-CLOSED-DIRECT — still owed next).
13. R37-pin-13 CARRIED-advanced (R111/R112/R113/R114/
  R115/R116/R117/R118-notes-bodies + R71..R84-tail-
  grades + A117..A137-record-checks + P59..P69-grades —
  owed next-verdict/audit/probe).
14. R37-pin-14 CARRIED-advanced (A131/P67-bodies LANDED
  via R115/R114; now A138-body-or-2nd-round-carry +
  A139/P70-body-or-1st-round-carry-owed-next-never-
  pre-staged).
15. DEF-2-APPLY packet (spec-edit per Q26-S4/Q25-S6/Q28-
  S3/S4 patch basis: (10,k)-SELECT text + band-pool-
  rule text + tension-flag-LIFT + DEFS-cert; tc-split-
  recheck STRUCK-MOOTED; (10,k)-hunt STRUCK-CLOSED;
  tc7+nff1-fill OPTIONAL hunter Q29+; owed apply lane,
  verdict-grade decision stands regardless).
16. R37-pin-16 CARRIED-advanced (P66-grade + R79-grade +
  A129/A130-record-checks + P67/P68/P69-grades + R80/
  R81/R82/R83/R84-grades + A131..A137-record-checks;
  owed next-verdict/audit; R114..R118-row closes ride
  NEXT staging).

## 6. Reruns-owed R38 (priority order; extends R37 §6)

1. §3-PINS (4: N4-formal + N5 + N8/F2 + twin-blessed).
   Follow-ups, never re-opening. TOP-pins.
2. NEXT-VERDICT FULL (owns full OWNS-docket R37-§6-2 +
   Q28 + DEF-2-EXTENDED-record + R68..R84 + A87..A137 +
   P57..P69 + #107-window + R84..R118-row-records +
   13/13-pin-basis + full re-derive). GRANTS (full tmp/
   paths): R38-grants = R37-grants + U34-Q28-LOG +
   PUBLISH-R70..R73 + REFRESH114..118-NOTES + A131..A137
   + P67..P69 + XWALL-R80..R84 + #108-staging/audits +
   #109-when-filed to verdict allow.
3. Q11-CONSUME parse remainder (UNCHANGED-NARROWED;
   Q28/P73/R114..R118 add ZERO emission-conclusion
   legs; enc-merge NO-CLAIM carried).
4. R1/R2/R3/PINSET-DIRECT -> G19 REAL + G2 banked
   (verdict-grade folds ride item-2).
5. Q15-ROUND probe half (NOW-SATISFIABLE-post-GREEN;
   DEF-2 legs are NOT Q15 legs).
6. NEXT-AUDIT FRESH = number-TBD (coordinator
   confirms; triage-A72..A138-numbers-do-NOT-
   advance-numbering. OWNS: R114..R118-notes-grade +
   A117..A137-record-checks + R71..R84-tail-checks +
   P59..P69-checks + P65-count-tension-check +
   P68/P69-count-convention-check + R37-§6-item-6
   docket carried + Q28-record-check).
7. Post-R11 confirmatory (carry R37-rerun-7 + Q28-
   recorded + DEF-2-EXTENDED + R114..R118-row).
8. Publish? NO (NARROWED-further + R38-block: P0-
   blocker CLEARED; DEF-2-CHAIN CLOSED incl (10,k)+
   band-verdict-grade (was R37-partial); REMAIN
   emission-grades-lane-RECORDED + H2/H3-parent-side +
   SPECAMEND-v3-N4-evidence+N5 + twin-blessed-owed +
   R34-carry + DEF-2-apply-edit; iOS-DROPS-OUT; B1+B5
   gate. Next refresh per A48-F5-extended + R67/
   A70..A137/P41..P69/XWALL-R36..R84/#106/#107/
   R70..R118.)
9. Carries: M38/M39-commit PARENT-OWED + #108-
   staging-NOT-refresh (queue-5 + R70-R118 audits
   ride NEXT staging) + R34-CARRIED-UNSAT-via-R35
   (window CLOSED-BY-SUPERSEDE) + P-ordering
   UNASSERTED-except-asserted-chains (R37 chains +
   P65-vs-P66 UNASSERTED + P66-vs-P67 UNASSERTED +
   P67-vs-P68-vs-P69 sibling-chain-UNASSERTED-merger-
   owns; P69-correct-at-P69) + R56-§ absent + v3-
   adopt-N4-evidence+N5 parent-side + H53-owns-next
   ADVANCED (+R66/R67 +A70..A137 +P41..P69 +R70..R118
   rows queue; packets unfiled; additive H38..H53;
   merger applies) + H57..H65-record (packets unfiled;
   H66-follows-H65; merger applies) + H54-TBD-after-
   H53 + R57-F4-brief-nit + 739-accounting + u34-bar +
   T5-EXTENDED + COMP-R10 + solver/P2->P4 + L0+v2 (e00
   LANE-OUT) + wrap #53/#58 + M12 (ONLY M23-T6-7/7) +
   pins batch (TC1/trailing/R10/R11/R12 + iOS-absolute
   + u18-cap + R14-pins + L106-corrected-at-u34) + Q7
   + N1-MAP-bytes-double-check + OBS-N3-1 + S3.13-re-
   proof + budget-cap + perf/docs/license + cleanup
   HELD (0 freed).

## 7. Scope / staleness / never-cites

- Scope: verdict-grade HERE covers Q28-fold-DIRECT +
  (10,k)-SELECT-promotion + band-rule-adoption +
  tension-resolution + P73-fold + R114..R118-row-
  intakes + R34-carry-upheld + #107-carry + #108-PASS-
  5/5+46/46-there + G21-80/20 ONLY. R37 carried (never
  re-graded). All other bodies carried via convergence
  (never direct, never beyond grade).
- DEF-2: cite DEF-2-EXTENDED (SELECT-(a)-tc<=2-B-TAB+
  (10,k) + REJECT-(b)-universal + band-pool-rule-
  PROBABLE-tension-RESOLVED) ONLY. Never cite DEF-2-
  as-G-gate / 12/21 / flip-as-spec-edit / DEFS-cert-
  closed / band-as-SELECTED / (10,k)-untested /
  tc-split-as-live / tc7+nff1-as-filled / 6+/8-probed /
  Q24-tc==1-as-current / brief-as-evidence.
- G21: 80/20-ACTUAL (next refresh declares 81/20).
  Never cite 79-or-earlier as current mailbox /
  audits-as-declaring / 81/20-as-current.
- R34: never cite R34-body / R34-graded / R34-
  contents / R34-F; cite R34-UNSAT-carry-via-R35
  ONLY. VERDICT-R34-distinct-from-XWALL-R34-never-
  conflate. VERDICT-R37/R38-distinct-from-XWALL-
  R37/R38-never-conflate.
- Never cite: P0-closed-bare / R8-pins-waived / N5-
  accepted-bare / second-vendor-done / twin-blessed
  / G5-closed / 99%-bare / u34-closed / R4-as-merged-
  tree / enc-merged-bare / M39-closes-u34 / merged-
  as-GREEN-sequenced / T5-waived / B3-graded / B6-
  graded-bare / R7-closes-G19 / v3-adopted-formal /
  v2-superseded-bare / SPECAMEND-closed / spec-final-
  closed / N4-formal-CLOSED-bare / N2-closed-without-
  testlane-pin / N2-GAP1-open / G8-verdict-graded /
  P59..P69-graded-HERE / R71..R84-graded-HERE /
  A117..A137-graded-HERE / R114..R118-notes-graded-
  HERE / #108-as-refresh / audits-as-refresh /
  inverted-P0-direction (R37-ERRATUM governs) / G16-
  with-pools-legs / wrap-proven / 469-as-leg /
  floors-unprobed / scope-ruling-gating / P66-unsat-
  as-current / 513-or-1492-or-1837-or-1548-or-1360-
  or-1650-count-bare / P65-700-vs-2520-bare.

READS: 4/4 hit (R37, Q28, P73, MAILBOX tail R114-R118 to
file-end-L5130). 1 write (this file). No LZMESH/contact.
R38-CLOSED.
