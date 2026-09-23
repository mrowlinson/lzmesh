# AUDIT-R52 — IOS-R4 + R48 audit (SOUND; 0 faults, 8 INFO)

Date: 2026-09-17. Wall: audit-lane. Reads (4): IOS-R4.md +
REFRESH48-NOTES.md (R48 PRESENT, no R47 fallback) + AUDIT-R51.md +
MAILBOX.md tail (#83 filed, L3838-3882 + #81/#82 sections as tail
context). FORBID honored: no main LZMESH, no evidence, no .c. No
commits.

Verdict: IOS-R4 SOUND-as-carried (179/179 internally coherent,
WATCH-29 lens==n-numbers 29/29, drift-29 arithmetic exact,
one-tree-behind-CLOSED coherent) + R48 SOUND (2+1+0 exact, open-29,
folds faithful-as-carried). 0 faults. 8 INFO (1 directness-qualifier,
1 scope-substitution note, 2 wording/nit, 1 earned-cite clarification,
1 staleness pair, 1 lapsed-leg, 1 carry-list).

Directness qualifier (R52-F1): IOS-R4 direct IN-WALL HERE (full table
graded for internal coherence). PUBLISH-R7 direct + R47 direct
out-of-wall HERE (R48 present, so R47 not read per brief rule). R48's
PUBLISH-R7 fold graded via R48-vs-#82 cross-convergence; R48's R47
claims graded as carried, converging with A51/#81 where checkable.
Execution itself (sim spawn, host redrive) out-of-wall everywhere:
no re-run, no byte re-measure. Verdict-grade folds ride R31.

## 1. IOS-R4 basis — UPHELD (as carried)

- Counts EXACT: D001-D161 = 161 dec (OL-18 D001-D018 + CC-64
  D019-D082 + R19-32 D083-D114 + R7R1-29 D115-D143 + ENC-dec-18
  D144-D161) + E01-E18 = 18 enc. 161+18 = 179. Every table row
  exp==got, v=IDENT, DIF-0 as printed.
- WATCH-29 lens==n-numbers 29/29 (strong in-wall check): every
  D115-D143 len matches its filename n-number (n000057→57B …
  n000100→100B), all rc0 50-100B. M35-refuses-29/29 vs
  M38-accepts-29/29 = H4-concordant direction, oracle-accepts per
  brief. No len mismatch anywhere.
- Replica/pair structure coherent: CC triples/pairs share shas
  (d302/e7fe/8311/f249/7fe7 families), R19 45B pairs pair-identical
  (3423/994c/49e3), ENC-dec sel-triples identical (3186/d302/3232/
  d82c/e791/f5a5), ENC-enc 6 inputs sel-identical x3 (e6eeb6dd… ==
  table E per §1). Refuses all rc10/0B/e3b0c44298fc1c14 (empty-sha
  constant correct). rc in {0,10} every leg as claimed.
- Drift EXACTLY-29 coherent: 29 WATCH refuse→accept + other-150
  byte-exact = 179. OL-18/18-refuse + CC-64/64 + R19-32/32 +
  ENC-dec-18/18 + ENC-enc-18/18 partition the 150 exactly
  (18+64+32+18+18 = 150). Census 143 = CC64+R19-32+OL18+R7R1-29
  EXACT (ENC-dec 18 excluded, dec-pins-only census).
- One-tree-behind-CLOSED coherent: R3-DUT-M35 vs lane-M36 gap
  closed by M38-vs-M38 comparison (sim_m38 fresh-TODAY build,
  Makefile.ios sim-arm64 flags, zero warnings, ad-hoc signed;
  same UDID/sim as R3; enc hash c605ad41 verbatim since M35
  carried, no enc drift to confound). Pal-vs-Msh rename-only
  zero-deviation: no PAL FINDING owed on byte-exact 179/179.
- FINDING-1 (c19 CLI-no-fire) + FINDING-2 (u18 cap-path, u18
  UNIQUE cap-sensitive per 143-census, CLI-path walk-cap pins;
  rig-compare must exempt/re-cap c042/c043) internally stated,
  no row claimed. Gaps-a/b/c/d disclosed non-blockers incl void
  r018 batch (caught-by-scoring, fixed, re-run all three
  columns, TSVs claimed clean — carry-fidelity only).
- R52-F7 nit (prose completeness, verdict-immune): §1 CC/R19
  parentheticals illustrate pair-structure but omit the CC 44B
  accept triple (D022-D024 e7fe) and R19 singles D083-D088
  (45/46/47/68/65/31B). Table authoritative and complete; prose
  never contradicts it. Enumerate fully at next touch.

## 2. triage-R48 — UPHELD

- IOS-R4 fold UPHELD-as-carried: DUT-day RUN DONE (primary UDID
  7AF381E4 == R3-DUT, spare held-unused zero-fallbacks, sim_m38
  fresh-TODAY, host_m38 same-sources, R3-host_cli-M35 read-only,
  vec-iosr1 verbatim MANIFEST-264/264-OK, CLI rc0/rc10 sel-e05
  stderr-silent, 2 pre-flights) + HOST-179/179-M38-TODAY +
  DUT-179/179-IDENT + WATCH-29-silicon + ONE-TREE-BEHIND-CLOSED
  + F1/F2 + gaps-a/b/c/d. Every carried figure matches IOS-R4
  §§0-4 verbatim; internal arithmetic re-verified (179=161+18;
  D115-D143=29; 29+150=179; census-143). IOS-intake
  SATISFIED-CLOSED (-1) correct: the run IS the owed DUT-day.
  CAVEAT-A/B carried-not-adjudicated, verdict-grade rides R31:
  correct discipline (Task-3/CAVEAT source out-of-wall).
- PUBLISH-R7 fold UPHELD-as-carried: NO-10/11-zero-flips +
  G8-11/13-lane-STRENGTHENED + B-rows + 13-blockers + THREE +
  M38-note + gaps-debts. Converges #82 restatement on every
  checkable cell (NO-10/11, G8-11/13, B1-HOLD/B2/B3-CLOSE,
  13-blocker list incl TAIL-TOP + DUT-day-8, THREE
  narrowed-or-advanced, M38 549d27ab staged). iOS-run-owed
  premise SUPERSEDED-HERE correct (PUBLISH-R7 blocker-8 treats
  DUT-day as STAGEABLE-owed; IOS-R4 is the run; PUBLISH-R7
  predates IOS-R4 no-fault). G21-53/18-predates-#81 no-fault
  correct. Net-0 (publish grade, never rows) correct.
- #81 intake UPHELD: R47-rows VERIFIED vs R47-direct MATCH +
  A50-restated-mailbox-grade (F1-SATISFIED-at-R47; DIRECT fold
  OWED, mailbox-grade-only HERE) + G21-54/18 ADOPTED +
  next-list-11 adjudicated. Converges #81 section (2+2+0, A49 +
  pack8 detail, R14 38-pin, #78 verified, open-30, 11-item
  next-list, G21-54/18). #81-predates-R48 no-fault CONFIRMED
  (same pattern as #78-predates-R47, A51-upheld). No fork.
- #81-item-4 scope substitution DISCLOSED, no fault (R52-F2):
  #81-item-4 assigned R48 the A47/H44/H46/A50-direct +
  F3/F6/g4/g5 + intake bundle; R48-as-filed = IOS-R4 +
  PUBLISH-R7 + #81 filed-first instead, ALL other items OWED
  carried explicitly to next-triage (R49-numbering
  coordinator-confirms) + R31. Nothing dropped silently.
  #83-item-4 "R48 OWNS" superseded-in-part likewise (only
  PUBLISH-R7-intake overlaps). Next-triage load carries large;
  coordinator owns numbering.
- Counts UPHELD: closed 2 substance (IOS-R4 + PUBLISH-R7
  DIRECT FIRST) + 1 intake (#81) + 0 notes; split 2+1+0
  (never bare-2/3); open 29 = R47 30 -1 +0 (IOS-intake
  SATISFIED-CLOSED, every other fold net-0, zero new rows).
  New-row adjudication sound (spare? NO; one-tree-behind
  residual? NO; c19-Task-3? NO falsified-prediction;
  cap-caveat? NO pin-batch-carry; physical-device? NO
  sim-precedent; u32-fire? NO carried-gap; M36-rig? NO
  lane-limitation; H48-row? NO derivation-owns-filing).
- P0/P1 UPHELD: P0 1->1 TAIL-SUBSTANTIAL regrind-gated (bar
  UNCHANGED: full 59752 DEC=0 + ENC==16794 + COMP==45.2%
  EXACT + RAW-89 + N4 + N5-ceremony + N8/F2 + fresh unit +
  twobuild; WATCH-29-silicon-accept = H4 corroboration,
  never-close; never-cites correctly EXTENDED with
  IOS-closes-P0 / silicon-closes-P0) + P1 1->1 ZA-415
  (REV-8 8/8). N5-phrase + POST-GREEN-SPLIT stand. L0-COMP
  unchanged + PUBLISH-R7-L0-converges (converges #82 L0
  row: ticket-OPEN-sufficient + v2-owed + e00-LANE-OUT);
  zero L0 contact at IOS-R4/#81 verified (no e00/L0 legs).
- #53/#58 STANDS correct: no-wrap-probe list extended with
  IOS-R4 (OL/CC/R19/R7R1/ENC legs only — verified no wrap
  probes), PUBLISH-R7, #81 (publish/intake only). Credit
  ONLY M23 T6 7/7; compverify-grade 7/7 + oracle cross-legs
  still owed. No upgrade to PROVEN.
- Rerun closes SOUND: R47-rerun-8 publish-NO ADVANCED +
  R47-rerun-9 iOS-carry SATISFIED (-1) + R47-rerun-6
  NEXT-AUDIT EXTENDED (+IOS-R4 +PUBLISH-R7 +#81) + R47-rerun-2
  R31-grants EXTENDED (+IOS-R4-RECORD +PUBLISH-R7);
  1/3/4/5/7 roll. H47-owns EXTENDED (+A49 +A50 +#77/#78 per
  PUBLISH-R7-blocker-7 — converges #82 blocker-7) +
  H48-row-AVAILABLE (DUT-day row FILED via IOS-R4;
  derivation-owns-filing; converges #83 H48-owns).
- u18-discipline UPHELD: cap-caveat c042/c043 (pin-batch,
  CLI-path absolute, rig-exempt-or-re-cap) kept distinct
  from pack8 u18-skew p33..56 (R50-F4 Q-item, rides
  Q15-probe-half-or-standalone). No conflation. Q11 line
  UNCHANGED correct (IOS-R4 adds no emission legs: ENC
  18/18 golden-exact both = no new emission).

## 3. findings — 0 faults, 8 INFO + carry-overs

- R52-F1 INFO (directness, no fault): see header qualifier.
  IOS-R4 graded direct (internal coherence); PUBLISH-R7/R47
  graded carry-fidelity + cross-convergence. Every
  cross-checkable figure converges exactly. R31 owns
  verdict-grade.
- R52-F2 INFO (scope substitution, no fault): #81-item-4 +
  #83-item-4 "R48 OWNS" superseded-in-part by R48-as-filed
  (IOS-R4 + PUBLISH-R7 + #81 filed-first). R48 carries ALL
  remainder explicitly (A47/H44/H46/A50/A51-direct + F1 +
  battery-14 + skew + F3/F6 + g4/g5 + F5 + R51-F4/F5 +
  #73/#75/#76/#77/#79/#80/#82/#83 intake + H47-reconcile)
  to next-triage + R31. Coordinator confirms numbering.
- R52-F3 INFO-nit (wording, no grade impact): R48 "concur
  R47-reruns-1-9: iOS-8 SATISFIED-HERE" — "iOS-8" reads as
  R47-rerun-8, but R48's own closes make R47-rerun-8 =
  publish-NO (ADVANCED) and R47-rerun-9 = iOS-carry
  (SATISFIED); "iOS-8" = PUBLISH-R7-blocker-8 (DUT-day
  STAGEABLE → satisfied by IOS-R4). Substance clear
  (open -1 consistent). Use "PUBLISH-R7-blocker-8" with
  round prefix at next touch. Verdict-immune.
- R52-F4 INFO (earned-cite clarification, no fault): A50-F2's
  "never cite DUT-day-DONE" was pre-IOS-R4 (mailbox-grade
  only). IOS-R4 files the direct run, so R48's DUT-day-DONE
  / IOS-R4-CLOSED / one-tree-behind-CLOSED cites are now
  CORRECT. Keep "verdict-grade rides R31" attached; never
  cite IOS-verdict-graded / silicon-closes-P0.
- R52-F5 INFO (staleness pair, no fault): (a) #83 "REFRESH48
  ABSENT / R48 owed" rows STALE HERE (R48 filed; established
  supersession pattern). (b) R48's G21-54/18 correct-in-window
  (#81 latest in window) but stale-by-two at audit time
  (#83: 56/18). Never cite 54/18 as current.
- R52-F6 INFO (lapsed leg, no fault): R51-F2 offered "enumerate
  the 14 cells at R48 triage or parse fold"; R48 explicitly
  did NOT enumerate (honest "R47/R48 did-NOT-enumerate").
  R48-leg LAPSED; parse-fold leg carries. Gate-day runner
  still uses ALL-OK exit-0, not the prose sum.
- R52-F7 INFO-nit (prose completeness, verdict-immune):
  IOS-R4 §1 CC/R19 accept parentheticals illustrate
  pair-structure but omit the CC 44B triple (D022-D024) and
  R19 singles D083-D088. Table authoritative and complete;
  prose never contradicts it.
- R52-F8 carry-overs (no lane action HERE): TAIL-REGRIND TOP
  sole-P0 (bar unchanged; silicon-accept = corroboration);
  R31 (P0-close + Q11-GRADE incl pack8-T5/resweep + Q15 +
  Q14-grade + R7-DIRECT + 77-pin + F3/F4 + R1/R2/R3/PINSET-
  DIRECT + INFO-2 + R39-F5 + R42..R48/A48/A49/A50/A51 folds
  + PUBLISH-R5/R6/R7 + F2-direct-verify + R50-F3/F4 +
  A49-F1/F2/F3/F5 + R51-F2/F4/F5 disposition + R14-PLAN-
  staged fold + IOS-R4-grade + PUBLISH-R7-fold + #81-fold;
  re-derive); Q11-CONSUME narrowed (owed: multi-token-parse-
  e5 + HUF-payload-h1 + H3 + 43B-source + u18-skew + BODY-
  erratum + per-vector-C + nSym + overflow + ib1-trunc +
  U3/PAD1 + g6 + table-cost-revision + estimator + remainder);
  Q15-ROUND probe half AFTER REGRIND-GREEN-preferred (gap-i
  + F4 + F3 + Q13-1B + tc14 + skew-probe candidate);
  NEXT-AUDIT (R45/R46/R47/R48/R31/R44 + Q15-grade + pack7/
  pack8 + ENC + R3 + DUT + IOS-R4 + PUBLISH-R7 + R14-PLAN +
  estimator + H44/H45/H46/H47 + #67..#83 + A47/A48/A49/A50/
  A51); A47/H44/H46/A50/A51 DIRECT + #73/#75/#76/#77/#79/
  #80/#82/#83 intake + F3/F6-split + g4/g5-fix + F5-confirm
  + R51-F4/F5 (H47 owns next; merger H38..H47);
  R14-RUN rides pack9-gate (R14-DIRECT OWED post-run;
  gate-day grant +PACK8-RECORD per R51-F4); publish-NO
  (P0 + emission-partial-11/13-lane-LIVE + H2/H3; B1+B5
  gate); M38-commit parent-owed; G21 STALER-56/18 mailbox /
  -18 verdict-count (R30 owns; never cite -54/18 or -55/18
  as current); u32-fire-ENC gap carries; u18-cap-caveat
  pin-batch (CLI-path absolute; rig exempt-or-re-cap);
  CAVEAT-A/B carried (verdict-grade rides R31); cleanup
  HELD 0-freed.

## Grade

IOS-R4 SOUND-as-carried (179/179 table-coherent, WATCH-29
29/29 lens==n, drift-29 + census-143 arithmetic exact,
one-tree-behind-CLOSED, F1/F2 + gaps non-blockers) + R48
SOUND (IOS-R4 + PUBLISH-R7 DIRECT FIRST faithful, #81
intake verified, 2+1+0 exact, open-29, P0/P1 HOLD, posture
correct). 0 faults. R52-F1..F8 INFO as above. Next-triage
+ R31 own next.
