# PUBLISH-R7 — publish-readiness sheet (R6 + R23 + R30 + pack8 + R3 + #80)

Basis (wall): PUBLISH-R6 (NO, 10/11, G8 EMISSION-LIVE lane-grade, zero flips)
+ COMPVERIFY-R23 (TAIL-RUN on M38: B1 29/29 4-way GREEN + B2 470-census
COMP-381 EXACT + RAW-89 path+structural + B3 ALL GREEN incl BOTH M38 gaps
CLOSED R10-47 47/47 + floors 9/9 + PINSET 90/90; B4 ENUMERATED full 59752
re-grind NOT run + ENC 16794 / COMP 45.2% STRUCTURAL not re-measured;
disposition P0-R7R1 CLOSED decode-axis + owed follow-up)
+ REFRESH30-NOTES (10/21 HOLD zero flips, P0-CLOSING -> P0-TAIL-SUBSTANTIAL
regrind-gated, decode-axis CLOSED verdict-grade, THREE asterisks,
binding regrind bar TAIL-RUN-R2-or-parent-direct under 549d27ab,
R40-vehicle SUPERSEDED, N8/N5 satisfied-demonstrated, N4/F2 carry,
~98% HOLD dec98/enc94/ver99/pub55)
+ GAPLOG-pack8 (Q15-CONSUME + T5-COVERAGE + RESWEEP: 11/13 IDENT 84.6%
d06/f1/f2/f3/f4 + r43/d8/d9/t5a/t5b/h6 byte-exact; T5 CLOSED via u18
PMAX-56 + guard fix, shape-routing not cost-rule; DIFs e5 2-token parse
+ h1 HUF payload = pack6f-gap-4 coverage, not byte bugs; battery 14/14
re-green; u34-ready PARTIAL+; Q16? NO — next is implementation)
+ SANITIZER-R3 (CLEAN M38 HEAD's own round: ASan+UBSan unit 933/0/21/6
EXACT 34/34 0 hits + leaks 20-raw/0-lib (33/34 bins + smoke driver +
10 CLI paths incl refusal-exit-10 in-process, R2 inspection-gap CLOSED)
+ H4-focus 216402 gate calls keyed-exact spec_bad=0 + 64K mutants 0-anom
+ soak 90.5M iters + 1.41M RT 0-anom; R1+R2+R3 207.2M/3.24M all-clean;
7 gaps: R7R1-29 byte-exact NOT fed + grammar NOT re-run + oracle-smoke
NOT re-run + full-tier NOT run + CLI-battery partial + LSan absent +
time-bounded)
+ MAILBOX #80 tail (A50 SOUND: R46 upheld + pack8 SOUND-as-scoped +
R3 M38-CLEAN basis verified cell-for-cell, 5 INFO F1-F5; R47 absent,
R46 restated; R3/pack8 carried; G21 STALER-53/18; open 30).
PUBLISH-R3/R4/R5 + all other lanes OUT OF WALL — unidentified rows carried
HOLD, never closed in-wall.

## (1) Gate table (21 gates; ZERO flips vs R6 — every gate HOLDS color)

| Gate | Color | Move | Why | Closer |
|------|-------|------|-----|--------|
| G1 | GO | HOLD | zero warnings (M38 + R23 both trees 0/0 + pack8 enc+harness 0 + R3 4 build logs 0) | — |
| G2 | GO | HOLD | 933/0 M38-carried same-freeze; PINSET 90/90 TRIPLE-corroborated u7+M38+R23; R3 ASan+UBSan 933/0/21/6 EXACT 4th corroboration (sanitizer-axis, not unit re-ground); T5-replay-EXTENDED caveat untouched | caveat: T5-EXTENDED wall-lift; support: R1/R2/R3/PINSET-DIRECT bank |
| G3 | GO | HOLD | selftest OK (pack8 selftest_pack1=0 re-green corroborates; R3 selftest via unit EXACT) | — |
| G4 | GO | HOLD | GO-STALE (smoke PASS 1232/0 FRESH re-run R23 88.2s; R3 smoke-input leg 1232/4928/10318/4928 0-leak corroborates shape) | — |
| G5 | NO-GO | HOLD | decode-leg MERGED-TAIL-SUBSTANTIAL-WITH-P0-OPEN per R30 (carried R6); R23 B1-B3 green strengthens leg; one-vendor = publish hard-blocker STANDS | REGRIND-GREEN + R31 grade (one-vendor caveat ceiling) |
| G6 | NO-GO | HOLD | P0-TAIL-SUBSTANTIAL regrind-gated per R30 (carried R6): decode-axis CLOSED verdict-grade; THREE asterisks carry (RAW-89 structural-only / B4 59752 NOT run / ENC-COMP structural); #53/#58 + 62880B + B1 hi-leg + keyed/b8-key n-small carry | TAIL-REGRIND GREEN (sole gate) → R31 re-grade |
| G7 | GO | HOLD | zero-code contact only | — |
| G8 | NO-GO | HOLD | EMISSION-LIVE lane-grade STRENGTHENED (was 5/7 R6): pack8 11/13 IDENT byte-exact (r43 30B, d8 36B, d9 42B, t5a 57B RAW first-try + h6/t5b 84B via T5 fix + 5 carryovers) + battery 14/14 re-green + e5-confound CLOSED (DIF pure coverage) + h1-inputs CLOSED (compare live) + #80 A50 pack8 SOUND-as-scoped second-hand; verdict-grade STILL OWED at R31 (lane-grade != emission grade); DIFs e5 multi-token parse + h1 HUF payload (pack6f-gap-4, implementation not query per pack8 Q16? NO) + H3 parent-side + u18 p33..56 skew-probe (R50-F4 Q-item, #80 second-hand) + pack2-43B-source parent-owed + Q11 BODY-1B erratum; F4 CLAIMED carries / F3 carries | multi-token parse + HUF payload emission + H3 + skew-probe + Q11-grade (pack6d/6e/6f/7/8 + Q14/Q15) at R31 |
| G9 | GO | HOLD | holds, no new evidence | — |
| G10 | GO | HOLD | holds, no new evidence | — |
| G11 | NO-GO | HOLD | MAJOR, no new evidence | owning lane per prior verdict (out of wall) |
| G12 | NO-GO | HOLD | UP-HOLD: Q7 UPHELD + T4 unrun + Still-OPEN-6; T4-record-close ≠ T4-run | T4 run + Still-OPEN-6 |
| G13 | GO | HOLD | holds, no new evidence | — |
| G14 | NO-GO | HOLD | no new evidence (breadth) | R-130 / fullbattery breadth |
| G15 | GO | HOLD | 62880B gap persists (R23/R30-carried), o79-guard MANDATORY | — |
| G16 | GO | HOLD | UNQUALIFIED (B2-only scope; R23 corroborates R7R1-out-of-G16 — H4 Q1-51B e00-family only, zero B2 contact; B2 legs all green incl R10-47 + floors CLOSED) | — (bare GO; gap-i + Q13-1B cheap confirmatory non-blocking) |
| G17 | NO-GO | HOLD | no new evidence | owning lane per prior verdict (out of wall) |
| G18 | NO-GO | HOLD | no new evidence | owning lane per prior verdict (out of wall) |
| G19 | NO-GO | HOLD | UP-HOLD re-grade-owed, residuals NARROWED second-hand + direct: R3 CLEAN M38 direct (HEAD's own round; R2 "HEAD needs own round" gap CLOSED; 933/0 EXACT + 0 lib leaks + 90.5M soak + H4-focus keyed-exact; refusal-path frees covered in-process) + #80 A49/A50 R3-basis UPHELD mailbox-grade + #72 R2 CLEAN M36 second-hand (R6 carry); R3 7 gaps ride (R7R1-29 byte-exact NOT fed = TOP sanitizer residual + grammar/oracle-smoke/full-tier/CLI-battery + LSan + time-bound); R1/R2/R3/PINSET-DIRECT + residuals still owed | R1/R2/R3/PINSET-DIRECT → M38-CLEAN-with-residuals + F2 R7R1-29 feed + F3 Linux/M9 + A49-F1 one-liner (latter two #80 second-hand) |
| G20 | NO-GO | HOLD | license memo-only | license decision beyond memo (coordinator) |
| G21 | NO-GO | HOLD | DOWN-IN-RED STALER-53/18 (was -45/18 R6: R30 verdict-count 18 + mailbox rounds through #80; H45 packet-8 + H46 packet-9 staged; H47 owns R45/R46/A48/A49/A50/pack8/R3 rows) | other-side merger applies H38..H47 (+ deltas) |
| wall | GO | HOLD | docs-only, allowed lanes | R22-direct + COMP-R10 folds (noted not filled) |
| iOS | GO | HOLD | IOS-R1 161 FULL-direct carried (A43; DUT held); DUT-YES second-hand via #80 (DUT-CHECK-R1: R3 UDID booted, runners staged, recipe filed, plan-only NO-RUN — unblocks infra-side, run owed); M38 re-green + DUT-day owed | DUT-day (2 pre-flights) + M38 re-green |

Count: 10 GO + wall/iOS GO; 11 NO-GO. Zero flips.

## (2) B-row dispositions (B1..B11 + P0 row)

| Row | Disp | Cite |
|-----|------|------|
| B1 | HOLD | promotion prerequisite ("promote only after B1+B5"); R23 REV-8 8/8 + Q8-census 18/18 + R10-47 47/47 refuse/accept legs corroborate pins but content not in read-allow → carry, never close in-wall |
| B2 | CLOSE | B2-P1-CLOSED + CC-CLOSED + FLOORS-CLOSED + T4-RECORD-CLOSED (R6 standing); R23 CC accept-sets exact + floors 9/9 + R10-47 47/47 corroborates; RAW-89 exact-shape redrive rides regrind (B2-RAW-asterisk, NOT a B2 reopen) |
| B3 | CLOSE | B2/B3 CLOSE on R11-verified; 469 CLOSED-via-R21 (R6 standing) |
| B4 | HOLD | R7 COMPLETE VALID (M36 DUT) + R23 decode-axis tail GREEN on M38 (B1 29/29 4-way + B2 COMP-381 exact + B3 all-green + gaps CLOSED); closer NARROWED (R6): full-span S-D re-grind 59752 DEC=0 + ENC==16794 + COMP==45.2% EXACT + RAW-89 exact redrive | closer: REGRIND-GREEN + R31 grade |
| B5 | HOLD | promotion prerequisite; content not in read-allow → carry |
| B6 | DROP | retired per #43 — not CLOSE/HOLD |
| B7 | DROP | retired per #43 — not CLOSE/HOLD |
| B8 | HOLD | pack8 11/13 IDENT lane-grade NARROWS closer (T5 closed, e5/h1 coverage-gaps diagnosed, battery 14/14) but contents/verdict-grade not in read-allow → carry, never close in-wall | closer: 13/13 (parse + payload implementation) + R31 identity grade |
| B9 | HOLD | same as B8 (identity pair; lane-grade narrows, verdict-grade owed) | closer: 13/13 + R31 identity grade |
| B10 | HOLD | sanitizer pair; R3 CLEAN M38 direct (HEAD's own round, R2 gap closed) + R1/R2 CLEAN mailbox-grade; DIRECT folds + M38 residuals owed | closer: R1/R2/R3/PINSET-DIRECT + F2 R7R1-29 feed + residuals |
| B11 | HOLD | same as B10 (sanitizer pair) | closer: R1/R2/R3/PINSET-DIRECT + residuals |
| B-NEW P0-R7R1-track | HOLD | P0-TAIL-SUBSTANTIAL regrind-gated per R30 (carried R6): decode-axis CLOSED verdict-grade + audit-upheld (A44/A45/A46 second-hand via #69/#70/#72; A47/A48/A49/A50 second-hand via #73/#76/#79/#80); SOLE P0, stays OPEN until REGRIND-GREEN | closer: TAIL-REGRIND GREEN → R31 P0-close grade + G6/G5/dec98→99 |

L0-COMP: folded per #43/#44 ("fold L0 ruling"); ticket OPEN sufficient-as-open, decision
UNBLOCKED decoder-axis, v2 addendum OWED (32.9% HUF-mass 4389/13325 + option-B run-list +
option-C criteria/deadline + Q6 second-witness cite); e00 43B LANE-OUT, e00 RAW n+6.
Direction hygiene: decoder-REFUSE vs oracle-ACCEPT / u6x residual-refuse / P0-R7R1
refuse-side ONLY (R39 reword DONE; never cite inverted forms or GAPLOG
"closed" as verdict-grade; stale titles GAPLOG-u7-L1 + u6-FLUSH5 + R29 noun owed at
draft/merge edit, wording-only, M38 did NOT reword).

## (3) Blockers ranked

1. TAIL-REGRIND post-M38 (TOP, sole P0 closer): parent-sanctioned LONG run ONLY
   (R23-FLUSH4 recipe + R30 binding bar): frozen M38 port_cli 549d27ab +
   fullrun.py 11x7 seeds 0..76 + summary_fulltier.json anchors (59752 cells,
   ENC 16794, DEC 0 expected post-fix, ADV 0). FULL 59752 DEC=0 + ENC==16794
   + COMP==45.2% EXACT + RAW-89 exact redrive + N4 CC 60-vs-64 reconcile +
   N5 acceptance ceremony (wording settled "demonstrated, acceptance-owed")
   + N8/F2 re-confirm + fresh `make unit` + twobuild re-run (R23 carried
   same-freeze). ANY ENC/COMP delta = build contamination flag (enc
   sha-identical + H4 dec-only). Vehicle: TAIL-RUN-R2 (regrind-only) or
   parent-direct; tree moves => fresh freeze + full Blocks 1-4 re-run.
   Closes P0. Gates G6 + G5-decode-leg + dec98→99 + B4 + B-NEW.
   (R30-1; #80-1; R23-B4 retired on GREEN)
2. R31 VERDICT (OWNS, not yet filed): P0-close grade post-REGRIND-GREEN +
   Q11-GRADE DIRECT w/ pack6d-H1 + pack6e-H2 + pack6f-solver/emission +
   pack7-identity + pack8-T5/resweep + Q15-inputs + Q14-grade (g4/g5/errata/
   estimator) -> G8/H1/H2 REAL + pack8-identity grade (11/13 IDENT + 14/14
   battery + e5/h1 coverage gaps + u18-skew Q-item) + R7-DIRECT
   first-hand + 77-pin DIRECT + F3 enumerate-or-soften + F4-exhibit-or-
   STANDS-claimed + R1/R2/R3/PINSET-DIRECT -> G19 REAL + A38-INFO-2 bytes +
   A49-F1/F2/F3 + R50-F3/F4 disposition (#80 second-hand) + R39-F5 R20-spot
   + R42..R46-fold + A48/A49/A50-fold confirm + PUBLISH-R5/R6 fold +
   ~98%→? re-derive. GRANTS (full tmp/ paths): Q11/Q14/Q15-ANSWERS +
   pack6e/pack6f/pack7/pack8 records + DIVERGENCE-R7 + RUN-R7 (tmp/
   fullbattery/round7/) + R26-text + R20-text + R1/R2/R3/PINSET (+ R3
   r3work logs). (#80-2; R6-blocker-2 extended)
3. EMISSION-IDENTITY push (enc94, lane-grade LIVE 11/13): pack8 11/13 IDENT +
   14/14 battery moves covered shapes to byte-ident; T5-shape CLOSED
   (h6 + t5b IDENT, shape class closed p<=56 no-H); identity-13/13 path =
   e5 multi-token parse (2-token: tc=2 litc=44, scheduler/parse) + h1 HUF
   payload emission (symbol order, batch-40 deal, suffix pass, pads, index,
   footer — pack6f gap-4 still open) — implementation, NOT query (pack8
   Q16? NO: inputs filed); still owed: H3 payload-decode + per-vector
   TOTAL C via parse/counts + nSym-binding case + overflow path +
   u18-skew-probe (p33..56 lit-HUF-vs-RAW, R50-F4 Q-item) + pack2-43B-body
   source (parent-owed) + Q11 BODY-1B erratum + estimator table-cost-model
   revision (g2-line) + ib1-trunc + U3/PAD1-verify + 2nd-HUF + meta/maxlen
   + tie-break port-compare + bo-fold + Test4-T-HUF + T6-enc + enc-reverify
   + rig HUF rows. Enc moves on emission bytes only. (pack8; #80-3;
   R6-blocker-3 narrowed: T5-shape now CLOSED, e5-confound CLOSED)
4. R1/R2/R3-DIRECT + PINSET-DIRECT grants → G19 REAL (M38-CLEAN-with-
   residuals: oracle-linked smoke/full + leaks + longer soak +
   structured-frame + F2 R7R1-29-exact feed + F3 Linux/M9 + grammar-M38 +
   full-tier + CLI-battery) + R33b remainder (#51 + A33-F1/F2/F5/F6 +
   #49-final-flush) + R39-F5 R20-spot ride same intake. M38 sanitizer
   re-round SATISFIED by R3 (was "rides regrind window" R6 — R3 filed
   CLEAN M38, triage-folded R46 second-hand via #78/#80). (R6-blocker-4
   extended with R3; #80-5)
5. Q15-ROUND probe half FRESH number AFTER REGRIND-GREEN-preferred
   (pack7-ask half CLOSED 5/5 + audit-upheld + triage-folded; probe half:
   gap-i 9-pair SPOT + F4 1-decode headroom-7 + F3 19-vec replay +
   Q13-1B-form WATCH-record (zero probes, record-only) + tc14 1-probe +
   R50-F4 skew-probe candidate; coordinator/queryprobe confirms; Q14
   CONSUMED, never Q13-cited per A37-F1). Owner: queryprobe/runner.
   (#80-7; R6-blocker-5 split-recorded)
6. NEXT-AUDIT (number coordinator-confirms; A44/A45/A46 CLOSED on scopes
   + A47 CLOSED R43-window + A48 CLOSED Q15/R6/R44-window + A49 CLOSED
   R45/R3-window + A50 CLOSED R46/pack8/R3-window, never re-open; OWNS:
   R45/R46/R47/R31/R44 fold check + Q15-grade + pack7/pack8-identity +
   ENC-VERIFY + R3-sanitizer + DUT-readiness + estimator-revision +
   H45/H46 + #73..#79 folds + A47/A48/A49/A50). (#80-8)
7. H47 packet (NEXT derivation packet; H45 packet-8 + H46 packet-9 staged
   derivation-side — R6-item-7 "H44 packet" label SUPERSEDED: H47 OWNS
   R45-row + R46-row + A48-row + A49-row + A50-row + Q15-upheld-note +
   SANITIZER-R3-row + pack8-row + #75/#76/#77/#78 intake (+ R31 row if
   filed); additive over H38..H46; F5-wording-confirm rides; merger
   applies H38..H47; H48 follows DUT-day row if run). (#80-9)
8. iOS DUT-day STAGEABLE (was blocked R6): DUT YES second-hand via #80
   (R3 UDID booted, runners staged TODAY, recipe filed, plan-only NO-RUN);
   2 pre-flights (merge-state re-verify + sel-spelling probe) → 161 .bin +
   18 enc legs → DUT-DAY section; M38 re-green owed; Task-3 OL SPLIT
   prediction (13 ACC + 5 minimal-refuse) + CAVEAT A (recon≠DUT) +
   CAVEAT B (D1-COMP flips) ride DUT-day; u32-fire gap carries. (carried
   + unblocked; #80-6)
9. R8? NO CLAIM (no R8 lane in R7 read-allow; nothing to rank — #80 same
   posture "R8? fold-if-filed". If an R8 round files, fold at next publish
   refresh; never invent its contents.)
10. LICENSE G20: memo-only → decision. (carried; coordinator)
11. L0-COMP decision + v2 addendum (32.9% + B-list + C-criteria + Q6-cite;
    e00 LANE-OUT). (carried)
12. Post-R11 confirmatory: T4 (ZERO decodes) + T5-FROZEN-hygiene + q1-gate +
    pre-gates L0[6]/Pass0/R16 + sanitizer residuals (R3 filed; F2/F3/
    grammar/oracle-smoke/full-tier/CLI-battery/soak carry) + (floor,cap)
    sweep + triple-arm moot-or-redesign + small-cap INFO + S5.5 (k,g) +
    P3-fallback BEFORE P3 + solver + P2→P4 → VERDICT
    (PACK1-COUNT-REPLAY at P4 weakest, 8+u7-ninth+R23-tenth).
    (R6-blocker-12 extended)
13. Carries (no lane action): M38-commit PARENT-OWED (see §5) + INFO-2
    byte spot-verify (r011/FLIP lenc + r017==Q8-FLIP; A43-F6/F7/F8 +
    A38-INFO-2 ride R31/NEXT-AUDIT) + A49-F1 one-liner (66384-vs-63824
    delta; #80 second-hand) + F6-remainder one-liner (R39-rerun-4/8) +
    A44-DIRECT + #68 + R41-fold + PUBLISH-R5-direct owed + A47-DIRECT
    owed (second-hand #73/#74/A48) + H44/H46-DIRECT owed (staged
    intake-grade) + R50-F3 battery-14 enumerate (#80 second-hand) +
    R36-notes DIRECT OPTIONAL-low-value + T5-EXTENDED wall-lift (G2
    caveat) + T5-full remainder + wrap #53/#58 (credit ONLY M23 T6 7/7;
    compverify 7/7 + cross-legs owed) + M12 rerun + pins batch (TC1/
    trailing/R10/R11 + R12-refuse DONE-via-PINSET + iOS absolute + M38
    re-green) + Q7-followups + budget-cap ruling (coordinator per-round)
    + two-build + perf-GAPs/docs/license batch + cleanup HELD (0 freed).

## (4) Promotion rule restated

Publish? NO. Promote ONLY after B1+B5 CLOSED (#43/#44 rule, carried all six sources).
Hard-blockers now THREE, all NARROWED-or-advanced (R6; #80): (a) P0-R7R1 regrind-gated
(decode-axis CLOSED verdict-grade + audit-upheld x7, full-span re-grind owed —
same bar as R6, deeper upheld); (b) emission bytes PARTIAL lane-grade
(covered-shape 11/13 IDENT + T5-shape CLOSED + header seam live, e5-parse +
h1-payload ZERO — narrower than R6 5/7 but verdict-grade still absent);
(c) H2/H3 parent-side (H2-FLAG-SET intake-grade + H2-rollback-TAKEN@h6
first-hand per R43, H3 payload owed). Two-build M38 leg DONE (PASS/PASS
one-vendor) — grades at verdict, ceiling stays PASS-WITH-CAVEAT, never full
two-vendor PASS. B2/B3 + B2-REFUTE/P1 + CC + FLOORS + T4-record rows CLOSED —
promotion path = REGRIND-GREEN + R31-grade + e5-parse/h1-payload emission +
B1/B5.

## (5) M38-commit note

M38 freeze 549d27ab (1928 lines, 70901B, diff-vs-M36 EXACTLY 2 hunks: H4 +49/-0
@@ -599,6 +599,55 @@ + pre-existing 1-line comment shifted +49; non-H4 code
untouched; zero warnings; single-freeze: unit/smoke/R7R1/PINSET/ACC51/twobuild ALL
under 549d27ab, now extended R23 B1-B3 + smoke-fresh + R3 full sanitizer sweep
under same freeze) is STAGED-UNCOMMITTED: port tree is not a git repo (no commit
hash; no commits per merge brief — parent commits). Carry as parent-owned item,
never a triage row (rerun-items-never-rows). TAIL-REGRIND must run on this exact
freeze (H4 + 1 comment line expected per A42-N8, SATISFIED R23/R30); any post-freeze
edit voids M38+R23+R3 proofs (933/0 both opts, 1232/0 fresh, 29/29 4-way, 90/90,
352/352, 47/47, 9/9, PASS/PASS, 90.5M soak clean) and forces fresh freeze + full
Blocks 1-4 re-run per R30 binding bar.

## (6) Publish-distance note

Distance-to-publish, nearest-first (verdict owns percent; R7 read-allow carries
~98% dec98/enc94/ver99/pub55 — enc evidence-side UP at 11/13 lane-grade but
enc94 re-derives at R31, never here):
1. TAIL-REGRIND GREEN (sole P0 closer; gates G6 + G5-decode-leg + dec98→99).
2. R31 grade (P0-close + Q11-grade + DIRECT folds + identity grade + re-derive).
3. Emission remainder: e5 multi-token parse + h1 HUF payload (implementation,
   inputs filed, no new oracle bytes) + H3 + skew-probe + verdict grade.
4. Promotion gate B1+B5 (contents out-of-wall; no movement possible in-wall).
5. Structural: two-build two-vendor absent (ceiling PASS-WITH-CAVEAT) +
   LICENSE decision + L0 decision/v2 (both coordinator).
Shortest path to a publishable delta: regrind-GREEN → R31 → 13/13 + payload.
Nothing in R7 shortens the B1+B5 or decision legs.

## Gaps / debts (R7 read-allow limits)

- R7 graded SECOND-HAND at verdict (R30 did NOT deliver R7-DIRECT — out of allow;
  DIRECT fold OWED R31 with correct-path grant tmp/fullbattery/round7/).
- Q11-grade OWED at verdict (pack6d-H1 + pack6e-H2 + pack6f-solver/emission +
  pack7/pack8-identity + Q14-g4/g5/errata/estimator + Q15-inputs = triage/mailbox/
  packer-intake-grade, not verdict-grade; DIRECT fold OWED R31).
- B1/B5/B8/B9 contents + G11/G17/G18 prior bases out of wall (PUBLISH-R3/R4/R5 +
  prior verdicts unreadable) — carried HOLD, closers named only where sources
  name them.
- R10-47/floors CARRIED-NOT-FAILED (R5) SUPERSEDED by R23 CLOSED-direct
  (47/47 oracle-ACC byte-exact + floors 9/9) — never cite R5 carry as current
  (A44-F1 second-hand via #69; R42 records direct per #70).
- R40 "R23-tail? NO / TAIL-RUN-R1 owns vehicle" SUPERSEDED by R23-filed +
  R30-grade (vehicle MOOT, substance graded; same pattern Q9/Q10/Q13/R7/R29).
- R6 Q15-round label for gap-i/F4/F3/Q13-1B SUPERSEDED by #80 Q15-ROUND SPLIT
  (pack7-ask half CLOSED 5/5; probe half rides AFTER-REGRIND-GREEN-preferred).
- R6 "H44 packet" label SUPERSEDED (H45/H46 filed derivation-side;
  next packet is H47).
- R6 "M38 re-round rides regrind window" SUPERSEDED (R3 FILED CLEAN M38;
  triage-folded R46 second-hand via #78/#80).
- INFO-2 byte spot-verify (r011/FLIP lenc + r017==Q8-FLIP) still owed (A43-F6/F7/F8
  one-liners + A38-INFO-2 bytes ride R31/NEXT-AUDIT).
- F4 downgrade applied: R4 text "F4 satisfied" is SUPERSEDED — F4 = CLAIMED per
  R39-F1/R29/R30 (exhibit absent); F4-exhibit-or-STANDS-downgraded rides R31.
- Open-count fork RESOLVED: R28 open-28 prediction formally SUPERSEDED by
  R38 adjudication (convention-delta, no fault); open 30 adopted verdict-wide.
- R31 owns next verdict (R30 demotes to history once R31 files; R29 already
  demoted SUPERSEDED-inline per R30 draft queue).
