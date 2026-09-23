# PUBLISH-R5 — publish-readiness sheet (R4 + M38 + R29 + R40 + #66)

Basis (wall): PUBLISH-R4 (NO, 10/11, 10 GO + wall/iOS GO, 11 NO-GO, zero flips)
+ M38-LOG (MERGE-CLEAN: H4 byte-exact, freeze 549d27ab, 933/0 both opts,
smoke 1232/0, R7R1-29 4-way, PINSET 90/90, m24 gap-1 CLOSED, TWOBUILD
PASS/PASS one-vendor, gaps R10-47/floors carried-not-failed)
+ REFRESH29-NOTES (10/21 HOLD zero flips, P0-CLOSING in-lane, G6-HOLD-pending-merge,
F4-DOWNGRADE SATISFIED->CLAIMED, A40-callout, ~98% HOLD dec98/enc94/ver99/pub55)
+ REFRESH40-NOTES + OPEN-FIXES x40 (open 30 HOLDS +0-0, 1 P0 merged-in-tree
tail-gated + 1 P1 ZA-415; M38-bar (a)+(c) DONE (b) TAIL owed; R29-citable;
F2-split; IOS-staged; R23-tail-NO)
+ MAILBOX #66 tail (R40-fold + A42 SOUND + A43 SOUND; IOS 161 FULL-direct
18+64+32+29+18; A44-redirect; G21 STALER-39/17; ~98% HOLD).
PUBLISH-R3 + all other lanes OUT OF WALL — unidentified rows carried HOLD,
never closed in-wall.

## (1) Gate table (21 gates; ZERO flips vs R4 — every gate HOLDS color)

| Gate | Color | Move | Why | Closer |
|------|-------|------|-----|--------|
| G1 | GO | HOLD | zero warnings (M38: -O2/-O0 + both redrive trees) | — |
| G2 | GO | HOLD | 933/0 BOTH opts M38; T5-replay-EXTENDED caveat untouched | caveat: T5-EXTENDED wall-lift; support: PINSET-DIRECT |
| G3 | GO | HOLD | selftest OK | — |
| G4 | GO | HOLD | GO-STALE (smoke PASS 1232/0 M38, stale basis) | — |
| G5 | NO-GO | HOLD | M38 rig leg DONE (a=PASS b=PASS, 194/194/194/0) but one-vendor = publish hard-blocker STANDS; decode-leg MERGED-WITH-P0-OPEN (was FIX-LIVE-WITH-P0) | TAIL-GREEN + R30 grade (one-vendor caveat ceiling) |
| G6 | NO-GO | HOLD | P0-CLOSING merged-in-tree (was P0-OWNED): H4 549d27ab, 29/29 4-way, m24 gap-1 CLOSED; #53/#58 + 62880B gap + B1 hi-leg + keyed/b8-key n-small carry | TAIL-RUN-R1 GREEN (sole gate) → R30 re-grade |
| G7 | GO | HOLD | zero-code contact only | — |
| G8 | NO-GO | HOLD | PRE-EMISSION: R7-ENC 16794 pool-measure not emission; pack6e-H2-FLAG-SET intake-grade second-hand via #63/R40 (DIRECT owed, NO flip); Q11-grade OWED; H1-symbolic + H3 parent-side; solver HELD; P3 gated; F4 CLAIMED (downgraded R29 per R39-F1, was "satisfied" in R4 text) / F3 carries | Q11-grade + grammar-grant → H1/H2 REAL + solver + P2→P4 → emission bytes |
| G9 | GO | HOLD | holds, no new evidence | — |
| G10 | GO | HOLD | holds, no new evidence | — |
| G11 | NO-GO | HOLD | MAJOR, no new evidence | owning lane per prior verdict (out of wall) |
| G12 | NO-GO | HOLD | UP-HOLD: Q7 UPHELD + T4 unrun + Still-OPEN-6; T4-record-close ≠ T4-run | T4 run + Still-OPEN-6 |
| G13 | GO | HOLD | holds, no new evidence | — |
| G14 | NO-GO | HOLD | no new evidence (breadth) | R-130 / fullbattery breadth |
| G15 | GO | HOLD | 62880B gap persists (M38-carried), o79-guard MANDATORY | — |
| G16 | GO | HOLD | UNQUALIFIED (B2-only scope; M38 pools-fix corroborates R7R1-out-of-G16; REV-8/Q8/CC/floors refuse legs kept) | — (bare GO; gap-i + Q13-1B cheap confirmatory non-blocking) |
| G17 | NO-GO | HOLD | no new evidence | owning lane per prior verdict (out of wall) |
| G18 | NO-GO | HOLD | no new evidence | owning lane per prior verdict (out of wall) |
| G19 | NO-GO | HOLD | UP-HOLD re-grade-owed: M38 compiles clean but R1-DIRECT + residuals still owed | R1-DIRECT + PINSET-DIRECT → M38-CLEAN-with-residuals |
| G20 | NO-GO | HOLD | license memo-only | license decision beyond memo (coordinator) |
| G21 | NO-GO | HOLD | DOWN-IN-RED STALER-39/17 (was -34/16 mailbox / -17 verdict): §2/§3/§4 refresh12-basis + ADDENDUM-R36 Block D + F1-B5 + F1-A32 + R12/R24/Q10/R33/Q12/Q11/Q13 + R29/A41/M38/R39-reword/R40/A42/A43/H40 rows merger-pending, H41 packet owns R29+M38+reword+IOS-FULL+R40 rows | other-side merger applies H38+H39+H40+H41 (+ deltas) |
| wall | GO | HOLD | docs-only, allowed lanes | R22-direct + COMP-R10 folds (noted not filled) |
| iOS | GO | HOLD | IOS-R1 FULL-direct per A43 (18 OL + 64 CC + 32 R19 + 29 WATCH + 18 ENC = 161 EXACT, 161/161 M36, DUT held); DUT-staleness-flagged | DUT-day + M38 re-green |

Count: 10 GO + wall/iOS GO; 11 NO-GO. Zero flips.

## (2) B-row dispositions (B1..B11 + P0 row)

| Row | Disp | Cite |
|-----|------|------|
| B1 | HOLD | promotion prerequisite ("promote only after B1+B5"); M38 REV-8 8/8 + Q8-census 18/18 (30 legs) refuse corroborates B1 pins but content not in read-allow → carry, never close in-wall |
| B2 | CLOSE | B2-P1-CLOSED per Q8/u6z/R12/R33/A34 + CC-CLOSED per Q12 + FLOORS-CLOSED per Q13 + T4-RECORD-CLOSED per T5-RECORD-R1 (R4); M38 CC B2a 36/36 + B2b 24/24 exact corroborates |
| B3 | CLOSE | B2/B3 CLOSE on R11-verified; 469 CLOSED-via-R21 (R4 standing) |
| B4 | HOLD | R7→B4; R7 COMPLETE VALID (M36 DUT) but P0 MERGED-in-tree tail-gated; M38 ≠ R7-tail (470-census + 59752 re-grind + ENC/COMP invariance NOT in M38) | closer: TAIL-GREEN + R30 grade |
| B5 | HOLD | promotion prerequisite ("promote only after B1+B5"); content not in read-allow → carry |
| B6 | DROP | retired per #43 ("drop B6/B7") — not CLOSE/HOLD |
| B7 | DROP | retired per #43 ("drop B6/B7") — not CLOSE/HOLD |
| B8 | HOLD | identity not in R5 read-allow → carry |
| B9 | HOLD | identity not in R5 read-allow → carry |
| B10 | HOLD | sanitizer pair; R1 CLEAN mailbox-grade only (M38 compiles clean, no sanitizer axis) | closer: R1-DIRECT + PINSET-DIRECT |
| B11 | HOLD | same as B10 (sanitizer pair) | closer: R1-DIRECT + PINSET-DIRECT |
| B-NEW P0-R7R1-track | HOLD | P0-CLOSING merged-in-tree per R29/R40 (549d27ab, H4 byte-exact, 29/29 4-way, m24 CLOSED, TWOBUILD-M38 CLOSED one-vendor); SOLE P0, stays OPEN until TAIL-GREEN | closer: TAIL-RUN-R1 GREEN → R30 P0-close grade + G6/G5/dec98→99 |

L0-COMP: folded per #43/#44 ("fold L0 ruling"); ticket OPEN sufficient-as-open, decision
UNBLOCKED decoder-axis, v2 addendum OWED (32.9% HUF-mass 4389/13325 + option-B run-list +
option-C criteria/deadline + Q6 second-witness cite); e00 43B LANE-OUT, e00 RAW n+6.
Direction hygiene: decoder-REFUSE vs oracle-ACCEPT / u6x residual-refuse / P0-R7R1
refuse-side ONLY (R39 reword DONE triage-wide; never cite inverted forms or GAPLOG
"closed" as verdict-grade; stale titles GAPLOG-u7-L1 + u6-FLUSH5 + R29 noun owed at
draft/merge edit, wording-only, M38 did NOT reword).

## (3) Blockers ranked

1. TAIL-RUN-R1 post-M38 (TOP, sole P0 closer): Blocks 1-4 + GREEN bar per TAIL-PLAN
   w/ R38+R39 corrections; correct path tmp/fullbattery/round7/; 77-checkpoint unit;
   single-freeze 549d27ab; 29/29 + 470/470 + pins + full 59752 re-grind + ENC==16794
   + COMP==45.2% EXACT; corrected direction cites; carries A42-N4 (CC 60-vs-64
   reconcile) + N5 (scorer acceptance) + N8 (H4+1-comment freeze) + A43-F2 (b8-key
   re-pin). Closes P0. Gates G6 + G5-decode-leg + dec98→99. (R40-1; #66-1;
   R23-tail? NO — TAIL-RUN-R1 owns vehicle)
2. R30 VERDICT / R30-grade (OWNS, not yet filed): P0-close grade post-TAIL-GREEN +
   Q11-GRADE DIRECT w/ pack6d-H1 + pack6e-H2 → G8/H1/H2 REAL + R7-DIRECT first-hand
   + 77-pin DIRECT + F3 enumerate-or-soften + F4-exhibit-or-STANDS-claimed +
   R1/PINSET-DIRECT → G19 REAL + A38-INFO-2 bytes + R39-F5 R20-spot + #62/A41-F1
   fold + ~98%→? re-derive. GRANTS (full tmp/ paths): Q11-ANSWERS + pack6e record
   + DIVERGENCE-R7 + RUN-R7 (tmp/fullbattery/round7/) + R26-text + R20-text +
   R1/PINSET to verdict allow. (R40-2; #66-3)
3. EMISSION BYTES (enc94 PRE-EMISSION): Q11-CONSUME pack6 remainder (pack6d
   SATISFIES len44 + H1-symbolic; pack6e-H2-FLAG-SET intake-grade, DIRECT owed;
   still owed: g1 lane-split + g2 solver + h6-C falsifier + margins +
   residue-confirm + PAD1-verify + H3 payload-decode + 2nd-HUF + meta/maxlen +
   tie-break + bo-fold + Test4-T-HUF + T6-enc + enc-reverify + rig HUF rows +
   Q11-F1/F2 + d17 + Q11-BODY1/COUNT1 errata + g4/g5/g6 + pack6d gaps 1-5
   parent-side). Enc moves on emission bytes only. (R40-3; #66-6)
4. R1-DIRECT + PINSET-DIRECT grants → G19 REAL (M38-CLEAN-with-residuals: oracle-linked
   smoke/full + leaks + longer soak + structured-frame) + G2 pin support banked; R33b
   remainder (#51 + A33-F1/F2/F5/F6 + #49-final-flush) + R39-F5 R20-spot ride same
   intake. (R40-4; #66-7)
5. gap-i 9-pair SPOT + F4 1-decode headroom-7 + F3 19-vec replay + Q13-1B-form
   WATCH-record (zero probes, record-only) under FRESH number (Q14 suggested; NEVER
   Q13-cited per A37-F1) — AFTER TAIL-GREEN preferred (post-merge now). Owner:
   queryprobe/runner. (R40-5; #66-8)
6. NEXT-AUDIT A44 (REDIRECT per A43-F1: R40-rerun-6 label "A42" COLLIDES filed
   AUDIT-R42; A42 CLOSED-mailbox-grade, never re-open): OWNS R30/R41 fold check +
   F4/F3 exhibits + INFO-2 bytes + R7-verdict-leg + pack6e-H2 + #65/A42 folds.
   + R41 triage (R40-carry + A42/A43/#65 folds; one-line confirms: R39-rerun
   numbers F6, 2nd reword instance N6, OPEN-FIXES L3 date F7; IOS full
   18+64+32+29+18 cite F8). (#66-2/4)
7. iOS DUT-day: 161 pins FULL-verified (A43), M38 re-green owed; Task-3 OL SPLIT
   prediction (13 ACC + 5 minimal-refuse) + CAVEAT A (recon≠DUT) + CAVEAT B
   (D1-COMP flips) ride DUT-day. R3 DUT=M35 two-behind M38.
8. LICENSE G20: memo-only → decision. (carried)
9. L0-COMP decision + v2 addendum (32.9% + B-list + C-criteria + Q6-cite; e00
   LANE-OUT). (carried)
10. G21 merger: H38+H39+H40+H41 (H41 owns R29+M38+reword+IOS-FULL+R40 rows;
    mark H40-G7/D5-H1 stale-per-pack6d + "over-fire" titles stale-per-A40-F1/A41-F2
    at merge; open-28→30 convention note) + R27/R28/R29 draft queues + R22-direct
    + COMP-R10. (R40-9; #66-5)
11. Post-R11 confirmatory: T4 (ZERO decodes) + T5-FROZEN-hygiene + q1-gate +
    pre-gates L0[6]/Pass0/R16 + sanitizer residuals (leak + longer soak +
    oracle-linked; sanitizer-r2? no such filing — rides HERE) + (floor,cap) sweep
    + triple-arm moot-or-redesign + small-cap INFO + S5.5 (k,g) + P3-fallback BEFORE
    P3 + solver + P2→P4 → VERDICT (PACK1-COUNT-REPLAY at P4 weakest, 8+u7-ninth).
    (R40-7/9)
12. Carries (no lane action): M38-commit PARENT-OWED (see §5) + R10-47/floors
    CARRIED-NOT-FAILED (out-of-wall, mitigated by ACC51/R7R1/CC legs) + A38 DIRECT
    fold owed (second-hand via #58) + R36-notes DIRECT OPTIONAL-low-value +
    T5-EXTENDED wall-lift (G2 caveat) + T5-full remainder + wrap #53/#58 + M12
    rerun (credit ONLY M23 T6 7/7; compverify 7/7 + cross-legs owed) + pins batch
    (TC1/trailing/R10/R11 + R12-refuse DONE-via-PINSET + iOS absolute + M38
    re-green) + Q7-followups + budget-cap ruling (coordinator per-round) +
    two-build + perf-GAPs/docs/license batch + cleanup HELD (0 freed).

## (4) Promotion rule restated

Publish? NO. Promote ONLY after B1+B5 CLOSED (#43/#44 rule, carried all five sources).
Hard-blockers now THREE (R40 rerun-8; #66): (a) P0-R7R1 tail-gated (sole P0,
merged-in-tree, TAIL-GREEN owed); (b) emission bytes ZERO (packer PRE-EMISSION,
solver HELD, P3 gated); (c) H2/H3 parent-side (H2-FLAG-SET intake-grade only,
H3 payload owed). Two-build M38 leg DONE (PASS/PASS one-vendor) — grades at
verdict, no longer listed as the absent-rig blocker but ceiling stays
PASS-WITH-CAVEAT, never full two-vendor PASS. B2/B3 + B2-REFUTE/P1 + CC + FLOORS
+ T4-record rows CLOSED — promotion path = TAIL-GREEN + R30-grade + emission +
B1/B5.

## (5) M38-commit note

M38 freeze 549d27ab (1928 lines, 70901B, diff-vs-M36 EXACTLY 2 hunks: H4 +49/-0
@@ -599,6 +599,55 @@ + pre-existing 1-line comment shifted +49; non-H4 code
untouched; zero warnings; single-freeze: unit/smoke/R7R1/PINSET/ACC51/twobuild ALL
under 549d27ab) is STAGED-UNCOMMITTED: port tree is not a git repo (no commit hash;
no commits per merge brief — parent commits). Carry as parent-owned item, never a
triage row (rerun-items-never-rows). TAIL-RUN-R1 must run on this exact freeze
(H4 + 1 comment line expected per A42-N8); any post-freeze edit voids M38 proofs
(933/0 both opts, 1232/0, 29/29 4-way, 90/90, 352/352, PASS/PASS).

## Gaps / debts (R5 read-allow limits)

- R7 graded SECOND-HAND at verdict (R29 did NOT deliver R7-DIRECT — out of allow;
  DIRECT fold OWED R30 with correct-path grant tmp/fullbattery/round7/).
- Q11-grade OWED at verdict (pack6d-H1 + pack6e-H2 = triage/mailbox-intake-grade,
  not verdict-grade; DIRECT fold OWED R30).
- B1/B5/B8/B9 contents + G11/G17/G18 prior bases out of wall (PUBLISH-R3 + prior
  verdicts unreadable) — carried HOLD, closers named only where sources name them.
- M38 gaps carried-not-failed (out-of-wall vectors, NOT failures): R10-47
  (u6x_redrive/valid + queryprobe route forbidden; mitigated by ACC51/R7R1/CC
  valid-decode legs) + Q13 floors 9/9 (Q13 record forbidden; u7 never had leg).
- INFO-2 byte spot-verify (r011/FLIP lenc + r017==Q8-FLIP) still owed (A43-F6/F7/F8
  one-liners + A38-INFO-2 bytes ride R30/R41).
- F4 downgrade applied: R4 text "F4 satisfied" is SUPERSEDED — F4 = CLAIMED per
  R39-F1/R29 (exhibit absent); F4-exhibit-or-STANDS-downgraded rides R30.
- Open-count fork RESOLVED: R28 open-28 prediction formally SUPERSEDED by
  R38 adjudication (convention-delta, no fault); open 30 adopted verdict-wide.
