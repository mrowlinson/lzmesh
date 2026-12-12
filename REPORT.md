# PERFP27 — skip p27 online parse when it provably declines

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/perfP27/wt/r`, branch
  `lanes/perfP27` off `d08a8b6d9`. Scratch + TMPDIR:
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/perfP27/tmp-api-tmp/`
  (harness/: bench.c ABBA tip-vs-new, gen*.py corpora, equiv scripts;
  census2 inputs generated there, batch_driver built from WT sources).
- Machine: Apple M5 Max, load 9-38 during measurement (other lanes) —
  ABBA interleaving throughout; rounds quoted are interleaved medians.
- Change: one function `lzmesh_p27_will_decline` in
  [port/src/lzmesh_enc.c](port/src/lzmesh_enc.c) (+89/-1 incl. consult
  sites), consulted only where the online arm was already selected
  (`want_p27` in `lzmesh_u37_build`, and `lzmesh_r10_parse_chunk0_L5`).
  `LZMESH_P27_FORCE=1` keeps its meaning (predictor never fires).

## 1) Instrumentation: where online is attempted, why it declines, cost

Online attempt sites (level 5 only): `lzmesh_u37_build` dispatch
(`want_p27 = level==5 && f1_on && lzmesh_p27_want_online`, rep4-stride16
first-256KB gate <0.58, size>=256KB) -> `lzmesh_p27_build_online`;
MT chunk0: `lzmesh_r10_parse_chunk0_L5` -> `lzmesh_r10_chunk0_online`.
Temporary env-traced build (removed before ship) logged per attempt:
outcome, attempts, ntok/nb/fail, phase ns (online parse / wa103 /
h3_multi). Decline sites inside `lzmesh_p27_build_online`:

| reason | predicate | where |
|---|---|---|
| 3 fail | `p23_parse_L5_online` sets `ctx->fail` (`p23_eval_sea` returns 2: sea rollback `sea_iter>6` or sea-eval reject), ntok=1, nb=0 | inc 256K-1M, mixedseg>=1M, mixed-4M (FORCE1) |
| 12 tier2 | `lzmesh_h3_multi` measure: `!lzmesh_u3_tier2_keep(outpos,size)`, outpos>size (RAW blocks bs+5 each) | inc >=4M (after guard att2) |
| 4 nb==1 | `nb==1` at parse end | runs (all sizes), sparse <=1M (FORCE1) |
| 13 repbad | REP-take recents mismatch in `lzmesh_h3_multi` | not observed on corpus |

Auto-gate reality (ST, e05): `want_online=1` only on inc (all sizes,
declines), incwords (accepts), mixed-262K (accepts) among census2-kind
corpus; every other kind is want=0 (never attempted). Cost share of the
declined online attempt in tip inc-e05 encode (trace totals): 256K
0.52ms/~1.06ms, 1M 1.4-1.8ms/~3.9ms (~40%), 4M 18-23ms/~26.5ms,
8M 35-39ms/~55ms, 16M 79-89ms/~128ms (parse dominates; h3 ~2-7ms).
Per-shape FORCE1 labels: accept = words/dense2/dense4/pool/per64k/
incwords/mixed<=1M/sparse-4M; decline = inc (all), runs, sparse<=1M,
mixedseg>=1M, mixed-4M.

## 2) Predictor + equivalence proof

Shipped predicate (`lzmesh_p27_will_decline`, input-only): one
whole-input pass over LCG-gap sampled positions (avg gap
A=max(16, size/2^20), <=~2^20 probes, deterministic seed). Count
probes whose 6-gram occurred at an earlier probe in a bounded
4-probe exact-key table (measured hits subset of exact hits), and
distinct sampled first-bytes. **Fire iff hit6 <= 3 AND distinct >= 250.**
Early abort at hit6>3. Skipping is byte-identical wherever the
prediction holds: the stock fallthrough after an online decline is
exactly the path taken when the predictor fires.

Failed predecessors (kept out, recorded because census caught them):
- v1 stride-16 lattice: census2 viol `gen-per1000003-8388608 e05`
  +4B over Apple (plen 1000162 vs alen 1000158). Period 1000003
  mod 16 = 3 hides every sampled repeat at 8MiB (exact hit6=0 while
  online accepts via period matches).
- v2 dual 15/16 lattice with block-skip scaling: blind to
  per8388607-16M / per20000039-32M / per33554393-64M (exact hits 0;
  shift-by-period maps the sampled residue set off itself).
Random LCG gaps decorrelate occurrence pairs at any distance d
(both-sampled ~1/A^2): exact hit6 on those periods = 34802 /
8255+ / 112878, while uniform-random input has ~0 collisions in
2^48 space at <=2^20 probes. Measured margins (exact counts,
predictor-as-implemented verified by byte-identity below):
pure inc hit6=0 at 256K/1M/4M/8M/16M (5 seeds x 3 sizes);
nearest accepting cell inc-head-99.9%-words-1M hit6=14;
nearest declining-but-not-fired cell inc+0.1%-words-tail-1M hit6=11;
all other accepting corpus cells hit6>=113 or distinct<250.
Threshold 3 sits in the empty gap [0,11].

Equivalence runs (tip vs shipped binary, byte-compare):
- corpus1 (census2 kinds x 256K/1M/4M + 8M/16M specials, 44 files) +
  corpus2 (inc seeds, inc/words fraction sweeps 0.1%-50% head/tail/
  mid, mixed-262K seeds; 44 files): **704/704 identical**
  (4 levels x ST/MT x 88 files, auto/predictor active).
- corpus3 periodic adversarial (20 files: periods 17..33554393,
  sizes 256K..64M): **160/160 identical** (e05 40 + e00/e01/e09 120).
- FORCE1 tip labels vs predictor decisions: fires exactly on the
  20 pure-inc cells of corpus1+2 (all decline); zero fires on any
  accepting cell; inctail0.1%-1M declines unfired (safe miss).
- census2 full (141 inputs incl. 25 unit vectors, driver rebuilt
  from WT sources, --full vs live Apple): **564 cells, viols=0,
  dualfail=0, fullfail=0**.
- ASan spot (inc/words/mixedseg/per1000003 e05 ST): clean.
- `make test`: **ROOT-TEST-GREEN**.

Residual risk (honest): proof is corpus-exact, not a theorem over
all inputs. A crafted input whose compressible mass mostly evades
sampled 6-gram collisions (<=3 measured hits with >=250 distinct
sampled bytes) could in principle be false-fired; both-occurrences
sampling ~1/A^2 makes this require the compressible structure to be
invisible at ~1/16..1/64 of positions everywhere — no census2 kind,
fraction variant, or period in the 108-file corpus does this
(nearest accept miss distance: hit6 14 vs threshold 3).

## 3) ABBA results (ST, tip vs new, interleaved medians, 3 rounds)

inc e05 (target): 256K +29% (v3; +18/+22% in v1 rounds), 1M +23%
(+25/+20%), 4M +42% (+46/+47%), 8M +47% (+51/+50%), 16M +48%
(+54/+54%). Neighbors: inc e09 +1.1/+0.2/-1.2% (predictor is
level-5-gated; pure noise band at load 9-38, earlier rounds
-8..+10%), incwords-1M/4M -2.1/-0.5%, mixed-262K +4.2%, words-1M
-0.4%, dense4-1M +1.9%, pool-1M +1.4%, sparse-4M +0.4%,
mixedseg-1M -0.1%. MT spot (chunk0 site): inc-4M -45%, inc-16M
-28%, incwords neutral; all byte-identical. Predictor isolated
cost (auto minus FORCE=0, sequential): ~0.2ms@1M, ~2-3ms@4M,
~5ms@16M — versus 1.8/23/89ms declined-online cost removed.

## Verdict

Ship: exact-region gated skip, byte-identical on 864 identity cells
+ census2 564/564, inc e05 +23..+54% by size, neighbors neutral
within load noise. Parent quiet ABBA is the merge gate.
