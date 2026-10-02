# LANE-R13-L0RES (flagship L0-RESIDUAL: radix sorts + dbits-reuse)

verdict: SHIP (0 SEP-slower + mixed-L0 +9.8 SEP, Air n=35; all bytes green incl 57904-direct NEW=0) | base: lanes/lane-4 @66d7320b6 (verified, drift 0)
branch: lanes/r13-l0res | worktree: tmp/wt-r13-l0res
territory: L0 enc residual (S29: huff_ord+rank ~12% mixed + bitc V2d ~9-10%); port/src/lzmesh_enc.c ONLY
style: caveman. numbers-first.

## 0. HEADLINE

- MECH (profile-first): sample 10s/cell + PMU branch mode + count variant + region micros.
  mixed-L0 (union): emit 53% / hist H1 16.5% / huffsort 7.2% / rank-msort 8.1% / bitc V2d 8.3%.
  text-L0: emit 70% / hist ~14% / bitc ~10% / sorts ~1% (nsym=25).
- D1 RADIX-SORTS: stable LSD byte radix (1-4 passes from key-OR; L0 2 passes),
  huff (freq ASC, collected-order ties) + rank (~freq ASC, sym-DESC init),
  n-gated >=64 (crossover measured 48, text/small-alpha keep stock).
  exact by unique-total-order (P13-RANK proof) + 2.5M vectors x3 shapes diff 0 fails.
- D2b DBITS-REUSE: V2c fbits == V2d dbits bit-for-bit (same freq-weighted sum);
  keep-path reuses, V2d drops accumulation (lanes only). exact by construction.
- KILLS: full-cell ablation (downstream wobble 3x); NEON-bitc (gather floor eats gains);
  radix memset-zero (no win); hist-NEON (u16 risk, own project); emit (R12 did).

## 1. PRICING

- sample mixed (7375 stacks): emit_write 3917 (53%, lines 9342-9356 put loop) /
  u35_lengths 1947 (26%, hist+bitc+V2c inlined) / rank 709 (9.6%, line 8386 msort) /
  huff_ord 696 (9.4%). text (7284): emit 70.4% / lengths 27.1% / sorts ~1%.
- PMU (xctrace branch, contested window — see bus caveat): full-mL0 1.0867M/1.094M
  cyc/rep (r1/r2 +0.7%); micros (halved: warmup doubling found by count variant):
  hist 16.5% / bitc 8.3% / huff-region 9.3% / rank-region 3.8%.
- micro hot-context UNDERCOUNTS branch-heavy sorts 2.5x (predictor); sample in-situ
  trusted for sorts. sort-fracs from wall on/off: huff 76% / rank 84%.
- counts/rep: mixed 4 tryq (0 declines) / text 6; rank+huff 1/tryq; qq loop 1 iter; g1=0.
- dose: sorts 15.3% -> ~7% (sample post-stack) + bitc 8.3% -> ~6% => ~10-11% mixed proj.

## 2. MECHANISM

- D1 helper lzmesh_u35_radix_idx(key, list, tmp, n): stable LSD ASC, OR-gated passes,
  all-equal early-out. huff site: n1>=64 radix else insertion-verbatim (+q1t[256]).
  rank site: n>=64 (~freq key + sym-DESC reverse + radix) else msort-verbatim.
- D2b: dbits=fbits on V2c keep-path (1 line); V2d drops 2 accumulations.
- blast radius: s3_huff_ord + rank_assign + tryq = L0 + L1-litonly + g1 E6 (L5/L9)
  => FULL/HOLD/FRESH/D77 all pairs. dec untouched.

## 3. GATES (LOCAL: bytes/counts first; timing on Air)

- build: stack enc 992a8804 rc=0 warn 0 (clang 21 local). bins: port_cli.base/
  .d1/.stack + bench12 pair (Air-built warn 0/0).
- units: base+D1+stack x default+scalar = 6/6 1083/1076/0/6/6 md5 78dd0b77 IDENT
  (brief scalar 1074/1067 = tl1 SKIP artifact, bus-msg sent; R12 logs 1083/1076).
- smoke: base+D1+stack 1232/0 findings IDENT (main oracle 91fad3fd).
- matrix: 12/12 IDENT (base-vs-D1, D1-vs-stack).
- sort-diff: 2.5M vectors x3 shapes 0 fails (radix vs stock insertion/msort/ord).
- FULL: base 12784/0 (533s) + stack 12784/0 (471s) NEW=0 FIXED=0.
- HOLD: base 3008/0 (129s) + stack 3008/0 (125s) NEW=0 FIXED=0.
- FRESH: base 3008 fail 5 (126s) + stack 3008 fail 5 (121s), rows IDENTICAL
  NEW=0 FIXED=0 (5 standing alphabet ENC_DIFFs, R12-precedent).
- 57904-direct: base 57904 fail 90 ENC_DIFF (2397s) + stack 57904 fail 90
  (2327s), rows IDENTICAL, NEW=0 FIXED=0 (rc=1 both = findings-present, expected).
- local: pipeline-smoke 1x1 green (warn 0/0); measurement on Air (box load 50+).
  post-stack sample: sorts 19.0% -> 11.3%, dose +9.8 proj ~10-11.

## 4. AIR (prescreen remote, serial slot; job exit 0)

- rig: port/bench/air/r13l0res/ (enc-base 0db0b219 + enc-new 992a8804 + r13ab.sh).
  n=35 (RUNS=5 REPS=7), 24 cells, 60s cooldown.
- slot: claimed 14:35 ET, released after pull+cleanup (no contention; tl1 ACKed).
  Air load1 1.22 flat, pin uniform. GATE 12/12 PASS rows168. builds warn 0/0.
- prescreen 1x2 green exit 0 first, then n=35 pid 21396 exit 0.
- cmp (remote): 3 SEP (all opt-faster) / 21 OV. grep slower = 0.
  mL0e +9.8% SEP (372.02->408.50, bands 352-376 vs 383-412);
  mL1e +5.2% SEP; mL5e +4.4% SEP (g1 radix bonus); mL9e +2.8 OV;
  tL0e +0.0% OV (486.38->486.38); tL1e/tL5e +0.7/+0.4 OV; tL9e -0.2 OV;
  dec/zeros OV (floor). bases corroborate matrix-1 tip.
- local regen: cmp.py on pulled TSVs IDENTICAL to remote cmp.txt.
- evidence: tmp/r13l0res/air35/ (cmp + build logs + GATE + 10 TSVs + run logs,
  92K; .o/.a excluded-regen). remote cleaned (bench12 count 0, staged remain).

## 5. VERDICT

SHIP. Criterion: NEW=0 (FULL 12784 + HOLD 3008 + FRESH 3008 + smoke 1232 +
units 6/6 IDENT + matrix 12/12 IDENT + 57904-direct) + 0 slower (24 cells,
grep 0) + >=5 rel pts SEP flagship (mixed-L0 +9.8, ~2x bar).
Both pp conventions: rel% (within-run A/B) mL0e +9.8% / tL0e +0.0%;
gap-pp (vs R13 Apple 862.07/932.67) mL0e -57.5->-52.6 (+4.9pp) / tL0e
-48.2->-48.2 (+0.0pp). Dose-response: post-stack sample projected
~10-11% mixed; measured +9.8 (projection accurate).
AFFECTED-CELLS: s3_huff_ord + rank_assign + tryq = L0 + L1-litonly + g1 E6;
all covered by 24-cell A/B (3 SEP-faster incl g1 bonus mL1e +5.2 / mL5e +4.4,
21 OV, 0 slower) + full batteries.
CARRIES: hist-H1 remainder 16.5% (NEON-hist own project, u16 risk); emit 53-56%
(R14?); text-D2b ~0 (bitc text share overestimated); OR-scan vs fixed-2-pass
(memo suggestion, kept safe version).

## 6. BUS (cites)

- read DROP-r13-matrix-1 (used: tip mL0e 366.57 base ref, tL0e noisy) + DROP-r13-matrix-2
  (used: PGO ~0 on L0, no PGO-stack).
- read DROP-tl1-bytes1 (used: scalar-canonical challenge -> resolved as their SKIP;
  PMU-corruption rule corroborated) + DROP-tl1-air1 (seen: prescreen n=35 shape).
- filed DROP-r13-l0res-pricing + DROP-r13-l0res-bytes1 + DROP-r13-l0res-air1.
- read DROP-r13-memo-l0res (USED: counts/dose concur; sign/blast/gate verified).
- read DROP-r13-memo-N5 + DROP-r13-memo-tl1 (IGNORED: H4/tl1 territory, not L0).
- read DROP-tl1-air1 (SEEN: prescreen n=35 shape only, not my numbers).
- inbox: 7 claimed (dispatcher-online, matrix-HOLD, matrix-FREE, memo-stagger,
  memo-NVME, mutex-ruling, memo-PMU-DONE). sent: PMU-DONE x3 + tl1-SKIP-note +
  memo-ACK + tl1-claim/release x2.
