# REFRESH5-NOTES.md — derivation refresh round6 checkpoint log

Task: refresh DERIVATION.md + PROMOTE-CHECKLIST.md with M22/M23 +
COMP-R7 + APPENDIX-G + CLAIMS-R2 + triage refresh6 + verdict refresh5
+ re-grade gates.
Wall: read_file ONLY on allowed lanes. No .c contact. No commits.

## Flush 1 (reads complete)
- tmp/derivation/DERIVATION.md + PROMOTE-CHECKLIST.md (base, M21/R6 era,
  9/21 GREEN) + REFRESH4-NOTES.md (prior refresh log)
- tmp/portrepo/DECISIONS.md M22 (enc-u19 SHAPE-R k-run rep-chain +
  enc-u20 E2a budget-split merged; unit 569/4 stale-m12 FAIL
  oracle-refuted; smoke PASS; T5 52/52 SHAPE-R byte-ident incl n24
  12+12 25B; T6 o53 EXACT + o79 IDENT 62880/62881/65535 U20-B1
  CONFIRMED + TAIL13 sliver policy delta legal both legs) + M23
  (dec-u6r #53 match-wrap FAIL merged; unit 636/6 = 4 stale m12 + 2
  BY-DESIGN P2/P4 flips; smoke PASS; T6 7/7 ALL-PASS; row-level close
  needs COMP rerun). u6q Task-1-partial reads-only, no merge.
- tmp/compverify/round7/COMP-VERIFY-R7.md (M22 DUT: SHAPE-R 42/42 COMP
  byte-identical POSITIVE E1 k-run closed; E2a SPLIT-POSITIVE sched +
  o53 + U20-B1 exact, U20-TAIL13 FALSIFIED 8-cell sliver windows
  r1/r2 9..12 legal; 179 +4 ident 162->166 E2a-only; shapesuf
  row-identical; HEAD-vs-freeze 179 ident = sibling dec change zero
  valid-shape effect; wrap NOT rerun dec-owned; unit 638/4 full-count;
  0 nondet/crash)
- tmp/fuzzdec/round6/FUZZDEC-R6.md (re-read: null-delta 425->425,
  wrap EXCLUDED both P1; no R7 in lane — R7 still owed)
- tmp/specfinal/APPENDIX-G-EDGE.md (docket CLOSED: R-C11-CLOSE caller-cap
  PROBABLE + decoder cap-stop PROVEN; R-R15-EDGE ds-only cap512
  IMPL-DEVIATION tolerated + cap-stop-preempts PROBABLE + discr cell;
  R-Q13-CELL Q13 STANDS + dual-fault battery guidance; C-NEW1 S4.4
  wrap carve-out OPEN rec FAIL-both; C-NEW2 M12 tension WATCH;
  drafts D-G1..D-G4 coordinator-apply)
- tmp/triage/OPEN-FIXES.md refresh6 (6 closed M21-merge/u18/lit-FAIL/
  R6/COMP-R6/PERF-R3 legs + C11-holds; 3 new match-FAIL/S4.4/u19 +
  P1-mech re-scope + PERF-enc-2x + M12-tension; 18 open 0 P0 3 P1;
  u20-absent STALE) + REFRESH6-NOTES.md (P1-mech TOP, 8 reruns, traps)
  + CLAIMS-R2-NOTES.md (PROVEN 35 / LANE-ONLY 17 / CONTRA 9: 6 res,
  3 open #39/#17b/#53; #48 resolved; #50/#51/#52/#54 new PROVEN;
  #56 u19 + #57 u20 LANE-ONLY pre-merge; u20 WILL flip 62880 bytes
  expectation recorded; process fix 5 re-run owed)
- tmp/verdict/VERDICT-DRAFT.md + REFRESH5-NOTES.md (verdict refresh5:
  NO-GO/NO-GO, ~84% decoder ~97% encoder ~70%, 9/21 GREEN held;
  folds M21/R6/COMP-R6/PERF-R3/triage6; predates M22/M23/R7/APP-G)

Key sequencing notes:
- COMP-R7 DUT = M22 frozen (dc32d2bb); enc/u19+u20 material. Mid-run
  sibling dec rewrite (08:19, presumably u6r/M23) certified zero
  valid-shape effect via 179-cell HEAD-vs-freeze byte-identical sweep
  (34960235). Wrap probes NOT rerun (L-site layout changed 27B->79B,
  lane-owned update first; R6 match-FAIL recommendation stands).
- M22 unit 569/4 (merge, set-e truncated) vs COMP-R7 638/4 (full:
  post-abort suites run individually) vs M23 636/6 (full 642: 636+6;
  COMP-R7 638+4 = 642 same total). Consistent: full suite 642 tests.
- M23 T6 #53 proof is merge-side transient (7/7 on port binary, zero
  files kept); row-level close explicitly owed to verify lanes.
- APPENDIX-G C-NEW1 interim recommendation (FAIL on wrapped ||
  mc+2-overflow in BOTH paths) is now LANDED (u6p lit M21 + u6r match
  M23); normative carve-out ruling still needs a docket with COMP-R6
  vectors as CR battery.
- CLAIMS-R2 predates M22/M23 (DECISIONS ends M21 at its read): #56/#57
  LANE-ONLY there move at this refresh (#56 PROVEN-ident per COMP-R7,
  #57 SPLIT-POSITIVE per COMP-R7); #53 fix LANDED M23, row-level owed.
- No FUZZDEC-R7, fullbattery-R5, PERFMUST-R4 in lane (all owed).
  PERFMUST-R3 now stale by two merges (M21 DUT).

Next: DERIVATION.md update.

## Flush 2 (DERIVATION.md updated in place)
- Header: round6 refresh line + M22/M23/COMP-R7/APP-G/CLM-R2 shorthand;
  base verdicts updated (triage refresh6 closes, M22/M23 gates,
  VERDICT refresh5 ~84% predates M22/M23/R7).
- Read notes: unchanged (BAT-R4 still only battery file; R2/base absent).
- §A: S3.1 +COMP-R7 legs + HEAD-vs-freeze; S3.3 u6r LANDED + wrap NOT
  rerun + row-level owed; S3.12 N35 holds R7; S3.13 +SHAPE-R 42/42 +
  E2a 29/36 + 179 166 ident; S4.2 M12 split-schedule ident CLOSED +
  C-NEW2 WATCH (tension MOOT at 62879/80) + sliver remainder; S4.3
  +u6r landed + R-R15-EDGE tolerated + R-116 battery designed; S4.4
  match-FAIL CLOSED-MERGED + C-NEW1 OPEN (stays PARTIAL); S4.5
  R-C11-CLOSE BINDS + R-R15 preempt + u6r carried; S6.2 +R-116
  wrap-exclusion; S6.3 +u6r landed + C-NEW1; S6.5 +D-G1 binds.
- §B: S5.1 +COMP-R7 0 nondet + M22/M23 suites green; S5.2 ident 166 +
  SHAPE-R/E2a + residual restated (M12-sched out); S5.3 +SHAPE-R
  CLOSED-MERGED+PROVEN-ident (E1 k-run closed, #56); S5.4 E2a
  SPLIT-POSITIVE + TAIL13 FALSIFIED + sliver fix (helpers WIRED L0);
  S5.5 PB pin HOLDS post-u19; S5.6 +shapesuf row-ident + sliver-tail
  shape; S5.7 u20 OWNS L0-split + ident CLAIMED <=65535 + tension
  MOOT + U10-CNT open; S5.8 F5-none + HB gaps inherit + TAIL13/G8
  codes; S5.9 PB VINDICATED + G8-superset review; S6.6 +L9 ident;
  S7.3 +SHAPE-R/E2a live + remainder; MINORs re-verified R7/M23.
- §C: smoke M23 PASS, unit 569/4 + 636/6 (stale/BY-DESIGN), COMP-R7
  numbers, R7-wrap-rerun/fullbattery-R5/PERF-R4 pending, DUT notes
  (COMP-R7 M22 enc; BAT-R4 staler; PERF-R3 now stale).
- §D: R3 now STALE by M22/M23 (round6 note: u19/u20 effect unmeasured,
  zeros-enc watch, M12-extra superseded, R4 owed). §E: unchanged.
- §F: mapped +APP-G/M22/M23/CLM-R2; OPENs +C-NEW1/C-NEW2/TAIL13-sliver/
  G8-superset, R-015/R-016 PROBABLE-interim, R-116 designed, Q13
  STANDS; round6 closed-list (SHAPE-R/E2a/M12-sched/u6r/C11/R-R15/
  R-116/CLM-R2/triage6); blockers 10 held (composition rotated:
  row-level TOP, E1-remainder + slivers, no-new-fuzz P1, R7+ bundle,
  models, stale-pins G2, batch); chain holds (1 MISSING limb narrowed;
  S4.4/S4.5 carry row-level).

Next: PROMOTE-CHECKLIST.md re-grade.

## Flush 3 (PROMOTE-CHECKLIST.md re-graded — DONE)
Grades (GREEN 8/21, was 9/21 — G2 flips RED on stale pins):
- GREEN held: G1 (M23 zero-warn), G3, G4 (smoke PASS 1232/0 M10-M23;
  corpus lacks SUF/k-run/E2a-split flippers + 62881 cells + E1/E2
  textures), G7 (strengthened: u6r merged, T6 7/7, HEAD-vs-freeze 179
  ident; row-level rides G16), G9 (E-B3 re-verified R7/M23, E-B7/E-B4
  proofs owed, E-B5 interim + TAIL13), G10 (revert holds M15-M23),
  G13 (MTF holds; N35 pins COMP-R7 verbatim), G15 (D-B7 holds;
  boundary probe owed #14; C-NEW2 rides G6).
- G2 GREEN->RED (narrow, test-owned, NOT code regress): 636/6 full-642
  (4 stale m19-m12 asserting oracle-REFUTED 27/53B + 2 BY-DESIGN P2/P4
  flips asserting oracle-REFUTED u6p accepts; pin updates test-lane,
  outside merge write-allow; 16 binaries green incl m22-e2a 27/0 +
  m22-shaper 42/0). Re-greens on test-lane pin updates alone.
- RED partial: G5 (still only BAT-R4 file, FAIL-ENC, STALER build;
  PASS x2 owed, fullbattery-R5 must show SHAPE-R/E2a narrowing), G6
  (decode-green+++: COMP-R7 +4 ident + HEAD-vs-freeze + SHAPE-R/E2a
  valid-shape proofs + u6r LANDED; pads/wrap/K28/C14-C16 + ZA-417 +
  REV-e00-8 + row-level + C-NEW1 + new-schedule re-probe open), G8
  (runs + periodic + LONG + SUF + SHAPE-R 42/42 ident + E2a
  SPLIT-POSITIVE + M12-sched ident CLOSED; E1-remainder + slivers +
  U10-CNT + seq/text + style deltas open), G16 (narrow: u6r LANDED
  7/7 merge-proven; COMP wrap-rerun + R7 + C-NEW1 docket + reruns
  owed; APP-G R4R1/R4R2/R4R3 gate pinned).
- RED: G11 (R-002; F5-none inherited post-merge), G12 (Q26; +U19 +
  TAIL13-sliver + G8-superset sub-gaps), G14 (R-130), G17 (PERF-R3
  now STALE M21-DUT; (a) u19/u20 unmeasured; O5 open, PM STATIC,
  zeros-enc watch, R4 owed), G18 (no asserts), G19 (re-audit owed
  incl u19/u20/u6r; R4+R5+R6 ~698k + BAT-R4 + COMP-R7 clean interim),
  G20 (memo only), G21 (round6 done in tmp/; README stale, shells,
  DOCS batch grows, E-B11 unratified).
Coverage delta: §A S3.1/S3.13 +COMP-R7 legs (179 166, shaper 42/42,
e2a 29/36), S3.3 u6r-LANDED/row-level-owed, S4.2 M12-roundtrip->
M12-sched-ident + C-NEW2 (tension MOOT at 62879/80), S4.3 R-R15
RULED-tolerated + R-116 DESIGNED + Q13 STANDS, S4.4/S4.5 match
OPEN-DIVERGENT->CLOSED-MERGED + C11-BINDS + preempt-PROBABLE +
C-NEW1-OPEN, S6.3/S6.5 +APP-G; §B S5.2 ident 162->166 + residual
restated (M12-sched out), S5.3 +SHAPE-R (E1 k-run closed),
S5.4 WIRED-L0 + TAIL13-FALSIFIED + sliver fix, S5.5 PB-HOLDS,
S5.6 +sliver-tail, S5.7 u20-OWNS-L0 + ident-CLAIMED, S5.8/S5.9
+merged/u19/PB-vindicated/G8-review, S6.6/S7.3 +live; §C unit
474/0->636/6 pins + COMP-R7 legs + R7-bundle; §D R3-current->R3-
STALE; §F 10 open held (SHAPE-R/E2a/M12-sched/u6r/C11/R-R15/R-116
out; row-level + slivers + stale-pins G2 in).
Gate set unchanged (21); row-level tracked under G16 (+S4.4/S4.5
PARTIAL + S6.3 note), R7+-bundle under G5/G6/G16/G17, slivers under
G8/G12, new-schedule under G6/G15/G16, C-NEW1 spec-side (no gate),
stale-pins under G2 (test-lane). No new gates added. No commits.
Wall kept (read_file on allowed lanes only; R5 second-hand via
triage5/verdict4/CLM-R2-deltas, never opened; writes to the 3 allowed
files only).
Refresh COMPLETE.
