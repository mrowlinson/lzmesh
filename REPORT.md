# RAMESCFUSE — h3_split cost/esc array fuse (ramHWM R6)

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramEscFuse/wt/r`,
  branch `lanes/ramEscFuse` off `20f02a2bb`. Scratch (binaries, inputs,
  harnesses, raw results): `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramEscFuse/tmp-api-tmp/work/`
  (`bin/`, `c2in/`, `results/`, `harness.c`, `tbench.c`, `abba2.py`, `cmp_ident.py`).
- Change: `port/src/lzmesh_enc.c` only (h3_split). No other files.

## Change

The parallel `cost[]` (4B/token) and `esc[]` (4B/token) arrays in
`lzmesh_h3_split` are replaced by one `fused[]` array (4B/token):

- bits 0..23: cost low bits
- bits 24..27: esc (`tok_esc` value)
- bit 28: cost-overflow flag (raw cost > 0xFFFFFF)

Sites changed (8): declaration, single malloc, fill loop, mse_skip
esc read, P17-PACK reuse (esci/costi/ovf extract), lazy-fail check
(`costi > 0xFFFFFF || ovf`), cn lookahead (mask, or saturate to
0x7FFFFFFF on overflow), REP-FRESH esc read, two frees merged to one.

Exactness argument (byte-identical by construction):

- esc range: `tok_esc` = run `esc1` term + len `esc1` term; `esc1`
  returns 1 or 5, each term 0 when below threshold. So esc is in
  {0,1,2,5,6,10}, max 10, fits bits 24..27. Measured corpus max below.
- cost overflow: stock code lazily fails (`costi > 0xFFFFFF` ->
  `goto fail`) at the overflowing token's own iteration, after any
  sea-cut litrun mutations of earlier iterations. The fuse preserves
  this exactly: fill never fails (wraps low bits + sets bit 28), the
  per-iteration check fires on bit 28 at the same point, so
  mutation-then-fail and journal contents are unchanged.
- cn lookahead (`cost[i+1]` read before token i+1 is validated):
  on overflow cn saturates to 0x7FFFFFFF. Exact in every cn arm:
  at that point S_new < 2^25 (S resets per block; each validated
  costi < 2^24; S_prev < B+1 by the cut-reset induction), so
  S_new+cn never wraps, `> M` is true and `== M`/`== M-1`/`<= M+4`
  are false, exactly as for the raw huge cost (which is >= 2^24 and
  <= ~2^31, also no wrap, same outcomes).
- esc reads (mse_skip, REP-FRESH) extract the true esc (masked
  4 bits), unaffected by overflow.
- Journal (brief caution): unchanged, by construction esc/cost are
  per-call derived scratch (freed on both exits, never persisted).
  The RAMSTITCHARM B memo delta journal and C stitch capture journal
  record litrun writes (single `tk_set_litrun` site + memo-hit
  restore), not esc/cost values; the memo stores toks/blks/journal
  only. Fuse touches no toks writes. Verified by the forced-stitch
  gate below. `lzmesh_encode_scratch_size_ex` bounds unchanged:
  fuse only shrinks actual need, bounds stay valid upper bounds
  (recalibration is a follow-up, not required for correctness).

## Esc/cost range measurement (tip probe, ST, scratch)

Instrumented tip copy (`probe_enc.c` + cost tracking in scratch):
tok_esc return max + fill-loop cost max over 12 corpus inputs
(words/inc/mixed/dense4/dense2/pool/runs/sparse/zero/per7 @4-16MiB)
x e01/e05/e09:

- esc_max observed = 6 (pool, all levels). Theoretical bound 10.
- cost_max observed = 3,245,662 (mixed@16MiB e05) < 0xFFFFFF.
- cost overflow (cost > 0xFFFFFF) count = 0 in all 36 cells.
- Synthetic LCG streams (match-starved, single-sea tokens):
  20MiB cost_max = 7,363,486, overflow 0. Overflow path is
  parser-unreachable in practice (needs one token litrun > 16.7M);
  the bit-28 lane keeps semantics exact regardless (proof above).

## Gates

- Byte-identical vs tip: 103/103 harness cells plen+hash equal
  (e05: 71 cells = 59 census-subset inputs + 12 big inputs;
  e01/e09: 26 cells = 13 big inputs incl. LCG-20M; e00: 6 spot).
  ST (`LZMESH_MT_DISABLE=1`, workers=1), cold process per cell.
- Census: batch_driver (`dual --full`, Apple cross-decode) on
  regenerated census2-gen subset (59 inputs, same gen/seeds as
  `run_census2.py`: 9 kinds x 6 sizes + per1m/per1000003/longrep/
  pool/dense2 extras) x e00/e01/e05/e09 = 236 cells:
  fused viols=0, dualfail=0, fullfail=0; penc_len tip == fused
  in 236/236 cells. (Subset of the full 564-cell census; plen
  identity + clean dual-decode legs carry the viols verdict.)
- Forced stitch (`LZMESH_MT_STITCH=1`, cli, exact-scratch path):
  words/per7/runs/inc/dense4 @16MiB e05: fused bytes == tip bytes
  5/5 (`cmp`), tip-dec(fused-enc) == input 5/5,
  fused-dec(tip-enc) == input 5/5. Journal undo/replay verified.
- ASan spot: fused cli `-fsanitize=address`, ST e05 words/inc/
  dense2 @4MiB enc+dec roundtrip OK + forced-stitch enc OK,
  zero ASan reports (`detect_leaks=0`; unsupported on macOS).
- make test: NOT green, pre-existing failure unrelated to fuse.
  Unit suite: only failures are `t_strict_exhaustion` x2 in
  test_ramapi (500 pass / 2 fail in that binary; all other unit
  binaries pass; CLI smoke green). Reproduced identically on the
  tip library (same two checks, same w=2694900; esc counter 43 tip
  vs 72 fused — MT race variance): the witness assumes exact-scratch
  ex escapes imply strict refusal, but the warm TLS memo from the
  preceding ex leg lets strict succeed at q on both builds. Fuse
  introduces zero new test failures. Recommend parent adjudicate
  the witness (warm-leg derivation) separately.

## HWM before/after (tracker harness, ST e05 @16MiB, cold process)

| input | tip peak | fused peak | delta | tip gross | fused gross |
|---|---|---|---|---|---|
| words | 50,590,176 | 45,175,744 | -5,414,432 (-10.70%) | 58,583,163 | 53,168,731 |
| inc | 75,673,153 | 75,673,153 | 0 (0.00%) | 165,110,720 | 165,110,664 |
| mixed | 107,600,612 | 107,600,612 | 0 (0.00%) | 540,374,065 | 507,892,089 |
| dense4 | 56,710,048 | 48,237,176 | -8,472,872 (-14.94%) | 67,183,634 | 58,710,762 |

Words/dense4 deltas are exact: 4B x ntok (1,353,608 and 2,118,218
esc-array entries at peak). Inc (ntok ~26) and mixed (peak set by
wa103/snap churn sites, esc array live off-peak) show 0% peak;
mixed gross still drops 6.0%. Headline peak_d = words -10.70%
(ramHWM R6 reference cell; est was -10%).

## Time ABBA (ST e05 @16MiB, paired rounds, 10 rounds ABBA/BAAB)

`abba2.py`: per-round paired delta (mean of 2 legs per build),
median over rounds. All within noise (+-2%):

| input | paired median | mean | min | max |
|---|---|---|---|---|
| words | -1.79% | -1.36% | -6.99% | +5.22% |
| inc | +0.66% | +2.15% | -4.68% | +9.99% |
| dense4 | +0.33% | +0.18% | -9.76% | +6.70% |
| mixed | -1.01% | -3.88% | -32.11% | +2.42% |

Headline time_d = words paired median -1.79% (noise band; no
regression). A first median-of-all-samples ABBA pass showed drift
artefacts (+15% mixed) that paired-round analysis removes; raw
series in `results/abba.txt` / `results/abba2.txt`.

## Caveats

- Overflow lane (bit 28 / cn saturation) never fires on corpus or
  synthetics (max cost 7.36M < 16.7M); exactness there is analytic.
- Census gate is the 236-cell regenerated subset, not full 564;
  plen identity vs tip on the subset + viols=0 vs Apple on subset.
- HWM is tracker steady peak (heap only, ramHWM method); MT/stitch
  peaks also shrink by the same per-split 4B x ntok wherever
  h3_split arrays are live at peak (forced-stitch words peak
  includes 2x10.8MiB cost/esc per ramHWM S3; not re-measured here,
  ST cells per brief gate 4).
