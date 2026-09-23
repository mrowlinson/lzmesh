# AUDIT-R51 — R47-fold + R14-PLAN audit (SOUND; 0 faults, 6 INFO)

Date: 2026-09-17. Wall: audit-lane. Reads (5): REFRESH47-NOTES.md +
OPEN-FIXES.md (R47 window) + AUDIT-R50.md + PINSET-R14-PLAN.md +
MAILBOX.md tail (#81 filed). FORBID honored: no main LZMESH, no
evidence, no .c. No commits.

Verdict: R47 SOUND (2+2+0 exact, open-30 HOLD, folds faithful-as-carried)
+ R14-PLAN SOUND-as-staged (38-pin arithmetic exact, green bar sound,
pack9-gate sound). 0 faults. 6 INFO (1 directness-qualifier, 2
taxonomy/wording nits, 2 gate-day obligations, 1 carry-list).

Directness qualifier (R51-F1): A49 + pack8 direct sources out-of-wall
HERE. This audit grades carry-fidelity (REFRESH47 vs OPEN-FIXES-R47 vs
#81 restatement) + cross-convergence (R47-carried figures vs R50
independent verifications vs R14-PLAN tables). Every cross-checkable
figure converges exactly (see §1-§2). Verdict-grade folds ride R31.

## 1. triage-R47 — UPHELD

- A49 fold UPHELD-as-carried: R45-SOUND 0-faults + R3-basis-SOUND +
  F1-F6 INFO + F4-SATISFIED-at-R46. REFRESH47 T1/T2 detail vs OPEN-FIXES
  A49 row vs #81 restatement: all agree (Q15 legs p/q/r/s/t + 14/30 +
  7/7 rt-ok + 7/7 rerun-ident + pack7-asks-5/5 + 43B-not-a-row + A48-fold
  leg-for-leg + PUBLISH-R6-fold + #74-intake + counts 3+1+0 EXACT).
  F4-R3-fold SATISFIED-at-R46 correct (R46 folded R3 DIRECT, R50 §1
  confirms). "Sanitizer-r3?-none TRUE-in-window-now-STALE" converges
  R50-F1 pack8-none pattern. Net-0 correct (audit grade, never rows).
- A49/R50 independent convergence EXACT (strong): H4 W1 4080-OK/16-FAIL
  + W-TOTAL 216402 + black-box 63824 (2913+60911) + unit 933/0/21/6 +
  leaks 33/34-zero unit-leg / 20-raw/0-lib totals + roundtrip 20/60128B
  + soak 90,548,224/1,414,816 + combined 207.2M/3.24M — R47-carried-A49
  and R50-direct-verify match on every number. No contradiction.
- pack8 fold UPHELD-as-carried: FLUSH1 4/7-new-IDENT (r43/d8/d9/t5a) +
  5 carryovers = 9/13; FLUSH2 T5-fix adds h6+t5b = 11/13; FLUSH3
  11/13-IDENT 84.6% + battery-14/14. Matches R50 §2 arithmetic cell for
  cell (11/13 = 84.6% EXACT > 71% target). Root-cause SHAPE-ROUTING +
  two-layer-block (PMAX-32 + hardcoded-guard-shadowing) + throwaway-first
  + landed-identical PMAX-56u+guards carried verbatim. e5-confound-CLOSED
  (tc=2) + h1-compare-UNBLOCKED (m1=2) + u34-PARTIAL+ all converge R50.
  Gaps-1-4 line-internal, ride Q11-CONSUME, never rows. Net-0 correct.
- Q16-NO call SOUND: next step is implementation (multi-token parse +
  HUF payload), not missing inputs — e5/h1 inputs already filed via Q15.
  R14-PLAN gap-2 skew-probe rides Q15-ROUND probe half or standalone
  (R50-F4), not a Q16 vehicle. Never-cite Q16-needed stands. UPHELD.
- Sizes/shas converge R47 <-> R14-PLAN: r43-30B / d8-36B / d9-42B /
  t5a-57B-RAW / t5b-84B / h6-84B / e5-80B-sha-7294a0f5 / h1-402B-sha-
  71f3b152 (Block-2 prefixes match Block-3 full shas). Both DIFs 516B
  RAW first-0-tag. No drift anywhere.
- R14-PLAN intake UPHELD: PLAN-ONLY post-pack9-gate, 38 pins
  (11+2+7+18, §2) + battery, GREEN-bar-5, recipe-7, gaps-1-4, NO runs
  claimed. "R14-watch? NO — never a watch-row" correct discipline
  (parallels R50 IOS-rerun-WATCH-never-a-row). R14-DIRECT fold OWED
  post-run. Net-0 correct (plan, never rows).
- #78 intake UPHELD: pack8-rows + R46-rows VERIFIED vs direct MATCH
  (direct-FIRST sequencing sound — pack8 folded same refresh before
  intake-verify); G21-51/18; R46-owns adjudicated (R3/DUT SATISFIED-
  at-R46 converges R50 §4; pack8 SATISFIED-HERE; A47/H44/H46/F3-F6/
  g4-g5/#73/#75/#76 OWED). #78-predates-R47 no-fault CONFIRMED
  (same pattern as #76-predates-R45, R50-upheld). No fork.
- Counts UPHELD: closed 2 substance (A49 + pack8 DIRECT FIRST) + 2
  intake (R14-PLAN + #78) + 0 notes; split 2+2+0 (never bare-2/4);
  open 30 HOLDS (R46 30 +0 -0, every fold net-0); P0 1->1
  (TAIL-SUBSTANTIAL regrind-gated; R3-leg-A49-corroborated; CLOSE needs
  TAIL-REGRIND GREEN only — never-cites R3/A49-closes-P0 stand) + P1
  1->1 (ZA-415 REV-8 8/8). Q11 line EXTENDED coherently (pack8-T5-CLOSED
  + 11/13 + e5-deconfounded + h1-live + u34-PARTIAL+ + R14-PLAN-staged;
  multi-token-parse + HUF-payload + u18-skew + H3 + estimator owed).
- Posture UPHELD: R37-ERRATUM refuse-side cites clean; N5-phrase +
  POST-GREEN-SPLIT stand; L0-COMP unchanged + r43-NOT-e00 (A49-T1
  IN_HEX convergence, no new claim); #53/#58 STANDS (A49/pack8/R14/
  #78 add audit/consume/plan/intake legs only; credit ONLY M23 T6 7/7).
  H47-owns EXTENDED (+R46-row +pack8-row convergent; merger H38..H47).
  G21 chain 49->50->51/18 converges R50/#78/#81 (54/18 at #81, +1/round).
- Rerun closes SOUND: Q11-CONSUME ADVANCED (T5-CLOSED + e5-deconfounded
  + h1-live + 11/13 + 14/14; REMAINS parse/payload/skew/H3/estimator);
  NEXT-AUDIT scope +A49 +pack8 +R14-PLAN +F1-one-liner-check; R31-grants
  +PACK8-RECORD +R14-PLAN +A49. R46-reruns 1/4/5/7/8/9 roll correctly.
- #81 mailbox convergence: R47 rows restated faithfully (2+2+0, A49 +
  pack8 detail, R14 38-pin, #78 verified, open-30, reruns, H47-owns);
  A50-F1 SATISFIED-HERE correct (pack8-fold DONE triage-side R47; R31
  verdict-grade leg carries); A50-fold-itself-rides-R48 correct (not in
  R47 window); 10/21 HOLDS no flips correct (triage formal only);
  G21-54/18 +1 from #80-53/18 correct. No fork.

## 2. R14-PLAN basis — SOUND-as-staged

- 38-pin arithmetic EXACT: Block-1 11 (d06/f1/f2/f3/f4 + r43/d8/d9/
  t5a/t5b/h6) + Block-2 2 (e5-W01 + h1-W02) + Block-3 7 (G01..G07) +
  Block-4 18 (E01..E18) = 38. Battery 14/14 separate, never in pin
  count. R47 "38 pins (11+2+7+18) + battery" EXACT.
- Block-1 SOUND: pack8 IDENT set pinned as regression floor (gold==emit
  sizes carried exactly); vec-r14 in/gold/emit + MANIFEST-sha; verify
  11/11-IDENT-else-FAIL. Zero-regression gate correct.
- Block-2 SOUND: close-or-hold adjudication (IDENT-iff-pack9-lands-parse/
  payload else DIF-hold emit-identical-pack8; unexpected-shift=FAIL).
  Fail-closed on silent drift. Mechanism-record on close (parse vs
  payload) required. Verify 2/2-adjudicated. Sound.
- Block-3 SOUND: 7 Q15 IN/OUT golden shas, no-drift-proof (sha-check
  staged bytes vs Q15-ANSWERS/JSON). Verify 7/7-match. Sound.
- Block-4 SOUND: 18 IOS-ENC IDENT (sel e05 canonical; names/shas taken
  from ENC block gate day — no invention, R51-F4) + battery 14/14 ALL-OK
  zero-new-warnings. Verify 18/18 + 14/14. Sound, subject to R51-F2.
- GREEN-bar-5 SOUND: 11/11 + 2/2-adjudicated + 7/7 + 18/18+14/14 +
  hygiene (zero-warnings/selftest-0/0-encodes/no-forbidden-reads).
  Identity-score-report-not-gate SOUND (floor 11/13-84.6%; close paths
  12/13 or 13/13) — run never gates on parse landing. Recipe 7 steps
  complete (freeze/stage/sweep/watch/battery/score/file; bounded writes
  vec-r14/ + out-r14/ only). Freeze-gate SOUND (post-pack9 bytes/lines/
  sha + pack9-diff-vs-PMAX56 + zero-warnings + selftest-0 + filed-goldens
  + no-70000-cap + sel-record). Pack9-gate SOUND: run rides pack9
  landing event, never a watch-row (R51-F5 wording guard).

## 3. findings — 0 faults, 6 INFO + carry-overs

- R51-F1 INFO (directness, no fault): A49/pack8 direct out-of-wall; all
  §1 upholds are carry-fidelity + cross-convergence. Every checkable
  figure converges exactly; nothing asserted beyond the carry. R31 owns
  verdict-grade.
- R51-F2 INFO-nit (taxonomy, no grade impact): battery-14 cell list
  ("selftest + 5 counts + S3.3 + empty-region + dist 7/7 + h6 x5") sums
  to 20 by naive count vs bar 14 — same ambiguity R50-F3 flagged in
  pack8 text, now carried into R14-PLAN Block-4. R47 did NOT enumerate
  (correctly — A50 not in R47 window). Enumerate the 14 cells at R48
  triage or parse fold; gate-day runner uses runner ALL-OK exit-0, not
  the prose sum. #81 already carries; CONFIRMED still owed.
- R51-F3 INFO-nit (label, no fault): OPEN-FIXES R47 body says
  "AUDIT-R49: FOLDED-DIRECT" where header/REFRESH47/#81 say "A49".
  Same artifact (A49 == AUDIT-R49, cf. A48 == AUDIT-R48), no fork.
  Use "A49 (AUDIT-R49)" at next touch. Verdict-immune.
- R51-F4 INFO (gate-day obligation, no fault): Block-2 hold rule needs
  pack8 e5/h1 emit bytes/shas at gate day; plan quotes gold shas only.
  Gate-day grant MUST include PACK8-RECORD emit side (R47 already
  extends R31-grants +PACK8-RECORD; extend gate-day grant likewise).
  Fail closed if pack8 emits unavailable. Also Block-4 IOS-ENC names/
  shas deferred to gate day (correct no-invention); fail closed if ENC
  block absent — recipe step-2 sha-check covers.
- R51-F5 INFO (wording guard, no fault): REFRESH47 "pack9? no such
  vehicle — rides Q11-CONSUME, never a watch-row" vs R14-PLAN "runs
  AFTER pack9 lands / pack9-gate / pack9 mechanism". No contradiction:
  pack9 = next enc-landing event (gate day), not a triage vehicle/row.
  Keep "pack9-gate" (event) vs "pack9-filed" (artifact, never cite)
  distinct at R48+ to prevent miscite.
- R51-F6 carry-overs (no lane action HERE): TAIL-REGRIND TOP sole-P0
  (59752 DEC=0 + ENC==16794 + COMP==45.2% EXACT + RAW-89 + N4/N5/N8/F2
  + fresh unit/twobuild under 549d27ab); R31 (P0-close + Q11-GRADE incl
  pack8-T5/resweep + Q15 + Q14-grade + R7-DIRECT + 77-pin + F3/F4 +
  R1/R2/R3/PINSET-DIRECT + INFO-2 + R39-F5 + R42..R47/A48/A49/A50 folds
  + PUBLISH-R5/R6 + F2-direct-verify + R50-F3/F4 + A49-F1/F2/F3/F5
  disposition + R14-PLAN-staged fold; re-derive); Q11-CONSUME narrowed
  (owed: multi-token-parse-e5 + HUF-payload-h1 + H3 + 43B-source +
  u18-skew + BODY-erratum + per-vector-C + nSym + overflow + ib1-trunc
  + U3/PAD1 + estimator + g6); Q15-ROUND probe half AFTER
  REGRIND-GREEN-preferred (gap-i + F4 + F3 + Q13-1B + tc14 + skew-probe
  candidate); NEXT-AUDIT (R45/R46/R47/R31/R44 + Q15-grade + pack7/pack8
  + ENC + R3 + DUT + R14-PLAN + estimator + H44/H46 + #67..#78 +
  A47/A48/A49/A50); A47/H44/H46 DIRECT + #73/#75/#76/#77 intake +
  F3/F6-split + g4/g5-fix + F5-wording-confirm (H47 owns R45/R46/A48/
  Q15-note/R3/pack8 + #75/#76 + R31-if-filed; merger H38..H47);
  R14-RUN rides pack9-gate (R14-DIRECT fold OWED post-run);
  publish-NO (P0 + emission-partial-11/13-lane-LIVE + H2/H3; B1+B5
  gate); M38-commit parent-owed; G21 STALER-54/18 mailbox / -18
  verdict-count (R30 owns; never cite -51/18 as current); cleanup HELD
  0-freed.

## Grade

R47 SOUND (folds faithful-as-carried, 2+2+0 exact, open-30 HOLD,
Q16-NO sound, R14-intake disciplined, #78 verified, posture correct) +
R14-PLAN SOUND-as-staged (38-pin arithmetic exact, blocks + GREEN-bar +
pack9-gate sound). 0 faults. R51-F1..F6 INFO as above. R48 + R31 own
next.
