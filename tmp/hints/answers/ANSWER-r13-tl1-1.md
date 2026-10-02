# ANSWER-r13-tl1-1 PRELIM (J4 census + H5 price + open-mech rank; ADD1 follows)

Q: (a) J4-gate census + H5-j4 price, (b) open tL1 mechs, (c) kills.
verdict: (a) J4 PASS 8.9%, fires 0.4%, backext trivial, ALL calls inlined
(0 call share). H5-j4 = predicted-br-only ~2-4% -> +0.3-0.6% MARGINAL,
TRY (10 lines, Air decides). (b) prelim rank: H5-j4 ~+0.3-0.6 / span_hide-spec
+0.2-0.4 / g1-hist-4lane ~+0.5-1 OPEN (unowned, needs blast check). (c) kills:
backext-diet, E6-slow, D3, K5, STALEBRK (carried), hide-split (carried).
bed: gcov union-tip (0db0b219) tL1 -n 10 + disasm + nm. wall: own-port + counts.

## (a) J4 CENSUS (tL1 union, 10 reps, per-rep; denom text-br 4.622M R12-H123)

- gate evals (13899): 48134/rep. chave-TRUE ~79% (~37976).
- FULL-pass (backext reached, 13905): 4283/rep = 8.9% of evals.
- backext cost: 4283 calls x 1.10 while-checks (4707 checks, 424 n++/rep,
  mean n 0.099). TRIVIAL (~5K cheap ops = 0.1%).
- FIRES (j4_hit=1): 202/rep = 4.7% of passes, 0.42% of evals. caps: >7
  1.1/rep, >litrun 142/rep. J4 functionally rare; gate-eval is the cost.
- m1/wpins/u3/backext CALL SHARE = 0: nm shows NO outline for m1, wpins,
  span_hide, store_visit (all inlined); disasm of _lzmesh_u37_parse has 0
  bl to u3_backext/u3_long_take/u3_lazy_on (all inlined on hot path).
  inlined-region execs: m1-body 4286/rep, u3-body 4286/rep, backext 4283/rep.
- level-dispatch (level==5 F / ==1 T): 2 br/eval, 100%-predicted one-way
  (level==1 const: H4-best/skip bodies entered 100%).
- CORRECTION to Q's static: no call savings exist (all inlined). br count
  CONFIRM (~96K level-dispatch = 2.1% text-br over 48K evals).
- AMBIGUITY (stated, both bounds in price): m1-evals read 4286/rep at fn
  region vs 37976 clause-evals; compiler may reorder pure &&/|| operands,
  so clause-line attribution is unreliable. discriminating test: 5-line
  census counters, or H5 A/B directly. price ranges over both.

H5-j4 PRICE (wpins-ON long-arm delete + level-dispatch cut, L1-spec):
- removes: ~2 predicted level-br x 48K evals (96K = 2.1% br) + m1/wpins
  predicted dregs (~1-2% br) + 0 calls. total ~3-4% PREDICTED br.
- time: predicted-slope 0.1-0.2 (H4-text-calibrated: H4 ~8% predicted
  removal -> +1.1 over banked) => +0.3-0.6%. MARGINAL vs +0.5-1 need.
- verdict: TRY (10 lines, exact by construction: wpins-ON const TRUE
  100%, level==1 const) with Air adjudication. backext-diet: KILL.

## (b) PRELIM RANK (post-H4 tL1; ADD1 refines with T2/probe-exact)

1. H5-j4: +0.3-0.6% (above). TRY first (smallest, 10 lines).
2. span_hide-spec: caller r0 already gates p11_hide (pos==last_end) so
   span_hide's `level!=1||pos!=last_end` retest is dead-FALSE always
   (11675 never taken, 34575 calls/rep) + level==1 const folds lo.
   saves ~3 predicted br x 34575 = 104K = 2.2% br -> +0.2-0.4%.
   MARGINAL. note: hide-TRUE 120/rep (0.35%); rule load-bearing, keep.
3. g1-hist-4lane (H1-analog): g1_build (22 calls/rep, n~3959) runs OWN
   scalar hist (87102 incs/rep, 14998-14999) + s3 (24 calls, n1~46,
   ~10K checks) + rank (22 calls, ~6K compares). u35_lengths NEVER runs
   on tL1 (all #####) so H1 does NOT cover tL1-hist. prize ~1-2% ops.
   OPEN: blast radius = g1 callers (16232/17768, non-L0 paths);
   NO double-bed w/ l0res (theirs = u35_lengths, disjoint fn).
   needs: caller-level census (L1-only? L5/L9 too?) + Air A/B.
4. skip store-side: 10045 visits/rep x (1br+4st+ld+mul) + tail 0.
   MEMORY-side: OUT of memo scope (brief), tl1's call. no price.
5. probe T2/sb_of: load-bearing, no design (carried). T-loop 38094/rep.

## (c) KILL-LIST (union-tip gcov)

K1 backext-diet: 0.1% ops. KILLED. K2 E6-slow: 169 full-extends/rep
(99.6% take E6-ctz fast). KILLED. K3 D3: 1074/rep minimal (1 heq +
return). KILLED. K4 K5: fallback body NEVER taken (8971 evals, 0);
remember 120 heq + 116 extend micro. KILLED. K5 STALEBRK: carried 0/0
(ANSWER-2). K6 hide-split: carried <=0.8% (ANSWER-2). K7 treewalk:
carried 0.4% (L0-lane).

## beds

gcov tL1 (10 reps, ck dd24..=ANSWER-2 recon EXACT): NVME scratch;
counts in tmp/r13memo/probe/J4CENSUS.md (ADD1). recon: mx-miss 20.9%
EXACT vs ANSWER-2, rep 0.23%, mx-links 0.82/q EXACT, takes T-loop
38094/rep. methods: gdmp.py + enc_loop_cov (recipes in lane).
