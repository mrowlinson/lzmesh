# pperiod — exact-period closed-form route + lane-decision estimate (perf parity P1-A4/A3) — DONE

Branch `lanes/pperiod`, base `4fc7ac0a3`. Local commit only, no push.
Production diff vs base: `port/src/lzmesh_enc.c` only (+298/−8);
`port/src/lzmesh_dec.c` and `port/include/lzmesh.h` untouched.
Scratch (base archive tree, benches, probes, census inputs/results)
lived under the lane dir `.pp-scratch/` in this WT with
`TMPDIR=/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/pperiod/tmp-api-tmp`;
removed before commit. Host: Apple Silicon, perflevel0 = 6 workers
(default MT count 6 in traces below).

Verdict: both avenues implemented and proven by the gates below.
periodic251 encode is at Apple parity in ST and MT at e05/e09;
zeros16 is now faster than Apple; rand16 ST/MT improves on the
Huffman-build side; fib16/words16 sizes unchanged (fib time
neutral, words ≤3% sampling overhead on non-flipping lanes, see
census/bench notes). Census2 stays viols=0, dualfail=0.

## Avenue 4 — exact-period closed-form route (stitch entry)

Insertion point: top of `lzmesh_mt_encode_stitch` (after its existing
guards), i.e. exactly where the old route spent 9.4ms parsing chunks
serially at workers=1 (R11T base trace: parse=9.36ms,
split+meas=2.73ms for periodic251-16M e05 ST). The synth attempt
seeds the same `merged` token stream the stitch walk would build and
jumps to the stock stitch emit section (`pp_emit` label: trailing
token, validation, recents normalization, `h3_split` keep-best arms,
`h3_multi` emit, cleanup) — framing/block-splitting is therefore
exactly stitch framing, not a new format.

Detector bounds (existing bounds, unchanged):

- Candidate sources, in order: (a) dispatch hint `per_hint` — the
  `lzmesh_mt_periodic_p` result geometry2 already computed for cls=1
  (KMP minimal period of the first 8KiB + 256KiB full verify +
  ~64K spread samples; P ≤ 8192, genuine = 2+ periods); (b) fallback
  `lzmesh_pp_prefix_candidate` — the same KMP head over the first
  8KiB with no sampled verify, so periodic-prefix-plus-tail inputs
  (which fail the sampled whole-input verify by construction) are
  reachable for the partial handback.
- Route range: `65 ≤ P ≤ 8192` (8192 = detector bound; single-block
  framing needs fo ≤ 65535, satisfied with >57K headroom).
  P ≤ 64 keeps the stock u12/u18 whole templates (dispatch
  `exact_tiny` leg unchanged); P > 8192 (census per64k/per1m/
  per1000003 shapes) keeps stock stitch/whole routes. Non-exact and
  pool-tile shapes keep stitch: the blockwise verify below exits at
  the first mismatch, and prefixes < 2MiB decline to the stock walk.

Exactness proof (NEON verify): `lzmesh_pp_first_mismatch` walks
64KiB blocks with `memcmp(src+off, src+off-P, chunk)` (NEON memcmp
on arm64; measured 0.28ms per 16MiB pass) and rescans the first
failing block scalar to return the exact first-mismatch index M
(M = n iff whole-input periodic). No sampling in the acceptance
predicate.

Whole-input emit: one synthetic token
`{litrun=P−1, mlen=n−P, dist=P, NEW}` (byte 0 is emit's pre-emit
lit, so lit stream total = P). This is the token the stitch merge
produces for an exact-periodic stream up to the finder's first-take
delta: the finder token has litrun larger by δ ≥ 0 and mlen smaller
by δ (observed δ=3 at P=1000, δ=22 at P=8192, δ=0 at P=251/65).
Both len-escape lengths are monotone nondecreasing in their values,
and at stitch sizes (n ≥ 8MiB threshold) the mlen escape is already
in its saturated 5-byte class on both sides, so emit size never
grows vs the finder token: measured deltas are exactly −δ lit bytes
(per1000: 1040→1037, per8192: 8252→8230, per251/per65 byte-identical
284/98, modes 0208 single block as base). Size ≤ stitch-current and
≤ Apple on every probed exact cell (probe6 below).

Synth-exact shortcuts inside the shared emit section (all
value-preserving for the single-token stream): validation extend
rescan skipped (it is exactly the blockwise memcmp already proven;
cov2 set to n directly); fx-cut scan skipped at e05 and zedge table
build skipped (built+failed ⇒ `zedge_hit` answers via the scalar
`zrun_edge` fallback, value-identical to the table; with one token
the only evaluation point is the token end = n, where no fx cut
(< n by construction) can land); parallel split arms forced serial
(the parallel twin is byte-identical by construction; spawning it
for 1 token cost ~1.4ms at MT e05). Resulting stitch-internal
totals (R11T, periodic251-16M): parse(incl. verify)=0.30ms,
valid=0.00, split+meas≤0.07, emit≤0.05.

Partial-period handback: if `2MiB ≤ M < n`, `M ≥ 4P` and tail
≥ 4096 bytes, the synth token covers [0,M) exactly
(`mlen=M−P`), then the remainder [M,n) is parsed by the stock
primed chunk parse (`lzmesh_r10_parse_chunk` on a fabricated
1-segment job, same prime cap `lzmesh_mt_prime_cap(level, chunk)`
as stitch chunks) and appended in global coordinates with the
same conversion the stitch walk applies to chunk toks
(`mstart = seg_base + litrun`, `lit_g = mstart − cov`); the stock
trailing-token, validation and recents passes then apply verbatim.
Any failure (segment parse decline, bounds) frees the synth stream
and falls through to the stock stitch walk with bytes unchanged.
Trace evidence: partial synth fires with nm=2 (per251×8MiB+zeros
case, all levels/workers) and its bytes are base-identical.

P=1 degenerate (zeros16): dispatch-level exact-run shortcut in
`lzmesh_encode_dispatch_inner` before geometry probes. `memcmp`
is the `is_run` predicate at NEON speed (exits at first differing
byte on non-runs); gates replicate the p11 U9RUN arm exactly
(`lzmesh_u9_run_layout` + `lzmesh_u7_comp_keep`), so bytes are the
stock whole-stream run bytes at every worker count; short capacity
falls through to stock dispatch. Skips geometry probes and the
encode_whole e05 keep-best legs (~0.65ms of the old 0.95ms).

## Avenue 3 — lane-decision estimate before Huffman build

Insertion point: `lzmesh_huf_select_core`, per lane, after the
all-equal (REPEAT) test and before `lzmesh_g1_freq8`/package-merge
— i.e. before any Huffman codes are materialized, on every caller
(`p16_huf_measure` loop2 attempt, `lzmesh_f1_rescue` measure,
single-block `lzmesh_g1_emit`). Estimator
(`lzmesh_pp_lane_est_skip`): 1/16-strided sample of the
probe-materialized lane stream → sampled Shannon entropy H in
x256 fixed point (integer log2 via clz); estimated Huffman bits =
H·n + 65 (the S5.5 rollback header constant); skip (lane stays RAW,
mode 0) when estimated gain over the RAW lane (8n bits) is below
`LZMESH_PP_EST_PERMILLE = 5` (0.5% of lane bytes). Lanes < 8192
syms always build exact; lanes > 262144 syms build exact (sample
cost/overflow guard; block lanes are ≤ 65535 in practice).
Skipped lanes publish through the existing raw-mode paths only
(mode-0 lane in the Huffman block when sibling lanes build, else
select returns 0 → caller's raw-mode COMP emit; probe-declined
blocks keep the RAW-tag emit). Never both: the freq8 histogram,
package-merge solve, candidate scoring and suffix-bit pass for a
skipped lane are never built. Token counts (litc/tokc/lenc/distc)
are the probe outs already at hand; the sampled histogram is over
the lane bytes themselves (the literal lane is the dominant term).

Calibration (scratch logging build of base: sampled-est vs true
gain `(8n − (65+pack+data))` per lane ≥8192 syms, bench shapes
ST e05/e09): flips at the 5‰ threshold occur only on rand16 and
chunked16 lit lanes (947/1003 and 1210/1234 lanes logged at e05),
and every flipped lane's true gain is ≤ 0 (worst −0.643‰, i.e.
rollback already declined it in base) → size delta 0. At 10‰ the
same holds (worst true still −0.643‰); fib16 (10 lanes), words16
(510/240), tm16 (152/96) have zero lanes below 10‰ estimated gain
— no flips at any threshold ≤ 1%. True Huffman gain ≤ Shannon
estimate (redundancy + real header ≥ 0) bounds flip cost at
~threshold of lane bytes in the worst case; the measured flip
population is the negative-gain population, and census (below)
confirms zero size flips on 564 cells. Census margin distribution
(WT run, fully-parsed rows): 379/560 cells at margin 0
(plen == alen), 432/560 within 10B — the binding constraint the
threshold was calibrated against; flips vs the r7bmerge evidence
results: 0 cells.

## Bench before/after (exact, this machine)

Method: `bench.c` copied from
`lane-scratch/parent-verify/perfr8/bench.c`; base built from
`git archive 4fc7ac0a3` in scratch, WT from this tree; back-to-back
runs, median of 9 (bench.c). Ours ms (ST = max_workers 1,
MT = default). Apple ms from the WT run (Apple column varies
±10% run-to-run; r8 baseline table in evidence is consistent).

| shape | lvl | ST base | ST WT | MT base | MT WT | Apple |
|---|---|---|---|---|---|---|
| periodic251 | e05 | 13.134 | 0.626 | 6.458 | 0.622 | 0.579 |
| periodic251 | e09 | 12.015 | 0.614 | 4.229 | 0.622 | 0.591 |
| zeros16 | e05 | 0.956 | 0.296 | 0.968 | 0.302 | 0.523 |
| zeros16 | e09 | 0.927 | 0.307 | 0.948 | 0.312 | 0.549 |
| rand16 | e05 | 53.631 | 39.098 | 23.565 | 15.902 | 13.776 |
| rand16 | e09 | 138.570 | 126.577 | 54.456 | 52.181 | 14.175 |
| fib16 | e05 | 24.086 | 23.843 | 23.879 | 23.822 | 1.263 |
| fib16 | e09 | 39.707 | 40.036 | 40.971 | 39.865 | 1.300 |
| words16 | e05 | 253.326 | 254.125 | 64.820 | 65.334 | 24.880 |
| words16 | e09 | 149.668 | 154.801 | 41.524 | 42.463 | 25.764 |

Sizes (olen) unchanged on every bench row except none: periodic251
284=284, zeros16 27=27, rand16 16777222=16777222, fib16 33680=33680,
words16 2629026 (≤ Apple 2639329/2638610). periodic251 ST speedup
21.0×/19.6× (e05/e09), now 1.08×/1.04× of Apple time (the r8
baseline was 25.9×/21.6×). zeros16 now 0.57× Apple time. rand16 ST
−27%/−9%, MT −33%/−4% (Huffman builds skipped on negative-gain
lit lanes; parse still dominates rand). fib16 neutral (its lanes
are mostly <8192 syms and its split+parse costs are untouched —
avenue 3 correctly does not fire there). words16: +0.3%/+3.4% ST —
per-lane sampling overhead on lanes that never flip; sizes
unchanged. tm16/chunked16 rows (not brief targets) also ran:
sizes identical to base, times within noise.

## Gates

- `make test` GREEN clean-env (`env -i PATH TMPDIR HOME`), run
  twice (before and after the prefix-candidate change): exit 0,
  `ROOT-TEST-GREEN`, 0 FAIL lines (5 pre-existing XFAIL expected
  lines only).
- census2 (564 cells): `run_census2.py` copied from evidence to
  scratch, ROOT=scratch/census2, `batch_driver_final` built from
  WT sources (`batch_driver.c` from evidence perfharness1-src +
  WT `lzmesh_enc.c`/`lzmesh_dec.c`): `FINALCENSUS2 cells=564
  viols=0 dualfail=0 fullfail=0`, driver breaks=0. Vs evidence
  r7bmerge/finalcensus2 results: 0 size-flip cells (no census
  shape has P∈[65,8192] exact or a positive-gain lane <5‰).
- Worker invariance: probe6 (57 cells: exact per65/251/1000/
  8192/8193/64, partial prefixes at 100KiB/1MiB/2MiB−1/3MiB/5MiB/
  8MiB/10MiB with rand/words/zeros tails, zeros16, rand4M;
  e01/e05/e09 × workers {1,2,8,default}): bytes identical across
  workers on every cell, our decode roundtrip = source, Apple
  decode of our bytes = source on every cell. Vs base lib: only
  6 cells differ — the exact per1000/per8192 cells above
  (−3B/−22B, still ≤ Apple). One synthetic partial case
  (per251×8MiB+zeros, e05/e09) is +1B over Apple in WT and
  byte-identical in base (pre-existing gap, not introduced here;
  not a census shape). `test_w16_route_matrix` in `make test`
  covers worker/budget invariance incl. periodic251-16M.
- Scratch-only probe6/probe1 outputs retained in lane evidence;
  census inputs generated under scratch ROOT.

## Files changed

- `port/src/lzmesh_enc.c`: `lzmesh_pp_first_mismatch` +
  `lzmesh_pp_prefix_candidate` + synth attempt/pp_emit join and
  synth-exact emit guards in `lzmesh_mt_encode_stitch` (signature
  gains `per_hint`; dispatch passes the cls=1 detector period);
  P=1 run shortcut in `lzmesh_encode_dispatch_inner`;
  `lzmesh_pp_lane_est_skip` + `lzmesh_pp_log2x256` in
  `lzmesh_huf_select_core`.
- `REPORT.md`: this file.
