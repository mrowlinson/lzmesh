# PUBLISH-R4 — publish-readiness sheet (R28 + R37 + #59 + TWOBUILD-R1)

Basis (wall): REFRESH28-NOTES (10/21, G16-UNQUALIFIED, P0-R7R1, ~98% dec98/enc94/ver99/pub55)
+ REFRESH37-NOTES (R7-brief + P0-NEW + A37 + T5-R1 + #56; open 30, 1P0/1P1)
+ MAILBOX #59 tail (R28 owns, T4-closed) + TWOBUILD-R1 (M36 PASS/PASS, one-vendor shortfall).
PUBLISH-R3 + all other lanes OUT OF WALL — B-row identities below = only what the four
sources name; unidentified rows carried HOLD, never closed in-wall.

## (1) Gate table (21 gates; ZERO flips vs R27 — every gate HOLDS color)

| Gate | Color | Move | Why | Closer |
|------|-------|------|-----|--------|
| G1 | GO | HOLD | zero warnings | — |
| G2 | GO | HOLD | 933/0; T5-replay-EXTENDED caveat untouched | caveat: T5-EXTENDED wall-lift; support: PINSET-DIRECT |
| G3 | GO | HOLD | selftest OK | — |
| G4 | GO | HOLD | GO-STALE (smoke PASS, stale basis) | — |
| G5 | NO-GO | HOLD | two-build ABSENT = publish hard-blocker; decode-leg DONE-WITH-P0 (full-run prong satisfied second-hand) | M38 two-build re-run PASS + P0-fix + R7-tail-reverify |
| G6 | NO-GO | HOLD | P0-OWNED: DEC-29 FAIL-valid, pool-artifact REFUTED; #53/#58 + 62880B gap + B1 hi-leg + keyed n-small carry | u7-fix → M38? + R7-tail-reverify (owner lane) |
| G7 | GO | HOLD | zero-code contact only | — |
| G8 | NO-GO | HOLD | PRE-EMISSION: R7-ENC 16794 (−937) = pool-measure not emission; Q11-grade OWED; H1 symbolic + H2 flag parent-side; solver HELD; P3 gated; F4 satisfied / F3 carries | Q11-grade + grammar-grant → H1-symbolic + solver + P2→P4 → emission bytes |
| G9 | GO | HOLD | holds, no new evidence | — |
| G10 | GO | HOLD | holds, no new evidence | — |
| G11 | NO-GO | HOLD | MAJOR, no new evidence | owning lane per prior verdict (out of wall) |
| G12 | NO-GO | HOLD | UP-HOLD: Q7 UPHELD + T4 unrun + Still-OPEN-6; T4-record-close ≠ T4-run | T4 run + Still-OPEN-6 |
| G13 | GO | HOLD | holds, no new evidence | — |
| G14 | NO-GO | HOLD | no new evidence (breadth) | R-130 / fullbattery breadth |
| G15 | GO | HOLD | 62880B gap persists, o79-guard MANDATORY | — |
| G16 | GO | HOLD | UNQUALIFIED (qualifier REMOVED, first): B2-only scope ruled; T4-record CLOSED first-hand; 469 CLOSED-carried; R20 quals split (R7R1-watch→G6-P0); hygiene adopted | — (bare GO; gap-i + Q13-1B stay cheap confirmatory non-blocking) |
| G17 | NO-GO | HOLD | no new evidence | owning lane per prior verdict (out of wall) |
| G18 | NO-GO | HOLD | no new evidence | owning lane per prior verdict (out of wall) |
| G19 | NO-GO | HOLD | UP-HOLD re-grade-owed: R1-CLEAN-mailbox-grade + A34-SOUND-second-hand | R1-DIRECT + PINSET-DIRECT grants → M36-CLEAN-with-residuals |
| G20 | NO-GO | HOLD | license memo-only | license decision beyond memo (coordinator) |
| G21 | NO-GO | HOLD | DOWN-IN-RED STALER-16 (verdict-count); §2/§3/§4 refresh12-basis + ADDENDUM-R36 Block D + F1-B5 + F1-A32 + R12/R24/Q10/R33/Q12/Q11/Q13 rows merger-pending, H38 staged NO-EDITS-APPLIED | other-side merger applies Block D + deltas |
| wall | GO | HOLD | docs-only, allowed lanes; T5-fork PARTIAL-reconciled | R22-direct + COMP-R10 folds (noted not filled) |
| iOS | GO | HOLD | DUT-staleness-flagged | IOS-R2/R3 absolute pins (R3 DUT=M35 one-tree-behind) |

Count: 10 GO + wall/iOS GO; 11 NO-GO. Zero flips.

## (2) B-row dispositions (B1..B11 + new P0 row)

| Row | Disp | Cite |
|-----|------|------|
| B1 | HOLD | promotion prerequisite ("promote only after B1+B5" #43/#44); content not in R4 read-allow → carry, never close in-wall |
| B2 | CLOSE | B2-P1-CLOSED per Q8/u6z/R12/R33/A34 + CC-CLOSED per Q12 + FLOORS-CLOSED per Q13 + T4-RECORD-CLOSED per T5-RECORD-R1 (R28 in-flight preview; R37 rerun-8); G16-REMOVED corroborates |
| B3 | CLOSE | B2/B3 CLOSE on R11-verified (#43); R11 closed-verified, 469 CLOSED-via-R21 (R28 standing-notes) |
| B4 | HOLD | R7→B4 (#43); R7 COMPLETE VALID but DEC-29 P0 FAIL-valid, single-build only | closer: P0-fix + tail-reverify + two-build |
| B5 | HOLD | promotion prerequisite ("promote only after B1+B5"); content not in read-allow → carry |
| B6 | DROP | retired per #43 ("drop B6/B7") — not CLOSE/HOLD |
| B7 | DROP | retired per #43 ("drop B6/B7") — not CLOSE/HOLD |
| B8 | HOLD | identity not in R4 read-allow → carry from PUBLISH-R3 |
| B9 | HOLD | identity not in R4 read-allow → carry from PUBLISH-R3 |
| B10 | HOLD | sanitizer-M36→B10/B11 (#43); R1 CLEAN mailbox-grade only | closer: R1-DIRECT + PINSET-DIRECT |
| B11 | HOLD | same as B10 (sanitizer pair) | closer: R1-DIRECT + PINSET-DIRECT |
| B-NEW P0-R7R1-track | HOLD | pools-P0-OPEN per R7R1 (R28 preview; R37 rerun-8); SOLE P0, u7-fix RUNNING → M38? | closer: u7-fix + R7R1-battery 29/29 + 0-new + no-growth + lineage |

L0-COMP: folded per #43/#44 ("fold L0 ruling"); ticket OPEN sufficient-as-open, decision
UNBLOCKED decoder-axis, v2 addendum OWED (32.9% HUF-mass 4389/13325 + option-B run-list +
option-C criteria/deadline + Q6 second-witness cite); e00 43B LANE-OUT, e00 RAW n+6 (R37).

## (3) Blockers ranked

1. P0-R7R1 FIX + R7-TAIL-REVERIFY (TOP, sole P0): u7-fix RUNNING → M38? (coordinator
   decides); then 29/29 agree + 0-new + no-growth + lineage, same pools/seeds/pinned oracle.
   Gates G6 + G5-decode-leg + dec98→99. Owner lane. (R28-1; R37-rerun-1; #59-1/2)
2. TWO-BUILD M38 re-run (publish hard-blocker G5): rig READY — TWOBUILD-R1 dry-run M36
   PASS/PASS (unit 933/0 both TC, pins 194/194, `sh rig.sh <M38-tree>`, ~12s). ONE-VENDOR
   SHORTFALL recorded: host has only Apple clang 21 (gcc/clang = shims); TC-B = -O0
   variant, not second compiler. Grade ceiling PASS-WITH-CAVEAT, never full two-vendor
   PASS. Verdict grade must carry caveat. (TWOBUILD-R1; R28 G5)
3. EMISSION BYTES (enc94 PRE-EMISSION): Q11-grade + R7-DIRECT grants (Q11-ANSWERS +
   DIVERGENCE-R7 + RUN-R7 + R26-text to verdict allow) → G8/H1/H2 REAL + F3
   enumerate-or-soften; grammar-grant (HUF table grammar: len44 packing/order/encoding +
   table-length) → H1-symbolic re-attempt + Kraft + Test4-T-HUF + T6-enc; then solver +
   P2→P4 → VERDICT (PACK1-COUNT-REPLAY at P4 weakest). Enc moves on emission bytes only.
   (R28-2/7; #59-3/7; #58 pack6c-blocked)
4. R1-DIRECT + PINSET-DIRECT grants → G19 REAL (M36-CLEAN-with-residuals: oracle-linked
   smoke/full + leaks + longer soak + structured-frame) + G2 pin support banked; R33b
   remainder (#51 + A33-F1/F2/F5/F6 + #49-final-flush) rides same intake. (R28-3; R37-4)
5. gap-i 9-pair SPOT (oracle-light confirmatory) + Q13-1B-form WATCH-record (zero probes,
   record-only) + F4 (headroom 7) + F3 replay (zero oracle) under FRESH number (Q14
   suggested; NEVER Q13-cited per A37-F1) — decoder path AFTER P0-fix. (R28-4; R37-5)
6. iOS absolute pins: IOS-R2 PENDING-direct + R3 follow-up; R3 DUT=M35 one-tree-behind.
   (R37 counts-intake)
7. LICENSE G20: memo-only → decision. (R28)
8. L0-COMP decision + v2 addendum (above). (R37)
9. G21 merger: H38/Block-D/Q11/Q12/Q13 merge + R27/R28 draft queues + R22-direct +
   COMP-R10. (R28-5)
10. Post-R11 confirmatory: T4 (ZERO decodes) + T5-FROZEN + q1-gate + pre-gates
    L0[6]/Pass0/R16 + (floor,cap) sweep + triple-arm moot-or-redesign + small-cap INFO.
    (R28-6)
11. T5-REPLAY-EXTENDED wall-lift (G2 caveat) + T5-full remainder; wrap #53/#58 + M12
    rerun; pins batch (TC1/TC2/trailing/R10/R11 + M36 re-green); Q7-followups;
    budget-cap ruling (coordinator per-round); Q11-F1/F2 + d17 errata (queryprobe-owned);
    perf-GAPs/docs/license batch; cleanup HELD (0 freed). (R28-8/11/12/13; #59-8)

## (4) Promotion rule restated

Publish? NO. Promote ONLY after B1+B5 CLOSED (#43/#44 rule, carried all four sources).
Independent hard-blockers, ANY ONE bars publish (R37 rerun-8; #59-5):
(a) P0-R7R1 OPEN (sole P0, pools-axis, G6-owned); (b) G5 two-build absent (rig ready,
M38 re-run owed, one-vendor caveat ceiling); (c) emission bytes ZERO (packer
PRE-EMISSION, solver HELD, P3 gated); (d) H1-symbolic + H2-flag parent-side
(grammar-grant owed). B2/B3 + B2-REFUTE/P1 + CC + FLOORS + T4-record rows CLOSED —
promotion path = P0-fix + M38 + two-build + emission + B1/B5.

## Gaps / debts (R4 read-allow limits)

- R7 graded SECOND-HAND (DIVERGENCE-R7/RUN-R7 ENOENT in-wall; DIRECT fold OWED R29).
- Q11-grade OWED at verdict (R36 fold = triage-formal, not verdict-grade).
- B1/B5/B8/B9 contents + G11/G17/G18 prior bases out of wall (PUBLISH-R3 + prior
  verdicts unreadable) — carried HOLD, closers named only where sources name them.
- INFO-2 byte spot-verify (r011/FLIP lenc + r017==Q8-FLIP) still owed (A37 skipped, R28 skipped).
- Open-count fork watch: R28 predicts 28 (29−1 T4 −1 R7/R7R1 +1 P0-row); R37 folds 30
  (R36 29 +1 P0). R37/R38 adjudicates — sequencing, no fault claimed here.
