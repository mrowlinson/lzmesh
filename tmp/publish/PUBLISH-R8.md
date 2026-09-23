# PUBLISH-R8 — publish-readiness sheet (R7 + IOS-R4 + R14-FLOOR + A52 + #84)

Basis (wall): PUBLISH-R7 (NO, 10/11, G8 11/13 lane-grade, zero flips)
+ IOS-R4 (DUT-day DONE: 179/179 DUT==M38 IDENT, DIF-0; HOST 179/179 M38
TODAY with drift EXACTLY-29-WATCH refuse→accept lens==pin-n + other-150
byte-exact; WATCH-29 29/29 ACCEPT silicon; ONE-TREE-BEHIND-CLOSED
M38-vs-M38; FINDING-1 c19-CLI-no-fire + FINDING-2 u18-cap-caveat;
gaps-a/b/c/d non-blockers)
+ PINSET-R14-FLOOR (FLOOR-HELD 11/13: IDENT-PINS 11/11 cmp-verified +
DIF-WATCH 2/2 e5/h1 516B RAW first-0 shas recorded + GOLDEN-PINS 7/7
match + ENC-REGRESSION 18/18 IDENT on M38 CLI; pack9-bar set: 12/13 or
13/13 close paths; battery 14/14 NOT re-run, rides pack9)
+ AUDIT-R52 (SOUND: IOS-R4 SOUND-as-carried 179/179 table-coherent +
WATCH-29 29/29 lens==n + drift-29/census-143 arithmetic exact +
one-tree-behind-CLOSED coherent; R48 SOUND 2+1+0 exact open-29 P0/P1
HOLD; 0 faults, 8 INFO F1-F8)
+ MAILBOX #84 tail (R48 2+1+0 FILED: IOS-R4 + PUBLISH-R7 DIRECT FIRST +
#81 intake; open 30→29 −1 IOS-intake SATISFIED-CLOSED; P0 1→1 P1 1→1;
gate-delta-vs-#83 UNVERIFIED at #84 write — R52 ENOENT + R51 unread +
#83-tail unread there; #83 tail + A52 read DIRECT HERE, #84 gaps
REPAIRED except R51 which stays second-hand via #83).
PUBLISH-R3/R4/R5/R6 + all other lanes OUT OF WALL — unidentified rows
carried HOLD, never closed in-wall.

## (1) Gate table (21 gates; ZERO flips vs R7 — every gate HOLDS color)

| Gate | Color | Move | Why | Closer |
|------|-------|------|-----|--------|
| G1 | GO | HOLD | zero warnings (R7 carry + IOS-R4 sim_m38/host_m38 0 + R14 enc+harness 0) | — |
| G2 | GO | HOLD | 933/0 M38-carried same-freeze; PINSET 90/90 triple-corroborated; R3 sanitizer-axis 4th corroboration; IOS-R4 host 179/179 TODAY + R14 ENC 18/18 corroborate shape, T5-EXTENDED caveat untouched | caveat: T5-EXTENDED wall-lift; support: R1/R2/R3/PINSET-DIRECT bank |
| G3 | GO | HOLD | selftest OK (R14 selftest_pack1=0 all 26 runs corroborates) | — |
| G4 | GO | HOLD | GO-STALE (smoke PASS 1232/0 FRESH R23 88.2s; R3 smoke-input leg corroborates) | — |
| G5 | NO-GO | HOLD | decode-leg MERGED-TAIL-SUBSTANTIAL-WITH-P0-OPEN (R7 carry); WATCH-29 silicon = H4 corroboration, NEVER-CLOSE per A52 (never-cites EXTENDED IOS-closes-P0/silicon-closes-P0); one-vendor = publish hard-blocker STANDS | REGRIND-GREEN + R31 grade (one-vendor caveat ceiling) |
| G6 | NO-GO | HOLD | P0-TAIL-SUBSTANTIAL regrind-gated (R7 carry): decode-axis CLOSED verdict-grade; THREE asterisks carry; #53/#58 + 62880B + B1 hi-leg + keyed/b8-key carry; A52 triple-confirms bar UNCHANGED | TAIL-REGRIND GREEN (sole gate) → R31 re-grade |
| G7 | GO | HOLD | zero-code contact only | — |
| G8 | NO-GO | HOLD (strengthened-in-red) | EMISSION-LIVE lane-grade FLOOR-PINNED: R14 11/13 HELD (IDENT 11/11 cmp-clean + DIF e5/h1 first-0 shas recorded as pack9-hold keys + GOLDEN 7/7 no-drift + ENC 18/18 IDENT) + pack9-bar set (11/11 + 2/2-adjudicated + 7/7 + 18/18+battery; close paths 12/13 or 13/13); IOS-R4 adds NO emission legs (ENC 18/18 golden-exact both, Q11-line UNCHANGED per A52); verdict-grade STILL OWED at R31; DIFs = e5 multi-token parse + h1 HUF payload (pack6f-gap-4, implementation not query) + H3 + u18-skew p33..56 (R50-F4 Q-item) + pack2-43B-source parent-owed + Q11 BODY-1B erratum; F4 CLAIMED / F3 carries | multi-token parse + HUF payload emission + H3 + skew-probe + Q11-grade (pack6d/6e/6f/7/8 + Q14/Q15 + R14-pack9) at R31 |
| G9 | GO | HOLD | holds, no new evidence | — |
| G10 | GO | HOLD | holds, no new evidence | — |
| G11 | NO-GO | HOLD | MAJOR, no new evidence | owning lane per prior verdict (out of wall) |
| G12 | NO-GO | HOLD | UP-HOLD: Q7 UPHELD + T4 unrun + Still-OPEN-6; T4-record-close ≠ T4-run | T4 run + Still-OPEN-6 |
| G13 | GO | HOLD | holds, no new evidence | — |
| G14 | NO-GO | HOLD | no new evidence (breadth) | R-130 / fullbattery breadth |
| G15 | GO | HOLD | 62880B gap persists (R7-carried), o79-guard MANDATORY | — |
| G16 | GO | HOLD | UNQUALIFIED (B2-only scope; R7 carry; u18-cap-caveat c042/c043 is pin-batch CLI-path record per A52, NOT a B2 contact — kept distinct from pack8 u18-skew p33..56, no conflation) | — (bare GO; gap-i + Q13-1B cheap confirmatory non-blocking) |
| G17 | NO-GO | HOLD | no new evidence | owning lane per prior verdict (out of wall) |
| G18 | NO-GO | HOLD | no new evidence | owning lane per prior verdict (out of wall) |
| G19 | NO-GO | HOLD | UP-HOLD re-grade-owed, residuals UNCHANGED (no new sanitizer evidence in-window; R3 CLEAN M38 direct + 7 gaps ride; A52 adds no sanitizer legs) | R1/R2/R3/PINSET-DIRECT → M38-CLEAN-with-residuals + F2 R7R1-29 feed + F3 Linux/M9 + A49-F1 one-liner |
| G20 | NO-GO | HOLD | license memo-only | license decision beyond memo (coordinator) |
| G21 | NO-GO | HOLD | DOWN-IN-RED STALER-57/18 (was -53/18 R7: R30 verdict-count 18 + mailbox rounds through #84; H47 packet-10 staged #82; H48 owns next; #84 "54/18" is R48-window truth only, stale-by-three HERE per A52-F5 pattern) | other-side merger applies H38..H48 (+ deltas) |
| wall | GO | HOLD | docs-only, allowed lanes | R22-direct + COMP-R10 folds (noted not filled) |
| iOS | GO | HOLD (ADVANCED-in-green) | DUT-day DONE DIRECT (IOS-R4 179/179 IDENT, DIF-0, primary UDID, zero fallbacks, rc∈{0,10}, stderr-silent-358) + M38 re-green DONE (host_m38 179/179 TODAY + sim_m38 fresh-TODAY zero-warnings ad-hoc-signed) + ONE-TREE-BEHIND-CLOSED (M38-vs-M38, enc verbatim since M35, same sim/UDID, Pal-vs-Msh rename-only zero-deviation) + audit-upheld A52 + triage-folded R48 (IOS-intake SATISFIED-CLOSED, open 30→29); WATCH-29 silicon corroborates H4 (never-close); CAVEAT-A/B carried-not-adjudicated; gaps-a/b/c/d NON-BLOCKERS (sim-per-precedent, u32-fire-ENC, M36-rig-out-of-wall, void-r018-batch caught-by-scoring); DUT-day-DONE / IOS-R4-CLOSED / one-tree-behind-CLOSED cites now CORRECT per A52-F4 (keep "verdict-grade rides R31" attached; never cite IOS-verdict-graded / silicon-closes-P0) | verdict-grade R31 + u32-fire-ENC + u18-cap pin-batch (CLI-path absolute; rig exempt-or-re-cap) |

Count: 10 GO + wall/iOS GO; 11 NO-GO. Zero flips.

## (2) B-row dispositions (B1..B11 + P0 row; iOS evidence closes NOTHING)

| Row | Disp | Cite |
|-----|------|------|
| B1 | HOLD | promotion prerequisite ("promote only after B1+B5"); content not in read-allow → carry, never close in-wall |
| B2 | CLOSE | B2-P1-CLOSED + CC-CLOSED + FLOORS-CLOSED + T4-RECORD-CLOSED (R7 standing); RAW-89 exact-shape redrive rides regrind (B2-RAW-asterisk, NOT a B2 reopen); u18-cap-caveat is pin-batch record, not B2 contact |
| B3 | CLOSE | B2/B3 CLOSE on R11-verified; 469 CLOSED-via-R21 (R7 standing) |
| B4 | HOLD | R7 COMPLETE VALID (M36 DUT) + R23 decode-axis tail GREEN on M38; IOS-R4 corroborates M38-on-silicon but closer UNCHANGED (silicon-accept never-closes P0) | closer: REGRIND-GREEN + R31 grade |
| B5 | HOLD | promotion prerequisite; content not in read-allow → carry |
| B6 | DROP | retired per #43 — not CLOSE/HOLD |
| B7 | DROP | retired per #43 — not CLOSE/HOLD |
| B8 | HOLD | R14-FLOOR 11/13 HELD lane-grade STRENGTHENS floor (IDENT 11/11 + DIF shas + GOLDEN 7/7 + ENC 18/18 + pack9-bar with 12/13-or-13/13 close paths) but verdict-grade not in read-allow → carry, never close in-wall; IOS-R4 adds zero emission legs (A52 Q11-line-UNCHANGED) | closer: 13/13 (parse + payload implementation) + R31 identity grade |
| B9 | HOLD | same as B8 (identity pair; floor HELD, verdict-grade owed) | closer: 13/13 + R31 identity grade |
| B10 | HOLD | sanitizer pair; R3 CLEAN M38 direct (R7 carry); no new sanitizer evidence in-window | closer: R1/R2/R3/PINSET-DIRECT + F2 R7R1-29 feed + residuals |
| B11 | HOLD | same as B10 (sanitizer pair) | closer: R1/R2/R3/PINSET-DIRECT + residuals |
| B-NEW P0-R7R1-track | HOLD | P0-TAIL-SUBSTANTIAL regrind-gated (R7 carry + audit-upheld x8 via A52; SOLE P0, stays OPEN until REGRIND-GREEN; A52 never-cites EXTENDED: IOS-closes-P0 / silicon-closes-P0) | closer: TAIL-REGRIND GREEN → R31 P0-close grade + G6/G5/dec98→99 |

L0-COMP: folded per #43/#44 ("fold L0 ruling"); ticket OPEN sufficient-as-open, decision
UNBLOCKED decoder-axis, v2 addendum OWED (32.9% HUF-mass 4389/13325 + option-B run-list +
option-C criteria/deadline + Q6 second-witness cite); e00 43B LANE-OUT, e00 RAW n+6;
zero L0 contact at IOS-R4/R14/#84 verified second-hand via A52.
Direction hygiene: decoder-REFUSE vs oracle-ACCEPT / u6x residual-refuse / P0-R7R1
refuse-side ONLY (R39 reword DONE; never cite inverted forms or GAPLOG
"closed" as verdict-grade; stale titles GAPLOG-u7-L1 + u6-FLUSH5 + R29 noun owed at
draft/merge edit, wording-only, M38 did NOT reword). A52-F3 wording adopted HERE:
cite "PUBLISH-R7-blocker-8", never bare "iOS-8".

## (3) Blockers ranked

1. TAIL-REGRIND post-M38 (TOP, sole P0 closer): parent-sanctioned LONG run ONLY
   (R23-FLUSH4 recipe + R30 binding bar, A52 triple-confirmed UNCHANGED):
   frozen M38 port_cli 549d27ab + fullrun.py 11x7 seeds 0..76 +
   summary_fulltier.json anchors (59752 cells, ENC 16794, DEC 0 expected
   post-fix, ADV 0). FULL 59752 DEC=0 + ENC==16794 + COMP==45.2% EXACT +
   RAW-89 exact redrive + N4 CC 60-vs-64 reconcile + N5 acceptance ceremony
   (wording settled "demonstrated, acceptance-owed") + N8/F2 re-confirm +
   fresh `make unit` + twobuild re-run. ANY ENC/COMP delta = build
   contamination flag (enc sha-identical + H4 dec-only). Vehicle:
   TAIL-RUN-R2 (regrind-only) or parent-direct; tree moves => fresh freeze
   + full Blocks 1-4 re-run. Closes P0. Gates G6 + G5-decode-leg + dec98→99
   + B4 + B-NEW. (R30-1; #84-1; storm-runners cannot satisfy per #84)
2. R31 VERDICT (OWNS, not yet filed): P0-close grade post-REGRIND-GREEN +
   Q11-GRADE DIRECT w/ pack6d-H1 + pack6e-H2 + pack6f-solver/emission +
   pack7-identity + pack8-T5/resweep + Q15-inputs + Q14-grade (g4/g5/errata/
   estimator) + IOS-R4-grade + PUBLISH-R7-fold + R14-FLOOR-fold -> G8/H1/H2
   REAL + pack8-identity grade (11/13 HELD + 14/14 battery + e5/h1 coverage
   gaps + u18-skew Q-item) + R7-DIRECT first-hand + 77-pin DIRECT +
   F3 enumerate-or-soften + F4-exhibit-or-STANDS-claimed + R1/R2/R3/
   PINSET-DIRECT -> G19 REAL + A38-INFO-2 bytes + A49-F1/F2/F3 + R50-F3/F4
   + R51-F2/F4/F5 + R52-F3/F7-nit disposition + R39-F5 R20-spot +
   R42..R48-fold + A48/A49/A50/A51/A52-fold confirm + PUBLISH-R5/R6/R7 fold
   + ~98%→? re-derive. GRANTS (full tmp/ paths): Q11/Q14/Q15-ANSWERS +
   pack6e/pack6f/pack7/pack8 records + R14-PLAN + R14-FLOOR + IOS-R4-RECORD
   + PUBLISH-R7 + DIVERGENCE-R7 + RUN-R7 (tmp/fullbattery/round7/) +
   R26-text + R20-text + R1/R2/R3/PINSET (+ R3 r3work logs). (#84-2
   extended with A52/R14-FLOOR/#82/#83/#84; #84-grant-list + R51-F4-gate-day
   PACK8-RECORD-emit-side second-hand via #83)
3. EMISSION-IDENTITY push (enc94, lane-grade LIVE 11/13 HELD): R14 floor
   pins covered shapes byte-ident (IDENT 11/11 + GOLDEN 7/7 no-drift +
   ENC 18/18 IDENT); DIF-WATCH shas (e5 `e85e2078…` / h1 `76b81f73…`)
   recorded as pack9-hold keys; pack9-bar set (close paths 12/13 or 13/13
   IDENT); T5-shape CLOSED (h6 + t5b IDENT p<=56 no-H); identity-13/13
   path = e5 multi-token parse (2-token: tc=2 litc=44, scheduler/parse) +
   h1 HUF payload emission (symbol order, batch-40 deal, suffix pass,
   pads, index, footer — pack6f gap-4 still open) — implementation, NOT
   query (Q16? NO: inputs filed); still owed: H3 payload-decode +
   per-vector TOTAL C via parse/counts + nSym-binding case + overflow
   path + u18-skew-probe (p33..56 lit-HUF-vs-RAW, R50-F4 Q-item, rides
   Q15-probe-half-or-standalone) + pack2-43B-body source (parent-owed) +
   Q11 BODY-1B erratum + estimator table-cost-model revision (g2-line) +
   ib1-trunc + U3/PAD1-verify + 2nd-HUF + meta/maxlen + tie-break
   port-compare + bo-fold + Test4-T-HUF + T6-enc + enc-reverify + rig HUF
   rows. Enc moves on emission bytes only. (R14-FLOOR; #84-3; R7-blocker-3
   narrowed: floor now PINNED with hold-keys, battery re-run rides pack9)
4. R1/R2/R3-DIRECT + PINSET-DIRECT grants → G19 REAL (M38-CLEAN-with-
   residuals: oracle-linked smoke/full + leaks + longer soak +
   structured-frame + F2 R7R1-29-exact feed + F3 Linux/M9 + grammar-M38 +
   full-tier + CLI-battery) + R33b remainder (#51 + A33-F1/F2/F5/F6 +
   #49-final-flush) + R39-F5 R20-spot ride same intake. (R7-blocker-4
   carried; #84-4)
5. Q15-ROUND probe half FRESH number AFTER REGRIND-GREEN-preferred
   (pack7-ask half CLOSED 5/5 + audit-upheld + triage-folded; probe half:
   gap-i 9-pair SPOT + F4 1-decode headroom-7 + F3 19-vec replay +
   Q13-1B-form WATCH-record (zero probes, record-only) + tc14 1-probe +
   R50-F4 skew-probe candidate; coordinator/queryprobe confirms; Q14
   CONSUMED, never Q13-cited per A37-F1). Owner: queryprobe/runner.
   (#84-5; R7-blocker-5 split-recorded)
6. NEXT-AUDIT (number coordinator-confirms; A44/A45/A46/A48/A49/A50/A51/A52
   CLOSED on scopes, never re-open; OWNS: R45/R46/R47/R48/R31/R44 fold
   check + Q15-grade + pack7/pack8-identity + R14-FLOOR check + IOS-R4
   check + PUBLISH-R7 check + ENC-VERIFY + R3-sanitizer + DUT-readiness +
   estimator-revision + H45/H46/H47 + #73..#84 folds + A47/A48/A49/A50/A51/
   A52 + F3/F4 exhibits + A38-INFO-2 + R7-DIRECT + pack6e-H2 + pack6f/7/8
   + R2/R3-verdict-legs + A49-F1 one-liner + R50-F3/F4 + R51-F2/F4/F5 +
   R52-F3/F7). (#84-6 extended with R14-FLOOR/A52/#82/#83/#84)
7. H48 packet (NEXT derivation packet; H47 packet-10 STAGED #82
   derivation-side — R7-item-7 "H47 packet" label SUPERSEDED: H48 OWNS
   R47-row + A50-row + A51-row + R31-row-if-filed + DUT-day-row-AVAILABLE
   (IOS-R4 filed; derivation-owns-filing per A52/R48) + IOS-R4-row +
   PUBLISH-R7-row + #77/#78/#80/#81/#82/#83/#84 intake; additive over
   H38..H47; F5-wording-confirm + R51-F5 pack9-wording ride; merger
   applies H38..H48). (#84 carries + #83-H48-owns + A52-H48-available)
8. iOS DUT-day DONE — SATISFIED-CLOSED (was STAGEABLE R7-blocker-8):
   IOS-R4 179/179 DIRECT + M38 re-green DONE + A52 SOUND + R48-folded
   (IOS-intake SATISFIED-CLOSED, open 30→29); PUBLISH-R7-blocker-8 premise
   SUPERSEDED-HERE (no fault — R7 predates IOS-R4). Remains (non-blocking):
   verdict-grade R31 + CAVEAT-A/B carried + u32-fire-ENC gap + u18-cap
   pin-batch (CLI-path absolute; rig exempt-or-re-cap) + sim-per-precedent
   record. Task-3 OL SPLIT prediction + CAVEAT-A/B ride DUT-day record.
9. R8? NO CLAIM (no R8 artifact in R8 read-allow; nothing to rank — R7
   same posture "fold-if-filed". If an R8 round files, fold at next
   publish refresh; never invent its contents.)
   13/13? NO — 11/13 HELD (floor live with hold-keys; DIFs recorded;
   pack9-bar set with 12/13-or-13/13 close paths; parse + payload
   implementation owed).
   M38-commit? PARENT-OWED carries (see §5; freeze re-verified live TODAY
   by IOS-R4 + R14 M38-CLI legs).
   LICENSE? decision carries (see blocker-10; G20 memo-only).
   L0? decision + v2 addendum carry (see blocker-11; zero L0 contact
   in-window second-hand via A52).
10. LICENSE G20: memo-only → decision. (carried; coordinator)
11. L0-COMP decision + v2 addendum (32.9% + B-list + C-criteria + Q6-cite;
    e00 LANE-OUT). (carried)
12. Post-R11 confirmatory: T4 (ZERO decodes) + T5-FROZEN-hygiene + q1-gate +
    pre-gates L0[6]/Pass0/R16 + sanitizer residuals (R3 filed; F2/F3/
    grammar/oracle-smoke/full-tier/CLI-battery/soak carry) + IOS-R4
    residue (u32-fire-ENC; u18-cap pin-batch; sim-per-precedent) +
    (floor,cap) sweep + triple-arm moot-or-redesign + small-cap INFO +
    S5.5 (k,g) + P3-fallback BEFORE P3 + solver + P2→P4 → VERDICT
    (PACK1-COUNT-REPLAY at P4 weakest, 8+u7-ninth+R23-tenth).
    (R7-blocker-12 extended with IOS-R4 residue + #84-7)
13. Carries (no lane action): M38-commit PARENT-OWED (see §5) + INFO-2
    byte spot-verify (r011/FLIP lenc + r017==Q8-FLIP; A43-F6/F7/F8 +
    A38-INFO-2 ride R31/NEXT-AUDIT) + A49-F1 one-liner (66384-vs-63824
    delta; #83/#84 second-hand) + F6-remainder one-liner (R39-rerun-4/8) +
    A44-DIRECT + #68 + R41-fold + PUBLISH-R5-direct owed + A47-DIRECT
    owed (second-hand #73/#74/A48) + H44/H46-DIRECT owed (staged
    intake-grade) + A50/A51-DIRECT owed (mailbox-grade #81/#83; R48
    did-NOT-fold per A52-F2 scope substitution — #81-item-4 + #83-item-4
    "R48 OWNS" superseded-in-part) + R50-F3/R51-F2 battery-14 enumerate
    (R48-leg LAPSED per A52-F6; parse-fold leg carries) + R51-F4 gate-day
    PACK8-RECORD-emit-side + R51-F5 pack9-wording + R52-F3/F7 nits
    (wording/prose, verdict-immune) + R36-notes DIRECT OPTIONAL-low-value
    + T5-EXTENDED wall-lift (G2 caveat) + T5-full remainder + wrap
    #53/#58 (credit ONLY M23 T6 7/7; compverify 7/7 + cross-legs owed) +
    M12 rerun + pins batch (TC1/trailing/R10/R11 + R12-refuse DONE-
    via-PINSET + iOS absolute DONE-via-IOS-R4 + u18-cap exempt-or-re-cap)
    + Q7-followups + budget-cap ruling (coordinator per-round) +
    two-build + perf-GAPs/docs/license batch + cleanup HELD (0 freed).

## (4) Promotion rule restated

Publish? NO. Promote ONLY after B1+B5 CLOSED (#43/#44 rule, carried all five sources).
Hard-blockers THREE, all NARROWED-or-advanced (R7; #84): (a) P0-R7R1 regrind-gated
(decode-axis CLOSED verdict-grade + audit-upheld x8, full-span re-grind owed —
same bar as R7, deeper upheld); (b) emission bytes PARTIAL lane-grade
(covered-shape 11/13 IDENT FLOOR-PINNED with hold-keys + T5-shape CLOSED +
header seam live, e5-parse + h1-payload ZERO — narrower than R7 unpinned
11/13 but verdict-grade still absent); (c) H2/H3 parent-side (H2-FLAG-SET
intake-grade + H2-rollback-TAKEN@h6 first-hand per R43, H3 payload owed).
iOS DUT-day DROPS OUT of the open list (SATISFIED-CLOSED lane-side: run DONE
+ M38 re-green DONE + audit-upheld + triage-folded; verdict-grade rides R31).
Two-build M38 leg DONE (PASS/PASS one-vendor) — grades at verdict, ceiling
stays PASS-WITH-CAVEAT, never full two-vendor PASS. B2/B3 + B2-REFUTE/P1 + CC
+ FLOORS + T4-record rows CLOSED — promotion path = REGRIND-GREEN + R31-grade
+ e5-parse/h1-payload emission + B1/B5.

## (5) M38-commit note

M38 freeze 549d27ab (1928 lines, 70901B, diff-vs-M36 EXACTLY 2 hunks: H4 +49/-0
@@ -599,6 +599,55 @@ + pre-existing 1-line comment shifted +49; non-H4 code
untouched; zero warnings; single-freeze: unit/smoke/R7R1/PINSET/ACC51/twobuild ALL
under 549d27ab, extended R23 B1-B3 + smoke-fresh + R3 full sanitizer sweep +
IOS-R4 host/sim redrive TODAY (dec 549d27ab + enc c605ad41 verbatim-since-M35
+ cli c1d663cb + header c5f46459, all re-verified live) + R14-FLOOR M38-CLI
legs (ios_golden_cli sha d055b234) under same freeze) is STAGED-UNCOMMITTED:
port tree is not a git repo (no commit hash; no commits per merge brief —
parent commits). Carry as parent-owned item, never a triage row
(rerun-items-never-rows). TAIL-REGRIND must run on this exact freeze (H4 + 1
comment line expected per A42-N8, SATISFIED R23/R30); any post-freeze edit
voids M38+R23+R3+IOS-R4+R14 proofs (933/0 both opts, 1232/0 fresh, 29/29
4-way, 90/90, 352/352, 47/47, 9/9, PASS/PASS, 90.5M soak clean, 179/179 DUT
IDENT, 11/11 floor IDENT) and forces fresh freeze + full Blocks 1-4 re-run
per R30 binding bar.

## (6) Publish-distance note

Distance-to-publish, nearest-first (verdict owns percent; R8 read-allow carries
~98% dec98/enc94/ver99/pub55 — enc evidence-side FLOOR-PINNED at 11/13
lane-grade but enc94 re-derives at R31, never here):
1. TAIL-REGRIND GREEN (sole P0 closer; gates G6 + G5-decode-leg + dec98→99).
2. R31 grade (P0-close + Q11-grade + IOS-R4-grade + R14-floor-grade + DIRECT
   folds + identity grade + re-derive).
3. Emission remainder: e5 multi-token parse + h1 HUF payload (implementation,
   inputs filed, hold-keys recorded, no new oracle bytes) + H3 + skew-probe +
   verdict grade. Pack9-bar set: 12/13 or 13/13 close paths.
4. Promotion gate B1+B5 (contents out-of-wall; no movement possible in-wall).
5. Structural: two-build two-vendor absent (ceiling PASS-WITH-CAVEAT) +
   LICENSE decision + L0 decision/v2 (both coordinator).
Shortest path to a publishable delta: regrind-GREEN → R31 → 13/13 + payload.
iOS leg CLOSED lane-side (DUT-day DONE + M38 re-green DONE) — publish-distance
shortens on iOS-axis only. Nothing in R8 shortens the B1+B5 or decision legs.

## Gaps / debts (R8 read-allow limits)

- R7 graded SECOND-HAND at verdict (R30 did NOT deliver R7-DIRECT — out of allow;
  DIRECT fold OWED R31; R48 folded PUBLISH-R7 triage-side, verdict-grade rides
  R31 per A52).
- Q11-grade OWED at verdict (pack6d-H1 + pack6e-H2 + pack6f-solver/emission +
  pack7/pack8-identity + Q14-g4/g5/errata/estimator + Q15-inputs = triage/mailbox/
  packer-intake-grade, not verdict-grade; DIRECT fold OWED R31).
- B1/B5/B8/B9 contents + G11/G17/G18 prior bases out of wall (PUBLISH-R3/R4/R5/
  R6 + prior verdicts unreadable) — carried HOLD, closers named only where
  sources name them.
- R51 second-hand via #83 ONLY (not in R8 read-allow): R51-F2/F4/F5 + battery-14
  + gate-day-grant + pack9-wording ride R31/NEXT-AUDIT as mailbox-grade; never
  close in-wall. #84 "R51 unread" NOT repaired here (same posture, different
  reason — wall, not fs).
- R14 battery 14/14 NOT re-run (pack8-state enc unchanged = lane-carried claim:
  same tree pack8 greened on; pack9 re-run owns fresh battery + fresh verdict
  on the claim).
- #84 self-reported gaps REPAIRED HERE except R51: "R52 ENOENT / audit OWED"
  SUPERSEDED (A52 FILED, folded DIRECT HERE); "gate delta UNVERIFIED"
  SUPERSEDED (#83 tail read DIRECT HERE); "R48 owns-list NOT this scope"
  CONFIRMED via A52-F2 (scope substitution disclosed, remainder rides
  next-triage + R31).
- R7-blocker-8 "DUT-day STAGEABLE" SUPERSEDED (IOS-R4 DONE; PUBLISH-R7-blocker-8
  premise, no fault). R7 "M38 re-green owed" SATISFIED (host 179/179 TODAY +
  sim fresh-TODAY). R7 "one-tree-behind" CLOSED (M38-vs-M38). R7 G21-53/18
  SUPERSEDED by 57/18 HERE (mailbox through #84). #84 "G21-54/18" is
  R48-window truth only (stale-by-three HERE). R7-item-7 "H47 packet" label
  SUPERSEDED (H47 packet-10 STAGED #82; next packet is H48).
- R51-F2 battery-14 R48-leg LAPSED per A52-F6 (R47/R48 did-NOT-enumerate);
  parse-fold leg carries. Gate-day runner uses ALL-OK exit-0, not prose sum.
- A52-F7 nit carried (IOS-R4 §1 prose omits CC 44B triple D022-D024 + R19
  singles D083-D088; table authoritative, verdict-immune; enumerate fully at
  next touch).
- INFO-2 byte spot-verify (r011/FLIP lenc + r017==Q8-FLIP) still owed (A43-F6/F7/F8
  one-liners + A38-INFO-2 bytes ride R31/NEXT-AUDIT).
- F4 downgrade applied: R4 text "F4 satisfied" is SUPERSEDED — F4 = CLAIMED per
  R39-F1/R29/R30 (exhibit absent); F4-exhibit-or-STANDS-downgraded rides R31.
- Open-count fork RESOLVED: R28 open-28 prediction formally SUPERSEDED by
  R38 adjudication (convention-delta, no fault); open 29 adopted verdict-wide
  (R48 30→29 −1 IOS-intake SATISFIED-CLOSED).
- R31 owns next verdict (R30 demotes to history once R31 files; R29 already
  demoted SUPERSEDED-inline per R30 draft queue).
