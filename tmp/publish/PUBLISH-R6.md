# PUBLISH-R6 — publish-readiness sheet (R5 + R23 + R30 + pack7 + #72)

Basis (wall): PUBLISH-R5 (NO, 10/11, 10 GO + wall/iOS GO, 11 NO-GO, zero flips)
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
+ GAPLOG-pack7 (FIRST-BYTE-IDENTITY PUSH: 5/7 IDENT d06/f1/f2/f3/f4
byte-exact, T5-h6 DIF coverage-gap certain, e5? DIF confounded,
battery 14/14 validity, u34-ready PARTIAL, Q15 asks 1-5)
+ MAILBOX #72 tail (R43 2+1+0 pack6f/A45 DIRECT, g1/g2/tie-break/
residue/H2-rollback CLOSED-direct; A46 SOUND R42 + R2-M36-CLEAN +
pack6f-scoped, F1-F5; 10/21 HOLDS R30-owns; G21 STALER-45/18; open 30;
regrind TOP; R31 owns next; Q15 after-REGRIND-GREEN; H44 packet;
R2-DIRECT still owed).
PUBLISH-R3/R4 + all other lanes OUT OF WALL — unidentified rows carried
HOLD, never closed in-wall.

## (1) Gate table (21 gates; ZERO flips vs R5 — every gate HOLDS color)

| Gate | Color | Move | Why | Closer |
|------|-------|------|-----|--------|
| G1 | GO | HOLD | zero warnings (M38 + R23 both trees 0/0 + pack7 enc+harness 0) | — |
| G2 | GO | HOLD | 933/0 M38-carried same-freeze (R23 did NOT re-ground unit); PINSET 90/90 now TRIPLE-corroborated u7+M38+R23; T5-replay-EXTENDED caveat untouched | caveat: T5-EXTENDED wall-lift; support: R1/R2/PINSET-DIRECT bank |
| G3 | GO | HOLD | selftest OK (pack7 selftest_pack1=0 re-green corroborates) | — |
| G4 | GO | HOLD | GO-STALE (smoke PASS 1232/0 FRESH re-run R23 88.2s, matches M38; stale basis) | — |
| G5 | NO-GO | HOLD | decode-leg MERGED-TAIL-SUBSTANTIAL-WITH-P0-OPEN per R30 (was MERGED-WITH-P0-OPEN R5); R23 B1-B3 green on M38 freeze strengthens leg; one-vendor = publish hard-blocker STANDS; R40 "R23-tail? NO" SUPERSEDED per R30 (vehicle MOOT, substance graded) | REGRIND-GREEN + R31 grade (one-vendor caveat ceiling) |
| G6 | NO-GO | HOLD | P0-TAIL-SUBSTANTIAL regrind-gated per R30 (was P0-CLOSING merged-in-tree R5): decode-axis CLOSED verdict-grade (29/29 4-way + COMP-381 exact + gaps CLOSED + zero drift + zero reopen + single-freeze + exit-0 proofs); THREE asterisks carried (RAW-89 structural-only / B4 59752 NOT run / ENC-COMP structural); #53/#58 + 62880B + B1 hi-leg + keyed/b8-key n-small carry | TAIL-REGRIND GREEN (sole gate) → R31 re-grade |
| G7 | GO | HOLD | zero-code contact only | — |
| G8 | NO-GO | HOLD | EMISSION-LIVE lane-grade (was PRE-EMISSION R5): pack7 5/7 IDENT byte-exact every covered-shape golden (d06 23B, f1 29B, f2 32B, f3 49B, f4 25B) + battery 14/14 validity (counts/S3.3/dist/h6-totals) + #72 pack6f triage-record (S3.3/g1/g2/tie-break/H2-rollback CLOSED-direct, solver DONE, header seam 137b); verdict-grade STILL OWED at R31 (lane-grade != emission grade); T5-shape COMP emission uncovered (h6 516B RAW vs 84B COMP, certain) + HUF payload open (order/batch-40/suffix/pads/index/footer) + H3 parent-side + e5? confounded + Q15 asks; F4 CLAIMED carries / F3 carries | payload + T5-shape emission + Q11-grade (pack6d/6e/6f + Q14) at R31 |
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
| G19 | NO-GO | HOLD | UP-HOLD re-grade-owed: residuals NARROW second-hand via #72 (R2 CLEAN M36: 22 raw / 0 library + 76.5M soak + 504K grammar + oracle-smoke PASS; A46 UPHELD M36-scoped); R1/R2-DIRECT + PINSET-DIRECT + M38 sanitizer re-round still owed | R1/R2/PINSET-DIRECT → M38-CLEAN-with-residuals |
| G20 | NO-GO | HOLD | license memo-only | license decision beyond memo (coordinator) |
| G21 | NO-GO | HOLD | DOWN-IN-RED STALER-45/18 (was -39/17 mailbox/verdict R5: R30 verdict-count 18 + mailbox rounds through #72; H43 packet-6 staged; H44 owns R42/A45/pack6f/R2/R43/A46 rows) | other-side merger applies H38..H44 (+ deltas) |
| wall | GO | HOLD | docs-only, allowed lanes | R22-direct + COMP-R10 folds (noted not filled) |
| iOS | GO | HOLD | IOS-R1 161 FULL-direct carried (A43; DUT held); M38 re-green + DUT-day owed; R2 M36-scope corroborates M36-era only | DUT-day + M38 re-green |

Count: 10 GO + wall/iOS GO; 11 NO-GO. Zero flips.

## (2) B-row dispositions (B1..B11 + P0 row)

| Row | Disp | Cite |
|-----|------|------|
| B1 | HOLD | promotion prerequisite ("promote only after B1+B5"); R23 REV-8 8/8 + Q8-census 18/18 + R10-47 47/47 refuse/accept legs corroborate pins but content not in read-allow → carry, never close in-wall |
| B2 | CLOSE | B2-P1-CLOSED + CC-CLOSED + FLOORS-CLOSED + T4-RECORD-CLOSED (R5 standing); R23 CC accept-sets exact + floors 9/9 + R10-47 47/47 corroborates; RAW-89 exact-shape redrive rides regrind (B2-RAW-asterisk, NOT a B2 reopen) |
| B3 | CLOSE | B2/B3 CLOSE on R11-verified; 469 CLOSED-via-R21 (R5 standing) |
| B4 | HOLD | R7 COMPLETE VALID (M36 DUT) + R23 decode-axis tail GREEN on M38 (B1 29/29 4-way + B2 COMP-381 exact + B3 all-green + gaps CLOSED); closer NARROWED: full-span S-D re-grind 59752 DEC=0 + ENC==16794 + COMP==45.2% EXACT + RAW-89 exact redrive (was full TAIL-GREEN incl B1-B3) | closer: REGRIND-GREEN + R31 grade |
| B5 | HOLD | promotion prerequisite; content not in read-allow → carry |
| B6 | DROP | retired per #43 — not CLOSE/HOLD |
| B7 | DROP | retired per #43 — not CLOSE/HOLD |
| B8 | HOLD | identity not in R6 read-allow → carry |
| B9 | HOLD | identity not in R6 read-allow → carry |
| B10 | HOLD | sanitizer pair; R1 CLEAN mailbox-grade + R2 CLEAN M36 second-hand via #72 (A46 UPHELD M36-scoped); DIRECT folds + M38 re-round owed | closer: R1/R2/PINSET-DIRECT + M38 sanitizer re-round |
| B11 | HOLD | same as B10 (sanitizer pair) | closer: R1/R2/PINSET-DIRECT + M38 sanitizer re-round |
| B-NEW P0-R7R1-track | HOLD | P0-TAIL-SUBSTANTIAL regrind-gated per R30 (was P0-CLOSING merged-in-tree): decode-axis CLOSED verdict-grade + audit-upheld (A44/A45/A46 second-hand via #69/#70/#72); SOLE P0, stays OPEN until REGRIND-GREEN | closer: TAIL-REGRIND GREEN → R31 P0-close grade + G6/G5/dec98→99 |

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
   (R30-1; #72-1; R23-B4 retired on GREEN)
2. R31 VERDICT (OWNS, not yet filed): P0-close grade post-REGRIND-GREEN +
   Q11-GRADE DIRECT w/ pack6d-H1 + pack6e-H2 + pack6f-solver/emission +
   Q14-grade (g4/g5/errata/estimator) -> G8/H1/H2 REAL + pack7-identity
   grade (5/7 IDENT + 14/14 battery + T5-shape/e5? gaps) + R7-DIRECT
   first-hand + 77-pin DIRECT + F3 enumerate-or-soften + F4-exhibit-or-
   STANDS-claimed + R1/R2/PINSET-DIRECT -> G19 REAL + A38-INFO-2 bytes +
   R39-F5 R20-spot + R42/R43-fold confirm + PUBLISH-R5/R6 fold +
   ~98%→? re-derive. GRANTS (full tmp/ paths): Q11-ANSWERS + Q14-ANSWERS
   + pack6e/pack6f records + DIVERGENCE-R7 + RUN-R7 (tmp/fullbattery/
   round7/) + R26-text + R20-text + R1/R2/PINSET. (#72-2; R5-blocker-2
   extended)
3. EMISSION-IDENTITY push (enc94, lane-grade LIVE): pack7 5/7 IDENT +
   14/14 battery moves covered shapes to byte-ident; still owed: T5-shape
   COMP emission (h6: 51 lits + 1 match — biggest identity lever, parse-
   level design) + HUF payload emission (symbol order, batch-40 deal,
   suffix pass, pads, index, footer — pack6f gap-4 still open) + H3
   payload-decode + per-vector TOTAL C via parse/counts + nSym-binding
   case + overflow path + Q15 asks (e5 input byte order / h1-or-i1 input
   bytes / 43B source / d8-d9 golden / 2nd T5-shape vector) + estimator
   table-cost-model revision (g2-line) + ib1-trunc + U3/PAD1-verify +
   2nd-HUF + meta/maxlen + tie-break port-compare + bo-fold + Test4-T-HUF
   + T6-enc + enc-reverify + rig HUF rows. Without Q15 (1)+(2) identity
   % cannot move past 5/7. Enc moves on emission bytes only. (pack7;
   #72-3; R5-blocker-3 narrowed: g1/g2/tie-break/residue/H2-rollback now
   CLOSED-direct per R43)
4. R1/R2-DIRECT + PINSET-DIRECT grants → G19 REAL (M38-CLEAN-with-
   residuals: oracle-linked smoke/full + leaks + longer soak +
   structured-frame) + M38 sanitizer re-round rides regrind window (name
   M38 549d27ab per A46-F5; exit-10 frees by execution; cite-or-re-verify
   M9 per A46-F4) + G2 pin support banked; R33b remainder (#51 + A33-F1/
   F2/F5/F6 + #49-final-flush) + R39-F5 R20-spot ride same intake.
   (R5-blocker-4 extended with R2; #72-4)
5. Q15-ROUND FRESH number AFTER REGRIND-GREEN (coordinator/queryprobe
   confirms; Q14 CONSUMED by edge-bisect/rollback/errata, never Q13-
   cited per A37-F1, never Q14 for this content): gap-i 9-pair SPOT +
   F4 1-decode headroom-7 + F3 19-vec replay + Q13-1B-form WATCH-record
   (zero probes, record-only) + tc14 1-probe + Q15 pack7 asks (e5 layout
   / HUF-kept input bytes / 43B / d8-d9 / 2nd T5-shape). Owner:
   queryprobe/runner. (#72-5; R5-blocker-5 renumbered Q14→Q15 per R41)
6. NEXT-AUDIT (number coordinator-confirms; A44 CLOSED R23-close scope +
   A45 CLOSED R30-grade scope + A46 CLOSED R42/R2/pack6f scope, never
   re-open; OWNS: R31/R43 fold check + R30/R42 fold check + F4-verdict/
   F3 exhibits + A38-INFO-2 bytes + R7-DIRECT verdict-leg check +
   pack6e-H2 check + pack6f check + pack7-identity check + estimator-
   revision check + #67..#72 folds. (#72-6)
7. H44 packet (NEXT derivation packet; H41/H42/H43 filed derivation-side
   packets 4/5/6 — R5-item-10 "H41 packet" label SUPERSEDED: H44 OWNS
   R42-row + A45-row + pack6f-row + SANITIZER-R2-row + R43-row + A46-row
   + pack7-row + R30-grade-row + #70/#71/#72 intake; additive over
   H38..H43; mark H40-G7/D5-H1 stale-per-pack6d + "over-fire" titles
   stale-per-A40-F1/A41-F2 at merge; open-28→30 convention note; merger
   applies H38+H39+H40+H41+H42+H43+H44). (#72-7)
8. iOS DUT-day: 161 pins FULL-verified (A43), M38 re-green owed; Task-3 OL
   SPLIT prediction (13 ACC + 5 minimal-refuse) + CAVEAT A (recon≠DUT) +
   CAVEAT B (D1-COMP flips) ride DUT-day. R3 DUT=M35 two-behind M38.
   (carried)
9. R8? NO CLAIM (no R8 lane in R6 read-allow; nothing to rank — #69 same
   posture. If an R8 round files, fold at next publish refresh; never
   invent its contents.)
10. LICENSE G20: memo-only → decision. (carried; coordinator)
11. L0-COMP decision + v2 addendum (32.9% + B-list + C-criteria + Q6-cite;
    e00 LANE-OUT). (carried)
12. Post-R11 confirmatory: T4 (ZERO decodes) + T5-FROZEN-hygiene + q1-gate +
    pre-gates L0[6]/Pass0/R16 + sanitizer residuals (M38 re-round rides
    regrind) + (floor,cap) sweep + triple-arm moot-or-redesign + small-cap
    INFO + S5.5 (k,g) + P3-fallback BEFORE P3 + solver + P2→P4 → VERDICT
    (PACK1-COUNT-REPLAY at P4 weakest, 8+u7-ninth+R23-tenth).
    (R5-blocker-11 extended)
13. Carries (no lane action): M38-commit PARENT-OWED (see §5) + INFO-2
    byte spot-verify (r011/FLIP lenc + r017==Q8-FLIP; A43-F6/F7/F8 +
    A38-INFO-2 ride R31/R44) + F6-remainder one-liner (R39-rerun-4/8) +
    A44-DIRECT + #68 + R41-fold + PUBLISH-R5-direct owed + R36-notes
    DIRECT OPTIONAL-low-value + T5-EXTENDED wall-lift (G2 caveat) +
    T5-full remainder + wrap #53/#58 (credit ONLY M23 T6 7/7; compverify
    7/7 + cross-legs owed) + M12 rerun + pins batch (TC1/trailing/R10/
    R11 + R12-refuse DONE-via-PINSET + iOS absolute + M38 re-green) +
    Q7-followups + budget-cap ruling (coordinator per-round) + two-build
    + perf-GAPs/docs/license batch + cleanup HELD (0 freed).

## (4) Promotion rule restated

Publish? NO. Promote ONLY after B1+B5 CLOSED (#43/#44 rule, carried all six sources).
Hard-blockers now THREE, one NARROWED (R5; #72): (a) P0-R7R1 regrind-gated
(decode-axis CLOSED verdict-grade + audit-upheld x3, full-span re-grind owed —
narrower than R5 "tail-gated"); (b) emission bytes PARTIAL lane-grade
(covered-shape 5/7 IDENT + header seam live, payload + T5-shape ZERO —
narrower than R5 "emission ZERO" but verdict-grade still absent); (c) H2/H3
parent-side (H2-FLAG-SET intake-grade + H2-rollback-TAKEN@h6 first-hand per
R43, H3 payload owed). Two-build M38 leg DONE (PASS/PASS one-vendor) — grades
at verdict, ceiling stays PASS-WITH-CAVEAT, never full two-vendor PASS. B2/B3
+ B2-REFUTE/P1 + CC + FLOORS + T4-record rows CLOSED — promotion path =
REGRIND-GREEN + R31-grade + payload/T5-shape emission + B1/B5.

## (5) M38-commit note

M38 freeze 549d27ab (1928 lines, 70901B, diff-vs-M36 EXACTLY 2 hunks: H4 +49/-0
@@ -599,6 +599,55 @@ + pre-existing 1-line comment shifted +49; non-H4 code
untouched; zero warnings; single-freeze: unit/smoke/R7R1/PINSET/ACC51/twobuild ALL
under 549d27ab, now extended R23 B1-B3 + smoke-fresh under same freeze) is
STAGED-UNCOMMITTED: port tree is not a git repo (no commit hash; no commits
per merge brief — parent commits). Carry as parent-owned item, never a
triage row (rerun-items-never-rows). TAIL-REGRIND must run on this exact freeze
(H4 + 1 comment line expected per A42-N8, SATISFIED R23/R30); any post-freeze
edit voids M38+R23 proofs (933/0 both opts, 1232/0 fresh, 29/29 4-way, 90/90,
352/352, 47/47, 9/9, PASS/PASS) and forces fresh freeze + full Blocks 1-4
re-run per R30 binding bar.

## Gaps / debts (R6 read-allow limits)

- R7 graded SECOND-HAND at verdict (R30 did NOT deliver R7-DIRECT — out of allow;
  DIRECT fold OWED R31 with correct-path grant tmp/fullbattery/round7/).
- Q11-grade OWED at verdict (pack6d-H1 + pack6e-H2 + pack6f-solver/emission +
  Q14-g4/g5/errata/estimator + pack7-identity = triage/mailbox/packer-intake-
  grade, not verdict-grade; DIRECT fold OWED R31).
- B1/B5/B8/B9 contents + G11/G17/G18 prior bases out of wall (PUBLISH-R3/R4 +
  prior verdicts unreadable) — carried HOLD, closers named only where sources
  name them.
- R10-47/floors CARRIED-NOT-FAILED (R5) SUPERSEDED by R23 CLOSED-direct
  (47/47 oracle-ACC byte-exact + floors 9/9) — never cite R5 carry as current
  (A44-F1 second-hand via #69; R42 records direct per #70).
- R40 "R23-tail? NO / TAIL-RUN-R1 owns vehicle" SUPERSEDED by R23-filed +
  R30-grade (vehicle MOOT, substance graded; same pattern Q9/Q10/Q13/R7/R29).
- R5 Q14-round label for gap-i/F4/F3/Q13-1B SUPERSEDED by R41 Q15-rescope
  (Q14-number CONSUMED; content rides Q15 AFTER REGRIND-GREEN).
- R5 "H41 packet" label SUPERSEDED (H41/H42/H43 filed derivation-side;
  next packet is H44).
- INFO-2 byte spot-verify (r011/FLIP lenc + r017==Q8-FLIP) still owed (A43-F6/F7/F8
  one-liners + A38-INFO-2 bytes ride R31/NEXT-AUDIT).
- F4 downgrade applied: R4 text "F4 satisfied" is SUPERSEDED — F4 = CLAIMED per
  R39-F1/R29/R30 (exhibit absent); F4-exhibit-or-STANDS-downgraded rides R31.
- Open-count fork RESOLVED: R28 open-28 prediction formally SUPERSEDED by
  R38 adjudication (convention-delta, no fault); open 30 adopted verdict-wide.
- R31 owns next verdict (R30 demotes to history once R31 files; R29 already
  demoted SUPERSEDED-inline per R30 draft queue).
