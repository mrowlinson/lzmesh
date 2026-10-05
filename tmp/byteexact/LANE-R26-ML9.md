# LANE-R26-ML9 (FINAL: HOLD — B-pre RED + A no-vehicle + C no-candidate; 1 burn)

branch: lanes/r26-mL9 | base: lanes/lane-4 @3acc740e6 (R25 land, all-HOLD).
verdict: HOLD (fully gated, 1 burn B-pre, cap 5 respected). laypad correctly UNRUN.
pp (pert-vs-veh rel-only, R26 anchor 296.21 N/A to deltas): B-pre mL9e +2.4 / mL0e +5.5 / tL0e -1.0.

## 0. HEADLINE

- B-pre (P3 Os-flush n=14 warmed k=7): mL9e DELTA +2.4/+2.4 OV (passes +0.3)
  + mL0e +5.5/+5.7 SEP (passes +2.0) BUT tL0e -1.0/-1.4 wrong-way (needs +1.0)
  = RED. P3 KILLED (3rd locus lesson: mL0e/tL0e DIVERGE, different physics).
- A-pre: NO BURN (ADD1 steer: no union >=+0.6-plausible; h3fact ~+0.1-0.2 +
  E1/E2 ~+0.05-0.1 priced <<+0.6; arm-cut KILLED by my FULL bed a2=10/a3=2;
  parse-diffuse sub-sites un-named). do-NOT-burn honored.
- C-pre: NO BURN (no locus candidate: P3 killed; sidecar iv ~0% + v lay-lottery
  non-firable; v2 never filed).
- S42 runscan seed VOID (already in tip+V0 via R18 H9-sink; 4x first-hand concur).
- mechanism banked: mL0e/tL0e divergence datum (+5.5 vs -1.0) + V0==tip bitwise
  (sidecar) + p2valid1 artifact root-caused + h3 FULL arm census + scan-kill.

## 1. AIR (1 burn, exit 0, serial via dispatcher)

- CONFIRM m1791167347 (matrix RELEASED first-hand, cool-down passed, idle 2.09
  0-bench; claim-file-early owned, accepted once). slot claim + Bpre claim
  filed/rm-verified. RUN-START/STOP. submit pid 60381 (sync 42MB).
- B-pre (02:31Z, load 1.64, pin uniform): V0+PGO-vs-P3+PGO n=14. mL9e +2.4/+2.4
  OV. mL0e +5.5/+5.7 SEP. tL0e -1.0/-1.4 OV wrong-way. falsifier clean
  (secondary~=primary, same 1-SEP pattern). L5s held. IDENTs 12/12, warn 2-known,
  profdataV 5bacbc10 EXACT (3rd cross-wave repro) / P 57c36e12.
- inheritance: P3-stack tL0e ≈-2.5 vs PGO-alone -1.3 (P3 ADDS lean, code term).
- NO B-gate/A-pre/C-pre (RED / no-vehicle / no-candidate). laypad UNRUN (correct).
- RELEASE + remote-clean verified (job dir wiped+recreated empty, 0 bench).
  slot FREE for tL5d (queued 3rd).

## 2. BYTES

- P3 (ship-config PGO binary): units x4 1076/6/6/0/0 rc0 (noPGO+PGO,
  default+scalar, 0-cc 51, port_cli-first) + smoke x2 1232/0 vs oracle +
  FULL tiers 10/10 PASS (hold/fresh/full/d77/smoke x default+scalar:
  3008/3008/12784/57904/1232, 0 NEW, findings empty) + IDENT/PGO-IDENT 12/12 +
  -S (flush 61->35, r2 untouched, 44 = renumber churn).
- h3fact (banked prototype 55028305): IDENT 12/12 + PGO-IDENT 12/12 + warn0 +
  -S nopgo (h3_split -43, 12 d=0 churn). tiers/units OWED (never burned).
- V0 tiers banked (R23/R25). knob default-identical x4 (struct eeeccd49).
- port/results/r26mL9-p3/: 10 summaries + empty findings x10 + 4 unit logs.
  NVME waves/r26-mL9/tiers/ holds full logs + d77 shards.

## 3. CODE (all HOLD-reverted/unmerged at tip; recipes + vehicles staged)

- P3 (enc-p3.c 4c1e2ec3, minsize@9327, mk_p3.py): bytes SOUND, timing KILLED
  (tL0e wrong-way). banked as datum (L0-divergence proof).
- h3fact (enc-h3fact.c 55028305, mk_h3fact.py): shared seacut-window prefix
  (bounds proven: term entry + cost[i+1] unconditional; yf pure). bytes SOUND
  (IDENT x2), timing UNPRICED on Air (slim, union leg). BANKED.
- P3-lay twin (enc-p3-lay.c d18d7161, mk_p3lay.py): IDENT 12/12, shift proven.
  UNRUN (HOLD). gate scripts staged (pertpre aa880a94 BURNED + pertgate 4320c9a3
  + pertlay 7c572c7f UNRUN).
- E1 ImmMask / E2 strict-halves (ADD1-verdict'd): DESIGNED, unbuilt (need
  encodability verify + layout re-verify; ~0.02/~0.05%).
- M4-gate / J4-WPINS / score-arm reads: score-arm = env-fallback (not vehicle);
  M4 +2 leg read (no named gate); J4 micro-gamble (not +0.6). notes in LANE only.
- bench.c BENCH_INNER_WARMUP knob: USED on Air (k=7, B-pre), REVERTED at tip
  (HOLD). recipe: tmp/r26mL9/patch/bench-warmup.diff (pin 553c853d at burn).

## 4. COMMS

- filed: ANNOUNCE + hb1-9, PRE-REG v1 (witnessed 643a6ac4, prospective PASS) +
  Q-1 + DROPs x6 (rsvoid1, prereg1, pre1, scanbed1, h3bed1, bpre1) + claim-poll/
  QUEUED-2nd/CONFIRM-REQ/RUN-START/RUN-STOP/RELEASE + 4 commits.
- consumed: BUS-UP + welcome + WITNESS + QUEUED-confirm + CONFIRM + BREACH
  (memo PRELIM missed, proceed-on-proofs) + ANSWER-1 PRELIM/FORMAL (sidecar) +
  ADD1 (memosc) + matrix-1 (anchor 296.21) + matrix-2 (PGO-alone -2.5/-1.3) +
  memo drops x3 + flex1 tipverify1 + flex9 garnish1 + flex2 coord + tL5d drops.
- Q/A: 1 filed / 1 answered (sidecar PRELIM+FORMAL + memosc ADD1; memo proper
  dark all wave; dispatch closed Q-1 21:49, diff 0).
- footguns owned: killed-checkout repair (stale lock + 114969-file restore) +
  make-clean ate 224 tracked results (restored) + m19 port_cli-first skip +
  claim-before-CONFIRM (accepted once) + hb6 mis-stamp + sh-vs-bash `(())` x3.

## 5. R27 SEEDS

- V0-warmed bank (+4.7 SEP n=35, dual-L0 vetoes): needs +0.3 + dual-L0 flip.
  P3 drew 85-90% (mL0e fixed, tL0e worsened). next locus draws must move BOTH
  L0s (divergence datum); r2 CLOSED (healthy cold-pad shape, == tip bitwise).
- h3fact + E1 + E2 union (~+0.2-0.3 priced): banked prototype + designs; bytes
  owed (units/smoke/tiers); prescreen ONLY if re-priced >=+0.6-plausible or
  stacked with a parse-diffuse sub-site.
- parse-diffuse ledger (garnish1 A): M4 entries 124980->n2have 1492->wins 68
  (no named gate); rep+1 score-arm = env-fallback (dead end, don't bed); J4
  backext micro-gamble (1.4% pos, not +0.6). sub-site vehicle UN-NAMED.
- runscan CLOSED ever (in tip since R18; residual structural). scan-micro DEAD.
  h3 arm-cut DEAD (FULL 10+2 fires). P1/P2a/P3 all KILLED (locus sign-risk x3).

## 6. VERDICT: HOLD lane (0 ships)

- bar: 0 SEP-slower anywhere + >=5 rel-pts SEP flagship (Air n=35 A/B). best
  measured: B-pre deltas (not ship math); no gate-eligible vehicle existed.
  layout-perturb gate UNRUN (correct: no claim). L5-neutrality HELD (all arms).
- land: tip port/src == base (md5 3fec8aa3/0dae2df4; bench.c reverted).
  merge records only: LANE + Q + 6 drops + tmp/r26mL9/ (PRE-REG + patch x4) +
  port/bench/air/r26mL9/ (P3/h3fact/twin/scripts + ab-pertpre-P3 evidence 28f) +
  port/results/r26mL9-p3/ (10 summaries + findings + 4 unit logs). vehicles NOT
  for merge (P3 KILLED, h3fact BANKED-unproven).
