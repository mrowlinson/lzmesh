# PUBLISH-R9 — publish-readiness sheet (R8 + R14-FULL + SPECAMEND-R1 + R51 + #89)

Basis (wall): PUBLISH-R8 (NO, 10/11, G8 11/13 floor-pinned, zero flips)
+ PINSET-R14-FULL DIRECT (GREEN 13/13-CLOSED: IDENT 13/13 cmp-clean +
WATCH 2/2 IDENT-close u33/u35 + GOLDEN 7/7 + L106-t5b-typo erratum +
ENC-REGRESSION 18/18 IDENT on M38 CLI + battery 14/14 CITED + spot-4
re-greened + pack9-bar MET + u34-bar set; pack9-state enc 262577B/7413L
sha `0a4122e0…`, zero warnings, selftest=0 x26, zero oracle)
+ SPECAMEND-R1 DIRECT (2 S3.10 slips + v3-candidates + golden proofs;
pack9 arms CLEAN; v2 FROZEN zero edits; v3-compile + decoder/testlane +
non-u33/u35-arm audits parent-side)
+ REFRESH51 DIRECT FIRST (A54 + R14-FULL folded; open 29 HOLD; P0 1
TAIL-SUBSTANTIAL regrind-gated; P1 1; G21-61/18; Q11-CONSUME NARROWED;
H50-owns-next; zero new rows)
+ MAILBOX #89 tail (R14-FULL + SPECAMEND-R1 + A54 folded; R54-owed rows
STALE-superseded; R8 6/11 carried-as-#87-stated; G21-62/18; 10/21 HOLDS;
R30 still owns).
A54 + R8-6/11 second-hand via R51/#89 ONLY (not in R9 read-allow
DIRECT) — carried, never closed in-wall. PUBLISH-R3/R4/R5/R6/R7 +
all other lanes OUT OF WALL — unidentified rows carried HOLD.

## (1) Gate table (21 gates; ZERO flips vs R8 — every gate HOLDS color)

| Gate | Color | Move | Why | Closer |
|------|-------|------|-----|--------|
| G1 | GO | HOLD | zero warnings (R8 carry + R14 enc+harness 0, both build logs empty) | — |
| G2 | GO | HOLD | 933/0 M38-carried same-freeze; PINSET 90/90 triple-corroborated; R3 sanitizer-axis 4th corroboration; IOS-R4 host 179/179 TODAY + R14-FULL 13/13 + ENC 18/18 corroborate shape, T5-EXTENDED caveat untouched | caveat: T5-EXTENDED wall-lift; support: R1/R2/R3/PINSET-DIRECT bank |
| G3 | GO | HOLD | selftest OK (R14 selftest_pack1=0 all 26 runs corroborates) | — |
| G4 | GO | HOLD | GO-STALE (smoke PASS 1232/0 FRESH R23 88.2s; R3 smoke-input leg corroborates) | — |
| G5 | NO-GO | HOLD | decode-leg MERGED-TAIL-SUBSTANTIAL-WITH-P0-OPEN (R8 carry); R8-6/11-partial second-hand (DEC cum 0 vs R7-cum-22, ENC cum EXACT every slice) = UP-pressure-within-red, never close; WATCH-29 silicon = H4 corroboration, NEVER-CLOSE per A52; one-vendor = publish hard-blocker STANDS | REGRIND-GREEN (R8 11/11 or parent vehicle) + R31 grade (one-vendor caveat ceiling) |
| G6 | NO-GO | HOLD | P0-TAIL-SUBSTANTIAL regrind-gated (R8 carry, R51 reconfirms bar UNCHANGED, A54 adds no decode legs per R51/#89) | TAIL-REGRIND GREEN (sole gate) → R31 re-grade |
| G7 | GO | HOLD | zero-code contact only | — |
| G8 | NO-GO | HOLD (strengthened-in-red, 2nd time) | EMISSION-LIVE lane-grade FULL-PINNED: R14-FULL 13/13-CLOSED (IDENT 13/13 cmp-clean + WATCH e5/h1 IDENT-close u33/u35, pack8 hold-keys `e85e2078…`/`76b81f73…` SUPERSEDED by IDENT + GOLDEN 7/7 no-drift + ENC 18/18 IDENT + battery-cited + spot-4) + pack9-bar MET + u34-bar set (hold-while-generalizing); verdict-grade STILL OWED at R31; pinned classes DONE (e5-class-sequential + L1-no-take lit-HUF, pack6f-gap-4 class-CLOSED), generalization ZERO (pack9 gaps 1-4: u33 L5/L9 + class-narrow + u35 L1-only/n-cap/B-TAB + u4 ties) + H3 + u18-skew p33..56 + pack2-43B-source parent-owed + Q11 BODY-1B erratum + L106-t5b-typo fix owed + SPECAMEND v3-compile parent-side (identity UNAFFECTED — coverage math already fixed-rule); F4 CLAIMED / F3 carries | u34-hold GREEN + generalization + H3 + skew-probe + Q11-grade (pack6d/6e/6f/7/8 + Q14/Q15 + R14-FULL-grade + SPECAMEND-grade) at R31 |
| G9 | GO | HOLD | holds, no new evidence | — |
| G10 | GO | HOLD | holds, no new evidence | — |
| G11 | NO-GO | HOLD | MAJOR, no new evidence | owning lane per prior verdict (out of wall) |
| G12 | NO-GO | HOLD | UP-HOLD: Q7 UPHELD + T4 unrun + Still-OPEN-6; T4-record-close ≠ T4-run | T4 run + Still-OPEN-6 |
| G13 | GO | HOLD | holds, no new evidence | — |
| G14 | NO-GO | HOLD | no new evidence (breadth) | R-130 / fullbattery breadth |
| G15 | GO | HOLD | 62880B gap persists (R8-carried), o79-guard MANDATORY | — |
| G16 | GO | HOLD | UNQUALIFIED (B2-only scope; R8 carry; u18-cap-caveat c042/c043 is pin-batch CLI-path record per A52, NOT a B2 contact — kept distinct from u18-skew p33..56, no conflation) | — (bare GO; gap-i + Q13-1B cheap confirmatory non-blocking) |
| G17 | NO-GO | HOLD | no new evidence | owning lane per prior verdict (out of wall) |
| G18 | NO-GO | HOLD | no new evidence | owning lane per prior verdict (out of wall) |
| G19 | NO-GO | HOLD | UP-HOLD re-grade-owed, residuals UNCHANGED (no new sanitizer evidence in-window; R3 CLEAN M38 direct + 7 gaps ride; A54 adds no sanitizer legs second-hand via R51/#89) | R1/R2/R3/PINSET-DIRECT → M38-CLEAN-with-residuals + F2 R7R1-29 feed + F3 Linux/M9 + A49-F1 one-liner |
| G20 | NO-GO | HOLD | license memo-only | license decision beyond memo (coordinator) |
| G21 | NO-GO | HOLD | DOWN-IN-RED STALER-62/18 (was -57/18 R8: #89 latest-declared through #89; R51-61/18 stale-by-one HERE; R8-57/18 stale-by-five HERE; value-diff-preferred per A53-F3/A54-F4) | other-side merger applies H38..H50 (+ deltas) |
| wall | GO | HOLD | docs-only, allowed lanes | R22-direct + COMP-R10 folds (noted not filled) |
| iOS | GO | HOLD (carries R8 advanced-in-green) | DUT-day DONE lane-side (R8 standing: IOS-R4 179/179 + M38 re-green + ONE-TREE-BEHIND-CLOSED + A52 SOUND + R48-folded); ZERO new iOS legs in-window (R14/SPECAMEND/R51/#89 add testlane/spec/triage/audit/intake only); verdict-grade rides R31; CAVEAT-A/B + u32-fire-ENC + u18-cap pin-batch + gaps-a/b/c/d carry non-blocking | verdict-grade R31 + u32-fire-ENC + u18-cap pin-batch (CLI-path absolute; rig exempt-or-re-cap) |

Count: 10 GO + wall/iOS GO; 11 NO-GO. Zero flips vs R8.

## (2) B-row dispositions (B1..B11 + P0 row; R14-FULL + SPECAMEND close NOTHING verdict-grade)

| Row | Disp | Cite |
|-----|------|------|
| B1 | HOLD | promotion prerequisite ("promote only after B1+B5"); content not in read-allow → carry, never close in-wall |
| B2 | CLOSE | B2-P1-CLOSED + CC-CLOSED + FLOORS-CLOSED + T4-RECORD-CLOSED (R8 standing); RAW-89 exact-shape redrive rides regrind (B2-RAW-asterisk, NOT a B2 reopen); u18-cap-caveat is pin-batch record, not B2 contact |
| B3 | CLOSE | B2/B3 CLOSE on R11-verified; 469 CLOSED-via-R21 (R8 standing) |
| B4 | HOLD | COMPLETE VALID (M36 DUT) + R23 decode-axis tail GREEN on M38 + R8-6/11 GREEN-so-far second-hand (#87-stated: DEC cum 0, ENC cum EXACT); closer UNCHANGED (partial never closes; silicon-accept never-closes P0) | closer: REGRIND-GREEN (11/11) + R31 grade |
| B5 | HOLD | promotion prerequisite; content not in read-allow → carry |
| B6 | DROP | retired per #43 — not CLOSE/HOLD |
| B7 | DROP | retired per #43 — not CLOSE/HOLD |
| B8 | HOLD | R14-FULL 13/13-CLOSED lane-grade STRENGTHENS floor (floor 11/13 SUPERSEDED; IDENT 13/13 + WATCH IDENT-close + GOLDEN 7/7 + ENC 18/18 + pack9-bar MET + u34-bar set) but verdict-grade not in read-allow → carry, never close in-wall; SPECAMEND v3-candidates golden-proven lane-side, compile parent-side, identity UNAFFECTED | closer: u34-hold GREEN + generalization (pack9 gaps 1-4) + R31 identity grade |
| B9 | HOLD | same as B8 (identity pair; full HELD lane-side, verdict-grade owed) | closer: u34-hold + R31 identity grade |
| B10 | HOLD | sanitizer pair; R3 CLEAN M38 direct (R8 carry); no new sanitizer evidence in-window | closer: R1/R2/R3/PINSET-DIRECT + F2 R7R1-29 feed + residuals |
| B11 | HOLD | same as B10 (sanitizer pair) | closer: R1/R2/R3/PINSET-DIRECT + residuals |
| B-NEW P0-R7R1-track | HOLD | P0-TAIL-SUBSTANTIAL regrind-gated (R8 carry + R51 reconfirm bar-UNCHANGED + A54 upheld second-hand; SOLE P0, stays OPEN until REGRIND-GREEN; never-cites EXTENDED: R14-closes-P0 / 13/13-closes-P0 / specamend-closes-P0 per R51) | closer: TAIL-REGRIND GREEN → R31 P0-close grade + G6/G5/dec98→99 |

SPECAMEND rows are NOT B-rows: v3-compile (Slip-1 L329 + Slip-2 L327/L328;
L330/L331/L332 UNCHANGED; S3.13 re-confirm) + decoder/testlane S3.10 audit
(bug shape `+255+u32` / absolute-255-5B) + non-u33/u35-arm audit all
parent-side carries; pack9 arms u33/u35/u18/u19 CLEAN; v2 FROZEN untouched.

L0-COMP: folded per #43/#44 ("fold L0 ruling"); ticket OPEN sufficient-as-open,
decision UNBLOCKED decoder-axis, v2 addendum OWED (32.9% HUF-mass 4389/13325 +
option-B run-list + option-C criteria/deadline + Q6 second-witness cite);
e00 43B LANE-OUT, e00 RAW n+6; zero L0 contact in-window (R14-I06 r43 =
Q15-r defined-43B-input NOT e00; e5/h1 = Q15-p/q defined-inputs NOT e00;
SPECAMEND/A54/#89 add spec/audit/intake rows only — R51/#89 confirm, no L0
fault anywhere).
Direction hygiene: decoder-REFUSE vs oracle-ACCEPT / u6x residual-refuse / P0-R7R1
refuse-side ONLY (R39 reword DONE; never cite inverted forms or GAPLOG
"closed" as verdict-grade; stale titles GAPLOG-u7-L1 + u6-FLUSH5 + R29 noun owed at
draft/merge edit, wording-only, M38 did NOT reword). Cite
"PUBLISH-R8-blocker-8", never bare "iOS-8" (A52-F3 wording carries).

## (3) Blockers ranked

1. TAIL-REGRIND post-M38 (TOP, sole P0 closer): parent-sanctioned LONG run ONLY
   (R23-FLUSH4 recipe + R30 binding bar, R51 reconfirms UNCHANGED):
   frozen M38 port_cli 549d27ab + fullrun.py 11x7 seeds 0..76 +
   summary_fulltier.json anchors (59752 cells, ENC 16794, DEC 0 expected
   post-fix, ADV 0). FULL 59752 DEC=0 + ENC==16794 + COMP==45.2% EXACT +
   RAW-89 exact redrive + N4 CC 60-vs-64 reconcile + N5 acceptance ceremony
   (wording settled "demonstrated, acceptance-owed") + N8/F2 re-confirm +
   fresh `make unit` + twobuild re-run. ANY ENC/COMP delta = build
   contamination flag (enc sha-identical + H4 dec-only). Vehicle:
   R8-to-GREEN (6/11 GREEN-so-far second-hand via #87: Task-1 DONE +
   6 slices rc=1 + DEC cum 0 vs R7-cum-22 + ENC cum EXACT every slice +
   oracle pin no-drift + e00.zip intact; slices 42-76 + anchors + COMP +
   RAW-89 + N4/N5/N8/F2 + fresh unit + twobuild OWED; NOT re-verified
   HERE, RUN-R8 out of wall) or TAIL-RUN-R2 (regrind-only) or
   parent-direct; tree moves => fresh freeze + full Blocks 1-4 re-run.
   Closes P0. Gates G6 + G5-decode-leg + dec98→99 + B4 + B-NEW.
   (R30-1; #89-1; storm-runners cannot satisfy per #84)
2. R31 VERDICT (OWNS, not yet filed): P0-close grade post-REGRIND-GREEN +
   Q11-GRADE DIRECT w/ pack6d-H1 + pack6e-H2 + pack6f-solver/emission +
   pack7-identity + pack8-T5/resweep + Q15-inputs + Q14-grade (g4/g5/errata/
   estimator) + R14-FLOOR-fold + R14-FULL-grade (GREEN-13/13-CLOSED +
   IDENT-13 + WATCH-2-CLOSED-u33/u35 + GOLDEN-7 + ENC-18 + battery-cited +
   spot-4 + pack9-bar-MET + u34-bar + L106-erratum) + SPECAMEND-compile-note
   (2 slips + v3-candidates + v3-compile-notes; v2-frozen;
   decoder/testlane-audit parent-side) + IOS-R4-grade + PUBLISH-R7-fold +
   PUBLISH-R8-fold -> G8/H1/H2 REAL + pack8-identity grade (13/13 FULL +
   14/14 battery + u18-skew Q-item + generalization gaps) + R7-DIRECT
   first-hand + 77-pin DIRECT + F3 enumerate-or-soften +
   F4-exhibit-or-STANDS-claimed + R1/R2/R3/PINSET-DIRECT -> G19 REAL +
   A38-INFO-2 bytes + A49-F1/F2/F3 + R50-F3/F4 + R51-F2/F4/F5 + R52-F3/F7-nit
   + R53-F1..F4 + R54-F1..F5 disposition + R39-F5 R20-spot + R42..R51-fold +
   A48/A49/A50/A51/A52/A53/A54-fold confirm + PUBLISH-R5/R6/R7/R8 fold +
   ~98%→? re-derive. GRANTS (full tmp/ paths): Q11/Q14/Q15-ANSWERS +
   pack6e/pack6f/pack7/pack8 records + R14-PLAN + R14-FLOOR + R14-FULL +
   SPECAMEND-R1 + IOS-R4-RECORD + PUBLISH-R7 + PUBLISH-R8 + DIVERGENCE-R7 +
   RUN-R7 (tmp/fullbattery/round7/) + RUN-R8 + round8/ logs + R26-text +
   R20-text + R1/R2/R3/PINSET (+ R3 r3work logs) + A54 + R50 + R51 + #88/#89
   to verdict allow. (#89-2 extended with R14-FULL/SPECAMEND/A54/R51/#89)
3. EMISSION-IDENTITY push (enc94, lane-grade LIVE 13/13-CLOSED): R14-FULL
   pins covered shapes byte-ident (IDENT 13/13 + GOLDEN 7/7 no-drift +
   ENC 18/18 IDENT); WATCH e5/h1 IDENT-close (u33 2-token concat-sequential
   parse tc=2 + u35 L1-only lit-HUF payload path; pack8 hold-keys
   SUPERSEDED by IDENT); T5-shape CLOSED (h6 + t5b IDENT p<=56 no-H);
   pack6f-gap-4 DONE class-scoped (e5-class-sequential + L1-no-take
   lit-HUF); identity-hold path = u34-bar GREEN (13/13 + 7/7 incl
   corrected t5b sha `33deeada8eaac3f…` + 18/18 + fresh battery 14/14,
   any miss = RED) while generalizing (pack9 gaps 1-4: u33 L5/L9 +
   class-narrow + u35 L1-only/n-cap/B-TAB + u4 ties) — implementation,
   NOT query (Q16? NO: inputs filed); still owed: H3 payload-decode +
   per-vector TOTAL C via parse/counts + nSym-binding case + overflow
   path + u18-skew-probe (p33..56 lit-HUF-vs-RAW, R50-F4 Q-item, rides
   Q15-probe-half-or-standalone) + pack2-43B-body source (parent-owed) +
   Q11 BODY-1B erratum + L106-t5b-typo fix (parent-owed) + estimator
   table-cost-model revision (g2-line) + ib1-trunc + U3/PAD1-verify +
   2nd-HUF + meta/maxlen + tie-break port-compare + bo-fold +
   Test4-T-HUF + T6-enc + enc-reverify + rig HUF rows. Enc moves on
   emission bytes only. (R14-FULL; #89-3 NARROWED; R8-blocker-3 narrowed:
   full now CLOSED lane-side with u34-hold bar, battery fresh-run rides
   u34)
4. R1/R2/R3-DIRECT + PINSET-DIRECT grants → G19 REAL (M38-CLEAN-with-
   residuals: oracle-linked smoke/full + leaks + longer soak +
   structured-frame + F2 R7R1-29-exact feed + F3 Linux/M9 + grammar-M38 +
   full-tier + CLI-battery) + R33b remainder (#51 + A33-F1/F2/F5/F6 +
   #49-final-flush) + R39-F5 R20-spot ride same intake. (R8-blocker-4
   carried; #89-6)
5. SPECAMEND v3-compile parent-side (NEW carry, non-blocking lane-side):
   Slip-1 L329 replace (lit_run:=lit; L330/L331 UNCHANGED) + Slip-2
   L327/L328 (u32-replaces-extra; Rest-255; L331-332 UNCHANGED) +
   S3.13 re-confirm (L333 cite STANDS; S3.13 text unwalled) +
   decoder/testlane S3.10-cite audit (WALLED bug-shape) + non-u33/u35
   packer-arm audit (u18/u19 clean per GAPLOG; rest unaudited) +
   Evidence-CRs L342-343 basis note (proof basis = Q15 goldens, not
   CR re-reads). Blocks spec-final, never the battery. (#89-5)
6. Q15-ROUND probe half FRESH number AFTER REGRIND-GREEN-preferred
   (pack7-ask half CLOSED 5/5 + audit-upheld + triage-folded; probe half:
   gap-i 9-pair SPOT + F4 1-decode headroom-7 + F3 19-vec replay +
   Q13-1B-form WATCH-record (zero probes, record-only) + tc14 1-probe +
   R50-F4 skew-probe candidate; coordinator/queryprobe confirms; Q14
   CONSUMED, never Q13-cited per A37-F1). Owner: queryprobe/runner.
   (#89-8; R8-blocker-5 split-recorded)
7. NEXT-AUDIT (number coordinator-confirms; A44..A54 CLOSED on scopes,
   never re-open — A54 CLOSED R49/A53/PUBLISH-R8-window second-hand via
   R51/#89; OWNS: R45/R46/R47/R48/R49/R50/R51/R31/R44 fold check +
   Q15-grade + pack7/pack8-identity + R14-FLOOR check + R14-FULL check +
   SPECAMEND check + IOS-R4 check + PUBLISH-R7/R8 check + ENC-VERIFY +
   R3-sanitizer + DUT-readiness + estimator-revision + H45/H46/H47/H48/H49
   + #73..#89 folds + A47..A54 + F3/F4 exhibits + A38-INFO-2 + R7-DIRECT +
   pack6e-H2 + pack6f/7/8 + R2/R3-verdict-legs + A49-F1 one-liner +
   R50-F3/F4 + R51-F2/F4/F5 + R53-F3 + R54-F1..F5 + R8-partial check).
   (#89-9 extended)
8. H50 packet (NEXT derivation packet; H47-10 + H48-11 + H49-12 STAGED
   intake-grade — R8-item-7 "H48 packet" label SUPERSEDED: H50 OWNS
   R50-row + A53-row + A54-row + R14-FULL-row + SPECAMEND-row +
   PUBLISH-R8-row + R31-row-if-filed + R8-row-when-GREEN +
   #80/#82/#85/#88/#89-intake; additive over H38..H49; F5-wording-confirm
   + value-diff G21 per R53-F3 ride; merger applies H38..H50).
   (#89 carries + R51-H50-owns)
9. iOS DUT-day DONE — SATISFIED-CLOSED (carries R8): run DONE + M38
   re-green DONE + audit-upheld + triage-folded; PUBLISH-R8-blocker-8
   premise HOLDS (no new iOS legs in-window). Remains (non-blocking):
   verdict-grade R31 + CAVEAT-A/B carried + u32-fire-ENC gap + u18-cap
   pin-batch (CLI-path absolute; rig exempt-or-re-cap) + sim-per-precedent
   record.
10. R8? 6/11-PARTIAL second-hand (NOT re-verified HERE: #87-stated,
    carried #88/#89; DEC-cum-0 vs R7-cum-22 + ENC-cum-EXACT every slice +
    oracle-pin no-drift + e00.zip intact; slices 42-76 + anchors + COMP +
    RAW-89 + N4/N5/N8/F2 + fresh unit + twobuild OWED; fold-if-GREEN at
    next publish refresh; never invent beyond #87-stated).
    13/13? YES lane-side (13/13-CLOSED GREEN, pack9-bar MET, hold-keys
    SUPERSEDED by IDENT; verdict-grade owed R31; u34-hold gates
    generalization).
    u34? re-run GATE (never a watch-row; bar = 13/13 + 7/7-corrected +
    18/18 + fresh-battery-14/14 vs post-u34 tree, any-miss-RED;
    generalization vehicle for pack9 gaps 1-4; close paths NONE —
    hold-while-generalizing).
    enc-merge? NO CLAIM (no enc-merge artifact in R9 read-allow; pack9-state
    enc 262577B sha-0a4122e0 is the R14 testlane DUT, not a merge record;
    parent owns merge timing — never invent it).
    M38-commit? PARENT-OWED carries (see §5; M38 CLI binary sha d055b234
    re-verified IDENTICAL floor→FULL by R14 legs).
    LICENSE? decision carries (see blocker-11; G20 memo-only).
    L0? decision + v2 addendum carry (see blocker-12; zero L0 contact
    in-window per R51/#89).
11. LICENSE G20: memo-only → decision. (carried; coordinator)
12. L0-COMP decision + v2 addendum (32.9% + B-list + C-criteria + Q6-cite;
    e00 LANE-OUT). (carried)
13. Post-R11 confirmatory: T4 (ZERO decodes) + T5-FROZEN-hygiene + q1-gate +
    pre-gates L0[6]/Pass0/R16 + sanitizer residuals (R3 filed; F2/F3/
    grammar/oracle-smoke/full-tier/CLI-battery/soak carry) + IOS-R4
    residue (u32-fire-ENC; u18-cap pin-batch; sim-per-precedent) +
    R14 residue (L106-t5b-typo fix; u34-hold; SPECAMEND-compile-note) +
    (floor,cap) sweep + triple-arm moot-or-redesign + small-cap INFO +
    S5.5 (k,g) + P3-fallback BEFORE P3 + solver + P2→P4 → VERDICT
    (PACK1-COUNT-REPLAY at P4 weakest, 8+u7-ninth+R23-tenth).
    (R8-blocker-12 extended with R14/SPECAMEND residue + #89-12)
14. Carries (no lane action): M38-commit PARENT-OWED (see §5) + INFO-2
    byte spot-verify (r011/FLIP lenc + r017==Q8-FLIP; A43-F6/F7/F8 +
    A38-INFO-2 ride R31/NEXT-AUDIT) + A49-F1 one-liner (66384-vs-63824
    delta; #83/#84 second-hand) + F6-remainder one-liner (R39-rerun-4/8) +
    A44-DIRECT + #68 + R41-fold + PUBLISH-R5-direct owed + A47-DIRECT
    owed (second-hand #73/#74/A48) + H44/H46-DIRECT owed (staged
    intake-grade) + A50/A51-DIRECT owed (mailbox-grade #81/#83; R48
    did-NOT-fold per A52-F2 scope substitution) + A54-DIRECT owed
    (second-hand R51/#89 only; mailbox-grade) + R50-F3/R51-F2 battery-14
    enumerate (R48-leg LAPSED per A52-F6; parse-fold leg carries) +
    R51-F4 gate-day PACK8-RECORD-emit-side + R51-F5 pack9-wording +
    R52-F3/F7 nits + R53-F3 value-diff (wording/prose, verdict-immune) +
    R54-F1..F5 INFO dispositions (directness/staleness/upgrade/
    reconciliation/carries — verdict-immune, ride R31/NEXT-AUDIT) +
    R36-notes DIRECT OPTIONAL-low-value + T5-EXTENDED wall-lift (G2 caveat)
    + T5-full remainder + wrap #53/#58 (credit ONLY M23 T6 7/7;
    compverify 7/7 + cross-legs owed) + M12 rerun + pins batch
    (TC1/trailing/R10/R11 + R12-refuse DONE-via-PINSET + iOS absolute
    DONE-via-IOS-R4 + u18-cap exempt-or-re-cap + R14 13/13 + GOLDEN-7 +
    ENC-18 DONE-via-R14-FULL + L106-pin-corrected-at-u34) + Q7-followups +
    budget-cap ruling (coordinator per-round) + two-build + perf-GAPs/
    docs/license batch + cleanup HELD (0 freed).

## (4) Promotion rule restated

Publish? NO. Promote ONLY after B1+B5 CLOSED (#43/#44 rule, carried all five sources).
Hard-blockers THREE, all NARROWED-or-advanced (R8; R51; #89): (a) P0-R7R1
regrind-gated (decode-axis CLOSED verdict-grade + audit-upheld x9 via A54
second-hand, R8-6/11 GREEN-so-far second-hand, full-span re-grind owed —
same bar as R8, deeper upheld); (b) emission bytes lane-CLOSED
pinned-classes (covered-shape 13/13 IDENT FULL-PINNED + pack9-bar MET +
u34-bar set + T5-shape CLOSED + header seam live, e5-parse + h1-payload
pinned-class DONE, generalization ZERO — narrower than R8 11/13 but
verdict-grade still absent); (c) H2/H3 parent-side (H2-FLAG-SET
intake-grade + H2-rollback-TAKEN@h6 first-hand per R43, H3 payload owed).
SPECAMEND v3-compile + cross-arm audit = NEW parent-side carry (blocks
spec-final, never the battery; pack9 arms CLEAN, v2 FROZEN, identity
UNAFFECTED).
iOS DUT-day DROPS OUT of the open list (SATISFIED-CLOSED lane-side: run DONE
+ M38 re-green DONE + audit-upheld + triage-folded; verdict-grade rides R31).
Two-build M38 leg DONE (PASS/PASS one-vendor) — grades at verdict, ceiling
stays PASS-WITH-CAVEAT, never full two-vendor PASS. B2/B3 + B2-REFUTE/P1 + CC
+ FLOORS + T4-record rows CLOSED — promotion path = REGRIND-GREEN + R31-grade
+ u34-hold/green + e5/h1-generalization + B1/B5 + spec-compile.

## (5) M38-commit note

M38 freeze 549d27ab (1928 lines, 70901B, diff-vs-M36 EXACTLY 2 hunks: H4 +49/-0
@@ -599,6 +599,55 @@ + pre-existing 1-line comment shifted +49; non-H4 code
untouched; zero warnings; single-freeze: unit/smoke/R7R1/PINSET/ACC51/twobuild ALL
under 549d27ab, extended R23 B1-B3 + smoke-fresh + R3 full sanitizer sweep +
IOS-R4 host/sim redrive TODAY (dec 549d27ab + enc c605ad41 verbatim-since-M35
+ cli c1d663cb + header c5f46459, all re-verified live) + R14-FLOOR M38-CLI
legs + R14-FULL M38-CLI legs (ios_golden_cli sha d055b234 IDENTICAL
floor→FULL, ENC 18/18) under same freeze) is STAGED-UNCOMMITTED:
port tree is not a git repo (no commit hash; no commits per merge brief —
parent commits). Carry as parent-owned item, never a triage row
(rerun-items-never-rows). DISTINCT freeze: R14 testlane DUT is pack9-state
implenc enc 262577B/7413L sha `0a4122e0…` (NOT the M38 port freeze — never
conflate). TAIL-REGRIND must run on the exact M38 freeze (H4 + 1
comment line expected per A42-N8, SATISFIED R23/R30); any post-freeze edit
voids M38+R23+R3+IOS-R4+R14 proofs (933/0 both opts, 1232/0 fresh, 29/29
4-way, 90/90, 352/352, 47/47, 9/9, PASS/PASS, 90.5M soak clean, 179/179 DUT
IDENT, 13/13 FULL IDENT) and forces fresh freeze + full Blocks 1-4 re-run
per R30 binding bar.

## (6) Publish-distance note

Distance-to-publish, nearest-first (verdict owns percent; R9 read-allow carries
~98% dec98/enc94/ver99/pub55 — enc evidence-side FULL-PINNED at 13/13
lane-grade but enc94 re-derives at R31, never here):
1. TAIL-REGRIND GREEN (sole P0 closer; R8 6/11 GREEN-so-far second-hand →
   11/11; gates G6 + G5-decode-leg + dec98→99).
2. R31 grade (P0-close + Q11-grade + IOS-R4-grade + R14-FULL-grade +
   SPECAMEND-compile-note + DIRECT folds + identity grade + re-derive).
3. Emission remainder: u34-hold GREEN + e5/h1 generalization (pack9 gaps
   1-4, implementation, inputs filed, IDENT-keys recorded, no new oracle
   bytes) + H3 + skew-probe + verdict grade. u34-bar set: 13/13 + 7/7 +
   18/18 + fresh-battery, any-miss-RED.
4. SPECAMEND v3-compile + cross-arm audit parent-side (spec-final gate;
   parallel to battery, never on its critical path).
5. Promotion gate B1+B5 (contents out-of-wall; no movement possible in-wall).
6. Structural: two-build two-vendor absent (ceiling PASS-WITH-CAVEAT) +
   LICENSE decision + L0 decision/v2 (both coordinator).
Shortest path to a publishable delta: regrind-GREEN → R31 → u34-hold +
generalization + H3 + spec-compile.
R14-FULL 13/13-CLOSED shortens the emission leg lane-side only (pinned
classes DONE, bar MET). Nothing in R9 shortens the B1+B5 or decision legs.

## Gaps / debts (R9 read-allow limits)

- R7 graded SECOND-HAND at verdict (R30 did NOT deliver R7-DIRECT — out of allow;
  DIRECT fold OWED R31; R48 folded PUBLISH-R7 triage-side, verdict-grade rides
  R31 per A52).
- Q11-grade OWED at verdict (pack6d-H1 + pack6e-H2 + pack6f-solver/emission +
  pack7/pack8-identity + Q14-g4/g5/errata/estimator + Q15-inputs = triage/mailbox/
  packer-intake-grade, not verdict-grade; DIRECT fold OWED R31).
- B1/B5/B8/B9 contents + G11/G17/G18 prior bases out of wall (PUBLISH-R3/R4/R5/
  R6/R7 + prior verdicts unreadable) — carried HOLD, closers named only where
  sources name them.
- R51-DIRECT-fold DONE HERE (R8 gap "R51 second-hand via #83 ONLY" REPAIRED:
  REFRESH51-NOTES read DIRECT HERE; R51 folds A54 + R14-FULL + SPECAMEND-R1 +
  #88, open-29 HOLD, G21-61/18; verdict-grade rides R31). R51 predates #89
  (no fork: #89 folds the same three + R8-carry).
- A54 second-hand via R51/#89 ONLY (not in R9 read-allow DIRECT): R49-SOUND +
  A53-SOUND + PUBLISH-R8-SOUND + 0-faults + F1-F5 INFO ride as
  triage/mailbox-grade; A54-DIRECT fold OWED R31/NEXT-AUDIT or next publish
  refresh with grant; never close in-wall.
- R8-6/11 second-hand via #87→#88→#89 ONLY (RUN-R8 + round8/ logs out of wall):
  DEC-cum-0 + ENC-cum-EXACT + Task-1 DONE ride mailbox-grade, NOT re-verified
  HERE; fold-if-GREEN at next refresh; never invent beyond #87-stated.
- R14 battery 14/14 CITED-not-rerun (GAPLOG-pack9 FLUSH4, pack7-runner walled,
  NOT rebuilt on R14 rig) + spot-4 re-greened (e5/h1/r43/t5b cmp-clean,
  selftest=0); fresh-battery ALL-OK rides u34-bar (u34 owns the rerun +
  fresh verdict on the cited claim).
- Floor §Block-3 t5b-MATCH claim SUSPECT (R14-FULL erratum: ANSWERS L106 65-char
  sha typo `…8eaaac3f…`; bytes were right — staged gold == JSON hex ==
  OUT_HEX[84B], sha == JSON field `33deeada8eaac3f…`); L106 fix parent-owed;
  u34 pins the corrected sha.
- SPECAMEND parent-side OWED: v3-compile (L329/L327/L328 per v3-compile-notes;
  S3.13 re-confirm; S3.9/S3.11/S3.12 untouched) + decoder/testlane S3.10 audit
  (WALLED) + non-u33/u35-arm audit (u18/u19 clean; rest unaudited) + Evidence-CR
  basis note. v2 FROZEN — zero edits made or claimed.
- R8-blocker-9 "R8? NO CLAIM" SUPERSEDED (R8 6/11-partial second-hand filed
  #87, carried #88/#89 — no fault, R8 predates the R8 window). R8-item-7
  "H48 packet" label SUPERSEDED (H47-10 + H48-11 + H49-12 STAGED; next is H50).
  R8 "11/13 HELD / 12/13-or-13/13 close paths" SUPERSEDED (13/13-CLOSED,
  pack9-bar MET, hold-keys SUPERSEDED by IDENT). R8 G21-57/18 SUPERSEDED by
  62/18 HERE (#89 latest-declared). #87/#88 "R54-owed / R54-absent" SUPERSEDED
  (A54 FILED, folded R51/#89).
- R50-F3 battery-14 R48-leg LAPSED per A52-F6 (R47/R48/R49/R50 did-NOT-enumerate);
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
  (R48 30→29 −1 IOS-intake SATISFIED-CLOSED; R49/R50/R51 HOLD 29).
- R31 owns next verdict (R30 demotes to history once R31 files; R29 already
  demoted SUPERSEDED-inline per R30 draft queue).
