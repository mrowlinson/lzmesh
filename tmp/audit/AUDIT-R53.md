# AUDIT-R53 — A52 + R14-FLOOR audit (SOUND; 0 faults, 4 INFO)

Date: 2026-09-17. Wall: audit-lane. Reads (4): AUDIT-R52.md +
PINSET-R14-FLOOR.md + REFRESH48-NOTES.md (REFRESH49 ABSENT —
ENOENT, R48 fallback per brief rule; note which: R48, no R49
triage to audit) + MAILBOX.md tail (#85 filed, L3908-3948 +
#84-owed context L3883-3907 as tail context). FORBID honored:
no main LZMESH, no evidence, no .c. No commits.

Verdict: A52 SOUND (IOS-R4 upholds coherent-as-carried, R48
upholds DIRECT-VERIFIED here, 0-faults CONFIRMED, 8 INFO all
converge) + R14-FLOOR SOUND-as-filed (38 pins = 11+2+7+18
exact, IDENT-11 + WATCH-2 + GOLDEN-7 + ENC-18 internally
coherent, #85 converges every checkable cell). 0 faults.
4 INFO (1 directness-qualifier, 1 R49-absent note, 1
stale-count nit, 1 carry-list).

Directness qualifier (R53-F1): R14-FLOOR direct IN-WALL HERE
(full table graded for internal coherence). R48 direct
IN-WALL HERE (fallback read) — A52's R48 fold therefore
upgraded from as-carried to DIRECT-VERIFIED. IOS-R4 +
PUBLISH-R7 + R47 + R51 direct out-of-wall HERE: A52's
IOS-R4 upholds graded as carried + #85 cross-convergence.
Execution itself (redrive, cmp, sha re-measure) out-of-wall
everywhere: no re-run, no byte re-measure. Verdict-grade
folds ride R31.

## 1. A52 basis — UPHELD (0 faults CONFIRMED)

- IOS-R4 upholds COHERENT-as-carried: 179 = 161+18 exact;
  D-partition OL-18 (D001-D018) + CC-64 (D019-D082) +
  R19-32 (D083-D114) + R7R1-29 (D115-D143) + ENC-dec-18
  (D144-D161) = 161 exact; drift-29 + 150 exact with
  18+64+32+18+18 = 150 exact; census-143 =
  64+32+18+29 exact; WATCH-29 lens==n 29/29 as printed.
  #85 restates every figure verbatim — cross-convergence
  exact on all checkable cells.
- R48 upholds DIRECT-VERIFIED vs R48 in-wall: 2+1+0
  split exact (never bare-2/3); open 29 = 30-1+0 exact
  (IOS-intake SATISFIED-CLOSED, zero new rows); P0 1->1
  regrind-gated bar-UNCHANGED + P1 1->1 ZA-415; #53/#58
  STANDS (credit ONLY M23-T6-7/7); rerun closes r8
  ADVANCED + r9 SATISFIED + r6/r2 EXTENDED + H47-owns +
  H48-row-AVAILABLE; #81-item-4 scope substitution
  DISCLOSED with ALL remainder carried-owed; iOS-run-owed
  SUPERSEDED-HERE; G21-53/18-predates-#81 no-fault;
  u18 cap-caveat pin-batch + Q11-line-UNCHANGED correct.
- A52-F3 reading VERIFIED: R48's "concur R47-reruns-1-9:
  iOS-8 SATISFIED-HERE" sits inside the PUBLISH-R7
  blockers-1-13 list (blocker-8 = iOS-STAGEABLE) —
  A52's "PUBLISH-R7-blocker-8, not R47-rerun-8" gloss
  is the correct parse. Verdict-immune nit stands.
- A52-F5/F6 VERIFIED: #85 confirms #83-"R48-owed" rows
  STALE (established supersession pattern); R48 carries
  "R50-F3 battery-14-enumerate owed (R47/R48
  did-NOT-enumerate)" verbatim — lapsed-leg call exact.
- A52-F1/F2/F4/F7/F8 INFO all converge with #85
  restatement (directness discipline, scope substitution
  carried-explicit, earned DUT-day-DONE cite with R31
  rider, prose-nit table-authoritative, carry-list
  complete). No A52 INFO contradicted in-wall.
- 0-faults CONFIRMED: full in-wall pass over A52's
  arithmetic, R48 direct-verify, and #85 convergence
  surfaces zero faults. A52 grade STANDS.

## 2. R14-FLOOR basis — UPHELD (as filed)

- Pin census EXACT: 11 IDENT + 2 WATCH + 7 GOLDEN + 18
  ENC = 38 pins — #85's "38-pin floor" header VERIFIED
  arithmetically. Converges R14-PLAN 38-pin (audit-upheld
  per #85 gate delta): floor implements the full plan
  pin set, lane-grade.
- Block-1 IDENT 11/11 coherent: d06/f1/f2/f3/f4 (5
  pack7 carryovers) + r43/d8/d9/t5a/t5b (5 Q15) + h6
  (T5) = 11; sizes 23/29/32/49/25/30/36/42/57/84/84
  all cmp-clean one-shot + fresh-emit; zero regress vs
  GAPLOG-pack8 FLUSH3 (carry-fidelity, GAPLOG out of
  wall). t5a-57B-RAW vs t5b-84B-COMP split as filed.
- Block-2 WATCH 2/2 coherent: e5 gold 80B COMP
  (7294a0f5…) vs emit 516B RAW (e85e2078…); h1 gold
  402B COMP (71f3b152…) vs emit 516B RAW (76b81f73…).
  Both n=510, emit 516B = n+6 RAW framing (convention
  consistent); first-dif=0 tag both; full 64-hex hold
  keys recorded. NOT-byte-bugs attribution (pack6f
  gap-4 parse/payload) carried, pack9 adjudicates.
- Block-1/2/3 cross-consistency EXACT: r43-30B-COMP,
  d8-36B, d9-42B, t5a-57B-RAW, t5b-84B match Block-3
  golden vectors; e5-80B/h1-402B goldens match Block-2;
  IN sizes 510/510/43/504/504/51/510 = 7-for-7
  (e5/h1/r43/d8/d9/t5a/t5b). No size drift anywhere.
- Block-3 GOLDEN 7/7: staged-vs-filed MATCH on full
  64-hex (not prefixes) per file; Q15-ANSWERS line
  cites (L24/L41/L59/L78/L83/L101/L106) out-of-wall —
  carry-fidelity only. No-drift verdict rides R31.
- Block-4 ENC 18/18 = 6 inputs x 3 sels exact; CLI
  sha d055b234… (M38 port); rc0 + stderr-silent x18;
  table-E re-verified + e05 .bin == IOS-PINSET-R1
  Block-E (carry-fidelity, IOS-PINSET out of wall).
  Battery-14/14 NOT re-run DISCLOSED (same pack8
  tree; pack9 owns fresh battery) — consistent with
  A52-F6 lapsed-leg; R50-F3 still owed, no new fault.
- Floor verdict 11/13 = 84.6% arithmetic EXACT
  (11/13 = 0.8461…). Pack9-bar coherent (11/11 RED
  on miss + 2/2 close-or-hold vs recorded shas +
  7/7 + 18/18+14/14; close paths 12/13 or 13/13).
  Hygiene 26 runs = 13 sweep + 13 emit exact;
  selftest=0 throughout; zero warnings; zero oracle.
- #85 R14 restatement converges EVERY checkable cell
  (freeze line, all Block-1 sizes, WATCH shas +
  first-dif-0, 7/7 + IN sizes, 18/18 + CLI sha +
  battery disclosure, verdict + pack9-bar + 4 gaps).
  No divergence.

## 3. triage — R49 ABSENT (R53-F2, note which)

- REFRESH49-NOTES.md ENOENT at audit time; fell back
  to REFRESH48-NOTES.md per brief rule. No new triage
  to audit HERE — R48 re-graded as carry (see §1:
  DIRECT-VERIFIED, SOUND).
- #85 next-list item 4 (R49 OWNS: A47/H44/H46/A50/A51/
  A52-direct + F1-one-liners + battery-14-enumerate +
  skew + R51-F4/F5 + F3/F6-split + g4/g5 + F5-confirm
  + #73/#75..#83 intake + H47/H48-reconcile) carried
  as the standing R49 docket; coordinator confirms
  numbering. Nothing adjudicated HERE.

## 4. findings — 0 faults, 4 INFO + carry-overs

- R53-F1 INFO (directness, no fault): see header
  qualifier. R14-FLOOR + R48 graded direct (internal
  coherence / first-hand verify); A52's IOS-R4 fold
  graded carry-fidelity + #85 cross-convergence.
  Execution (DUT run, cmp, sha) out-of-wall; R31
  owns verdict-grade.
- R53-F2 INFO (R49 absent, no fault): REFRESH49
  ENOENT; R48 fallback read per brief rule. Next
  audit re-points at R49 when filed; R49 docket =
  #85 item 4 + coordinator numbering.
- R53-F3 INFO-nit (stale-count, no grade impact):
  #85 "G21-54/18 STALE ... stale-by-three" reads
  off-by-one under A52-F5's value-diff convention
  (58-54 = 4; rounds since #81 = #82..#85 = 4).
  #84's G21 value not in wall — if #84 held 57/18
  the count may be round-based; either way use one
  convention (value-diff preferred) at next touch.
  Never-cite substance (never cite 54/18 as
  current) unaffected. Verdict-immune.
- R53-F4 carry-overs (no lane action HERE):
  TAIL-REGRIND TOP sole-P0 (bar unchanged; floor
  corroborates emission-11/13 lane-side, never P0);
  R31 (P0-close + Q11-GRADE incl R14-FLOOR-grade +
  Q15 + Q14 + R7-DIRECT + 77-pin + F3/F4 + R1/R2/R3/
  PINSET-DIRECT + INFO-2 + R39-F5 + R42..R48/A48..A52
  folds + PUBLISH-R5/R6/R7 + F2-verify + R50-F3/F4 +
  R51-F2/F4/F5 + R52-F1..F8 disposition + IOS-R4-grade
  + PUBLISH-R7-fold + #81-fold; re-derive);
  Q11-CONSUME narrowed (owed: e5-parse + h1-payload +
  H3 + 43B-source + u18-skew + BODY-erratum +
  per-vector-C + nSym + overflow + ib1-trunc +
  U3/PAD1 + g6 + table-cost-revision + estimator +
  remainder); Q15-ROUND probe half AFTER
  REGRIND-GREEN-preferred; NEXT-AUDIT (+R45..R48/R31/
  R44 + Q15-grade + pack7/pack8 + IOS-R4 + PUBLISH-R7
  + ENC + R3 + DUT + R14-PLAN/FLOOR + estimator +
  H44..H48 + #67..#85 + A47..A52); A47/H44/H46/A50/
  A51/A52 DIRECT + #73/#75..#83 intake + F3/F6-split
  + g4/g5-fix + F5-confirm + R51-F4/F5 (R49 owns;
  merger H38..H48); R14-RUN rides pack9-gate (R14-DIRECT
  OWED post-run; gate-day grant +PACK8-RECORD per
  R51-F4); publish-NO (P0 + emission-partial-11/13-
  lane-LIVE + H2/H3; B1+B5 gate); M38-commit
  parent-owed; G21 STALER-58/18 mailbox / -18
  verdict-count (R30 owns; never cite -54/18 or
  earlier as current); u32-fire-ENC gap carries;
  u18-cap-caveat pin-batch (CLI-path absolute; rig
  exempt-or-re-cap); CAVEAT-A/B carried (verdict-grade
  rides R31); cleanup HELD 0-freed.

## Grade

A52 SOUND (IOS-R4 coherent-as-carried, R48 DIRECT-
VERIFIED, 0-faults CONFIRMED, F1..F8 all converge) +
R14-FLOOR SOUND-as-filed (38-pin census exact, 11/11 +
2/2 + 7/7 + 18/18 internally coherent, #85 converges
every cell; lane-grade, verdict-grade rides R31, run
rides pack9-gate). 0 faults. R53-F1..F4 INFO as above.
R49-absent noted (R48 fallback). Next-triage + R31
own next.
