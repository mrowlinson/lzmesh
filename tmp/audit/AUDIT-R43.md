# AUDIT-R43 — R40-fold + IOS-basis audit (read-only lanes; no commits)

Date: 2026-09-17. Allow: REFRESH40-NOTES + OPEN-FIXES (x40) + AUDIT-R42 + IOS-PINSET-R1 + MAILBOX tail (#65). No .c. No search. No commits.

## 1. Triage-R40 — ALL CLOSES UPHELD (2 INFOs)

- R29 FOLDED-DIRECT UPHELD: 10/21 HOLD zero flips + P0-CLOSING in-lane (M38-bar a/b/c) + tree-verified-only + G6-HOLD-pending-merge + G5-FIX-LIVE-WITH-P0-OPEN + G8-PRE-EMISSION + F4→CLAIMED per R39-F1 + G16-GO-unqualified + G21-STALER-17 + A40-callout + sequencing + ~98% HOLD — every leg MATCHES #63 R29 rows (which read R29 FULL). "R29 ABSENT" RETIRED correct; R28 demoted SUPERSEDED correct. UPHELD.
- A41 FOLDED-FULL UPHELD: CHAIN SOUND + R29 ALL UPHELD + u7-basis UPHELD + 0 flags + F1-sequencing-recorded + F2-reword-split-triage-done + F3-hygiene-adopted — MATCHES #63 A41 rows. A41-F1 "triage-true/mailbox-stale" adjudication faithful. UPHELD.
- M38 FOLDED-DIRECT UPHELD (double corroboration: A42 verified M38-LOG direct; #64 restates): H4 byte-exact (lane L602-650 → port after L601, cmp IDENTICAL, L1317 untouched) + freeze 549d27ab (1928 lines, EXACTLY 2 hunks) + unit 933/0 BOTH opts (FLUSH2 -O2 + FLUSH5 -O2/-O0) + smoke 1232/0 + R7R1 29/29 4-way + REV-8 8/8 + Q8 18/18 (30 legs) + CC B2a-36/B2b-24 + PINSET 90/90 (26+36+24+4 EXACT) + ACC51 352/352 + m24 18/0+19/0=37/0 gap-1 CLOSED + TWOBUILD PASS/PASS (194/194/194/0, one-vendor ceiling stated) + gaps R10-47/floors CARRIED-NOT-FAILED + NO-COMMIT parent-owed. P0 MERGED-in-tree stays OPEN until TAIL-GREEN: correct (M38-bar (a)+(c) DONE, (b) TAIL owed). UPHELD.
- IOS-R1 FOLDED-HEAD UPHELD, upgraded HERE to FULL-direct (see §2): 161 staged + 161/161 M36 + DUT HELD + M38 re-green owed. R40 head-label honest; total asserted via #64/brief now VERIFIED direct. UPHELD.
- #63/#64 intake VERIFIED: #63 R29/A41 rows match R40 direct folds; pack6e-H2 INTAKE-GRADE (H2-FLAG SET first H2 data, g1-g6 + BODY1/COUNT1 errata, NO G8 flip, DIRECT owed) correctly refused grade; R38-rows stale-described no-fault (REFRESH39-ENOENT fallback). #64 M38/IOS rows match; gate-delta + next-round concurred; R23-tail-NO ADOPTED (TAIL-RUN-R1 owns vehicle) with #64 rationale. No fork. UPHELD.
- Counts VERIFIED: grade split 4+2+0 matches x40 header rows (R29/A41/M38/IOS-R1 + #63/#64 + 0 notes); open 30 +0−0; P0 1→1 + P1 1→1; composition 1+1+3+1+1+6+5+0+1 + closed legs matches #65 R39 base + R40 deltas. R40 base (R39 open-30 fix-live/P1) corroborated mailbox-grade by #65 R39 rows. UPHELD.
- R29-absent RESOLVED: R40 files R29 direct exactly as A42-N1/N2/N3 predicted (fold + R28-demote + callout-close via F2-split). A42 prospectively UPHELD.
- Rerun closes UPHELD mailbox-grade: R38-rerun-2 (R29) closes HERE; R38-rerun-8 (A40) closed R39 — both consistent with #63 R38 rows. R39-rerun-1/3/4/8 (M38/R29/TWOBUILD/A41) mapping plausible, REFRESH39 out-of-wall — one-line number-confirm at R41 (INFO F6).
- INFO F7 (cosmetic): OPEN-FIXES L3 date parenthetical "(refresh37" inside x40 header — confirm frozen-carrier vs stale at R41, one word.
- INFO F8 (cosmetic): R40 IOS parenthetical cites OL+CC+R19 only (114 of 161); W29+E18 legs exist, total 161 correct. Cite full decomposition henceforth.

## 2. IOS-PINSET-R1 basis — FULL-DIRECT VERIFIED (first full read)

- 161 arithmetic EXACT: 18 OL + 64 CC + 32 R19 + 29 WATCH + 18 ENC = 161. Per-block: OL 18 rows (OL01–OL18); CC 6 replicas + 58 twins (29 pairs u=0–27 + u=254) = 64; R19 6 replicas + 26 twins (13 pairs) = 32; W W00–W28 = 29; E 6 inputs × 3 sels = 18. UPHELD.
- M36-green CREDIBLE as logged: score 161/161 OK exit 0; per-block verdicts all present (OL 18/18 ret0; CC 6/6 exact + 29/29 agree accept u=2,3,4; R19 6/6 exact + 13/13 agree accept u=18,19,20; W 29/29 ret0; E 18/18 roundtrip-exact); freeze sha be43628b == R12 pin (triple-converges: IOS + #64 + M38 baselines); rigs zero warnings. Independent re-run owed at DUT-day (M38 re-green). UPHELD-as-logged.
- DUT-held HONEST: Task 2 HELD explicit (no DUT record, R3 corroboration, zero DUT legs claimed, recipe inside). #64/#65 concur. UPHELD.
- WATCH-29 baseline HONEST: 29 pins all M36 ret0, record-only, no oracle verdict claimed; all-refuse consistent with pre-fix (M36-refuse/oracle-accept) behavior. UPHELD.
- Caveats HONEST: u32-fire UNCONFIRMED on ENC inputs (goldens ≠ shape covers); OL01/OL05 byte-identical disclosed (distinct oracle legs per R12); Task-3 OL SPLIT prediction (13 ACCEPT + 5 minimal-form refuse) + CAVEAT A (recon≠DUT) + CAVEAT B (D1-COMP flips) filed for DUT-day. Carry all to DUT-day intake.
- Consistency NOTE: moved impldec/lzmesh_dec.c sha ae4a7e46 + "differs line 602" aligns with u7-lane sha prefix ae4a7e46 + H4 at L602-650 (prefix-only, suggestive not conclusive). No contradiction.

## 3. A42-carry — DISPOSED

- CLOSED at R40: N1 (R29 direct) + N2 (R28 demote) + N3 (callout satisfied) + N7 (M38-merged posture + never-cites) + C2 (TWOBUILD-M38) + C3 (R29 fold) + C10 (#63 fold, pack6e NO-G8-flip concurred). A42 UPHELD.
- N6 (2nd reword instance): R40 silent; #65 (post-R40, read REFRESH39 FULL) confirms BOTH instances (R37 header + R37-New P0 rows) mailbox-grade. CLOSED-mailbox-grade; direct line-cite owed outside wall (one line).
- OPEN, ride TAIL/DUT-day intake: N4 (CC 60-vs-64 counting reconcile — IOS-CC-64 aligns u7 vector-counting vs M38 60 checks) + N5 (score_m38.py vs score_r12.py acceptance) + N8 (freeze expects H4 + 1 comment line) + C8 (b8-key n-small — NOT explicit in R40 folds, re-pin at TAIL; see F2).
- OPEN, carried correctly by R40: C1 (TAIL-RUN-R1 sole P0 gate, R40 rerun-1 TOP) + C4 (DIRECT grants, R30 owns) + C5 (Q14 after TAIL-GREEN) + C6 (L0 addendum) + C7 (stale titles wording-only) + C9 (merger queue H38/H39/H40).

## 4. NEW findings (F1-F6) + carry-overs

- F1: R40-rerun-6 label "NEXT-AUDIT A42" COLLIDES with filed AUDIT-R42 (scope mismatch: R40 wants R30/R40-fold check; filed A42 did R39-reword + M38-basis). No fault (concurrent filing, Q9/Q10/R7 pattern). REDIRECT: A42 CLOSED-mailbox-grade HERE (filed + folded in A43; its M38-check satisfies that leg); NEXT-AUDIT is A44 (owns R30/R41 fold check + F4/F3 exhibits + INFO-2 bytes + R7-verdict-leg + pack6e-H2 + #65/A42 folds).
- F2: b8-key n-small caveat (A42-C8) not explicit in R40 text — re-pin at TAIL intake (470-census may add N-evidence). No grade impact.
- F3: A42-N4/N5/N8 not explicit in R40 TAIL-rerun text — TAIL runner must carry all three (CC reconcile + scorer acceptance + comment-line freeze expectation). No grade impact.
- F4: #65 FILED post-R40 (sibling, not folded): R39 triage-formal + H40 packet-3 + IOS carried. #65 R39 rows CORROBORATE R40 base (open-30 fix-live/P1) + R40 supersessions (R29-filed, M38-merged, P0 tail-owed) — independent convergence, strong signal. R41 OWNS #65 fold (R39-verify + H40-stage + G6-CLOSED/G8/G9 + H40-G7/D5-H1 stale-marks); no fork expected.
- F5: TAIL-RUN-R1 remains SOLE P0 gate (Blocks 1-4 + GREEN bar ENC==16794 + COMP==45.2% EXACT, correct path tmp/fullbattery/round7/, single-freeze 549d27ab). M38 supplied R7R1-4-way + PINSET + ACC51 legs only — full 470-census + 59752 re-grind + ENC/COMP invariance NOT in M38. R30 owns P0-close grade post-TAIL-GREEN.
- F6: R39-rerun-number mapping (1/3/4/8) second-hand from this wall — one-line confirm at R41 (REFRESH39 out of wall; R40 direct-grade, A43 unverified).
- Carries (no lane action): DIRECT grants (Q11-grade + R7-verdict-leg + R1/PINSET + R26/R20) → R30; Q11-CONSUME remainder (pack6e-H2 DIRECT + g1-g6 + H3 + errata); Q14-round post-TAIL-GREEN; L0-v2 addendum; wrap #53/#58 STANDS (credit ONLY M23 T6 7/7); G21 STALER-38/17; merger queue + H41 packet (R29 + M38 + reword, never re-stage H40); M38-commit parent-owed; IOS DUT-day + M38 re-green + Task-3 predictions; one-vendor ceiling; e00 LANE-OUT.

Verdict: R40 SOUND — all 4+2 closes justified, counts exact, R29-absent resolved, M38/IOS folds faithful, A42-carry disposed. IOS 161 FULL-direct verified. Next: TAIL-RUN-R1 (sole P0 gate), then R41 (#65 + A42 folds), then R30 grade.
