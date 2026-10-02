# LANE-R12-MEMO (resident memo: h123 Qs + l1d owed + L0 beds)

branch: lanes/r12-memo | base: lanes/lane-4 @49c308acf (rev-parse verified)
worktree: tmp/wt-r12-memo | style: caveman. fragments. numbers-first.
verdict: RESIDENT (2/2 Qs answered; l1d owed CLOSED; L0 beds filed).
claim: none (local-only; no Air slot; kperf checked free pre-matrix).

## 0. HEADLINE

- Q/A 2/2: ANSWER-r12-h123-1 (probe census + bound-hoist KILL solo:
  net 2.8%/1.2% br -> +0/+0.3-0.6 time; per-take hoist text-negative)
  + ANSWER-r12-h123-2 (skip census + walk census + l1d: hide-split
  KILL <=0.8%; skip-spec KILL branch; rep-shell -6 CONFIRM count,
  time OPEN; l1d H123-neutral). headline for h123: NO solo +1.5
  mechanism in probe/skip/walk; combo (~8% br -> +1-2.5 proj) or
  elsewhere (span/memory-side).
- l1d owed CLOSED: H123 L1D-neutral (n=3/3: miss +0.1/+6.3% inside
  10-42% spreads; uops +-1.6%); miss rates ld 3.6/4.4%, st 9.4/8.7%;
  cycles corroborate Air (mL1 -0.2% flat, tL1 -4.1% vs +0/+3.8).
  branch re-verify -7.53/-6.64 (r2) vs l1cont2 -7.71/-7.14.
- L0 beds: projection both convs (mL0 rel +43.1 / gap-pp +13.2 PROJ;
  tL0 +26.5 / +10.6 PROJ; evicts #1 -> ~#10) + base attribution
  (mixed: emit 47% + hist 40%; text: emit 69% + hist 30%) + p16
  overlap FLAG (L0 acc_put x H123 H3 shared site; union gate).
- port/ ZERO-diff. tmp/ ONLY (beds + answers + lane).

## 1. POLLS (queries/ x4 trees: main + r12-l0/h123/matrix worktrees)

- P1 ~11:50Z: 0 r12 Qs. P2 15:58Z: 2 live (h123-1/2, main tmp).
  P3 ~16:15Z: same 2, nothing new. P4 16:17Z: same 2, diff 0 after file.
- h123 lane coding H4 regardless (not blocked); answers price + kill.

## 2. BEDS (tmp/r12memo/; copy-only precedent, byte-gated)

- pmu/: enc_loop.c (r12l0 carry) + agg_enc.py + opts/{l1d (guided
  l1d_metrics), branch, bottlenecks}.json + run_pmu12.sh (16 runs)
  + run_pmu12b.sh (8 reps) + cells12.csv (24/24 rc=0, 0 voids) +
  runs12.log + staged-enc-h123.c (md5 859286b6 == LANE; blob-dupe,
  git-free). bins/loops/traces/XMLs excluded (NVME scratch).
- probe/: mkcensus12.py (41 region-scoped anchors, all assert-count;
  BEST/PARSE/SKIP/PROBE/MX) + census12.c + r12take.py +
  take-census.log (T4 buckets EXACT vs R11 all cells) +
  census12-{mL1,tL1,mL5,tL5}.log. generated census-enc excluded
  (recipe: mkcensus12.py staged -> NVME).
- l0x/: L0-BEDS.md (projection + attribution + surface) +
  r12memo_l0{m,t}.sample (10s first-hand).
- T4 traces: 6 cells INERT (cmp IDENT), 0 takes L0 both.

## 3. GATES

- builds: enc_loop base/h123 + census12 + port_cli12 rc=0 warn 0.
- bytes: census-vs-plain IDENT 4/4 (ck match looper); H123-vs-base
  m0/ck IDENT (diet exact); T4 INERT 6/6.
- recon: PARSE_Q==BEST_Q; mx outcomes==MX_Q; LK==MX_Q; LITF==T4
  litbytes EXACT; NEW+REP==T; skipb==rig 21590 EXACT; rig cross
  (best/mxq/link/d3/k5/mxhit/cup/take/j4eval/skip) all EXACT.
  one definitional gap: rig ext 5249 vs HITE6+HITEXT 5137 (+112,
  open, minor; E6 split is new: 92.3%/99.55% avoid extend).
- box: load 11-17 (counts robust, repeats); disk fine; no ENOSPC.

## 4. CARRIES (R12 land / R13)

1. H4 adjudication: memo priced, Air decides (rep-shell time OPEN).
2. deep-96 mL1 queries (avg ~35 hidden links): pos/log follow-up?
   bytes-capped, no diet. skip unless H4 wants it.
3. per-site L1D: deferred (no rig); static head-model stands.
4. L0 x H123 p16 union gate (sec0 flag).
5. L0 residual: huff_ord + rank_assign (mixed 12%) post-ship.
6. per-hunk CYCLES (H1/H2/H3 time split): unbuilt; would resolve
   slope sublinearity for future diets. bed design: H-only variants
   + cycles mode (6 runs). left for next memo (time).

## 5. LOG

- worktree @49c308acf; staged H123 (md5 OK) + base pins OK.
- PMU A (16) + B (8): 24/24, 0 voids, kperf free throughout.
- T4 6-cell re-bed + r12take census; census41 build + 4 cells.
- L0: projection math + 2 samples + surface grep (sibling RO).
- Qs P2 -> census/PMU/static -> ANSWERs -> LANE -> commit.
