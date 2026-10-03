# LANE-R18-ML9 (MIXED-L9-5THSEP flagship: union' reinstall + H9-sink SHIP)

branch: lanes/r18-mL9 | base: lanes/lane-4 @0001e940f (enc c9f8cefd, D20 in tip).
worktree: /Volumes/NVME/lzmesh-cleanroom/waves/wt-r18-mL9 | style: caveman.
verdict: SHIP H9-sink 3fec8aa3 (mL9e +5.2 SEP 5th flipped + 0 SEP-slower + layout PASS 0/24/0).
claims: Air gate HELD 12:30:30-12:38Z (ab1) + 13:09-13:24Z (abh9 + layout), both RELEASED remote-clean.

## 0. HEADLINE

- union' 91e0c10c (banked union + D20, site1 inner-if merge) A/B'd: 3 SEP faster + tL5e -1.4 SEP-SLOWER + mL9e +4.0 OV. NO-SHIP alone (L5-neutrality failed, Q2c axis realized).
- H9-sink 3fec8aa3 (union' + S4/S5 sink into i5 arms) A/B'd vs tip: mL9e +5.2 SEP + mL1e +6.3 SEP + mL5e +5.1 SEP / 21 OV / 0 slower. 5TH SEP FLIPPED, bar MET.
- layout-perturbation gate PASSED (standing pre-ship): H9-vs-H9pad n=35 0 SEP / 24 OV (mL9e -1.0 OV; H9 prize reproduced +0.1%). prize CODE.
- bytes: H9 FULL/HOLD/FRESH 0 NEW + d77 57904/0 + units 1076/6/0 x2 (default + TRUE-scalar, IDENTICAL union') + smoke 1232/0 x2 + pad FULL 12784/0. union' same tiers green. staged bins recon IDENTICAL x3 runs.
- rel-uplift pts: mL9e +5.2 / mL1e +6.3 / mL5e +5.1 (SEP); tL1e -1.6 OV / tL9e +0.5 OV.
- gap-share pp R17 conv ((U-T_ab)/A_R17): mL9e +1.9 (5.61/296.91) / mL1e +2.4 (10.97/461.25) / mL5e +1.9 (6.76/351.12) / tL1e -0.7 OV / tL9e +0.2 OV. R18 conv: matrix apples asked, unanswered at commit; R17 conv is the landed quote (apples stable, matrix 22/22 UNMOVED).
- mechanism: H9-sink removes 33k dead L5-guard evals/rep from L9 path (memo arcs PROVED S4-home 16290->0, fires preserved, exec-delta 0) + VRP folds level/i5 legs. L5-neutral by symmetric cut (tL5e -1.4 -> -0.3 OV).
- costs (OV-tolerated, bar allows): tL1e +3.6 SEP (union') -> -1.6 OV (H9 codegen +99asm/+24spill); mL1e +8.5 -> +6.3 (still SEP).
- S2-convergence (tL9-D21b): my S2 = keep-prefetch + inner-if gate; S5/S7 = trailing && (== D21b shape per census1). land must reconcile S2 (memo R2-trail static favors prefetch-gated-on-empty; mine PRICED +5.2, theirs unpriced mixed). flagged to tL9 + dispatch.

## 1. UNION' REINSTALL (D20-preserving merge; vehicle v1, A/B'd, superseded by H9)

- bank 0e5d9667 (r17-mL9 tip enc md5 EXACT) vs D20 base: 24 hunks. 19 runscan-v2 APPLY-CLEAN. last 5: 2 pure-D20-revert SKIPPED (YF-helper fn + YF call), 2 pure-drain TAKEN (S5/S7 trailing &&), 1 MIXED site1 MERGED (D20 prefetch verbatim + diet inner-if on drain call; both ships preserved).
- worktree diff vs banked union = D20-only + site1 shape (62 lines). md5 91e0c10c.
- -S datum #3: file 77070->76895 (-175). u37_parse -214 / encode -23 / layouts small / YF 0. base 77070 == memo census1 EXACT (recipe pinned). memo independently: file -175 EXACT-match, parse -157 (taxonomy differs).

## 2. H9-SINK (vehicle v2, SHIP; memo levers: guard-reform (b) + jointly-dead census)

- ticket: sink S4 (L5-only) into i5_on-else arm + S5 (L9-only) into i5_on-true arm, both FIRST (order vs store_visit/flood preserved; cross-level swaps dead opposite-level). no duplication (H9-skip KILLED by -S: flood/skipback uninlined +561 + memo +602ld/+826reload static caution).
- census1 (DROP, mixed-L9): diet skips 21.8k/rep (S2 8%, S5 97%, S7 97%); dead L5-guard evals 33k/rep (S4 16.3k biggest). EXACT bytes (m0=32708 md5).
- census2 (DROP): flood 508/131k + catchup 5823/131k (both walk full input); skipback tiny; direct 27.7k; t4 5795/5823; k2 0. EXACT bytes.
- -S: u37 br -14 / asm +201 (tail-dup) / bl 0 / no new symbols. memo: +99asm/-40reload/+24spill. datum #3 (delta >> guard noise).
- memo arcs (interim3): mL9 S4-home 16290->0 + tL5 S5-home 574->0, fires preserved, exec-delta 0 both cells. behavior PROVED.
- fusion (lever #2): memo overlap1 span SUBSET flood (mixed both 108129/fonly 22940/sonly 0); saves span loop+loads ~108K pos/rep, stores stay, order proof open. PARKED behind H9 (H9 shipped first).

## 3. BYTES (all first-hand; NVME waves/r18-mL9 + tmp/r18mL9 curated)

- H9 (ship vehicle): FULL 12784/0 (829.9s) + HOLD 3008/0 + FRESH 3008/0 + d77 57904/0 (4411.2s) vs union' CLI; units 1076/6/0 x2 rc0 (IDENTICAL union' 0-diff); smoke oracle e05 1232/0 x2 (104.9s + 95.0s); pad FULL 12784/0 (1018.7s).
- union': FULL 12784/0 (665.2s) + HOLD 3008/0 + FRESH 3008/0 + d77 57904/0 (4290.6s) vs tip; units 1076/6/0 x2 rc0 (+ base IDENTICAL 0-diff); smoke 1232/0 x2 (97.2s + 112.6s).
- builds warn 0 all (4 union' CLIs + H9 pair + pad + H9-scalar + 47 unit bins x4 sets + staged Air bins x3 pairs).
- staged Air bins recon IDENTICAL all levels (mL9 m0=32708 new pin; mL1 34181 + mL5 32799 == memo pins).

## 4. PERF (Air gate, taskpolicy-t0l0, gates PASS all runs)

- ab1 union'-vs-tip n=35 (load 1.09-1.10): tL1e +3.6 / mL1e +8.5 / mL5e +5.0 SEP faster + tL5e -1.4 SEP-SLOWER (106.56->105.04) + mL9e +4.0 OV (107.85->112.21, overlap 108.17-108.79) + tL9e +0.7 OV. 4 SEP / 20 OV. NO-SHIP (slower cell). recompute EXACT 6/6.
- abh9 H9-vs-tip n=35 (load 1.03-1.11): mL9e +5.2 SEP (108.23 (104.39-109.04) -> 113.84 (109.30-114.68)) + mL1e +6.3 SEP + mL5e +5.1 SEP / 21 OV / 0 slower. tL5e -0.3 OV (FIXED), tL1e -1.6 OV, tL9e +0.5 OV. recompute EXACT 5/5. base in-band (mL9e 108.23 vs ab1 107.85 +0.4%, vs matrix 106.66 +1.5%).
- layout H9-vs-H9pad n=35 (load 1.48 flat): 0 SEP / 24 OV (mL9e -1.0 OV). H9 prize reproduced (113.74 vs 113.84 +0.1%). PASS.
- evidence: tmp/r18mL9/air/{ab1,abh9,ablay}/ 26f each (cmp + GATE + build logs + md5s + 10 TSVs x2) + NVME air-{ab1,abh9,ablay}/ full.

## 5. BUS / PROVENANCE

- filed: STATUS-r18-mL9 hb1-11, QUESTION-r18-mL9-1 (+Q-notify), DROP-r18-mL9-{census1,census2,air1,bytes1,air2,air3}, CLAIM x2 files (removed), ANNOUNCE + BUS-UP-ack + memo-resend-req + hook-confirm + re-queue-req + gap-share-ask.
- consumed: S34, LANE-R17-ML9/MEMO/TL9, ANSWER-r17-mL9-1 FORMAL, DROP-r17-memo-pmu2/pmu4, DROP-r18-memo-census1-4/pmu1/overlap1, DROP-r18-tL9-shape1/census1/pmu1, DROP-r18-matrix-1/2, ANSWER-r18-mL9-1 PRELIM + 4 memo interims (resends x2, BIS-A, R1/R2, Q3 arcs, PMU ETA, release, FORMAL-start), dispatch BUS-UP/CONFIRM x2/OFFER/RELEASE-acks.
- memos: Q/A 1/1 PRELIM (FORMAL ~1h post-PMU-release, does NOT gate this verdict per R17 precedent; H9 is the FORMAL vehicle).
- Air serial: claim-poll + idle (1.13/1.12/1.15) + 60s+ cool-downs + in-script quiet-wait; held 12:30:30-12:38Z + 13:09-13:24Z, RELEASED remote-clean load 1.28. re-queue honored (no jump on tL9; dispatch OFFER accepted).
- own-goals: 2 lost-pop truncations (memo bodies; substance recovered + resends filed). drain file-only after.

## 6. VERDICT: SHIP H9-sink 3fec8aa3

- bar: flagship mL9e +5.2 SEP (>=5) + 0 SEP-slower anywhere (3 SEP faster / 21 OV n=35). layout gate PASS. bytes all tiers green both scalar modes. -S gate. L5-neutrality restored.
- land: merge lanes/r18-mL9 (enc 3fec8aa3). S2-shape reconcile vs tL9-D21b at parent merge (shapes documented sec0).
- carry: H9-skip KILLED (-S + memo static). flood/span fusion OPEN (memo overlap1; ~108K pos/rep prize, order proof owed). memo FORMAL pending (land record). tL1e -1.6 OV watch (H9 codegen cost).
