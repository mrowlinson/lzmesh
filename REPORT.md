# RAMINCSNAP — R9 retained-memo lane cap + R10 snap-retry esc2 by emit need

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramIncSnap/wt/r`, branch
  `lanes/ramIncSnap` off `20f02a2bb`. Scratch + TMPDIR:
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramIncSnap/tmp-api-tmp/`
  (tracker/plain harnesses, `stress.c`, `bench2.c`, census2+inc-bed inputs,
  `batch_base`/`batch_new` drivers, ASan builds, `hwm_grid.tsv`).
- Scope: `port/src/lzmesh_enc.c` only (+ new unit test). No API signature
  changes; `lzmesh_encode_scratch_size_ex` bound unchanged (still covers,
  fb=0 at query on spot cells). Machine load avg ~90 during the lane
  (timing caveat below).

## Result (numbers first)

Tracker peak = steady live malloc bytes, NULL scratch, one process per
cell (ramHWM method). Inc-class ST peak, base → new (both caps on):

| cell | base | new | delta |
|---|---|---|---|
| inc16M e05 | 75,673,153 | 57,854,083 | **−23.5%** |
| inc16M e01 | 60,812,015 | 45,081,588 | **−25.9%** |
| inc16M e09 | 63,974,147 | 55,549,603 | **−13.2%** |
| inc8M e05 | 38,629,997 | 29,697,948 | −23.1% |
| inc4M e05 | 20,108,451 | 15,644,553 | −22.2% |
| inc1M e05 | 6,217,071 | 5,104,594 | −17.9% |
| inc256K e05 | 2,744,677 | 2,454,366 | −10.6% |
| inc4M e09 / inc1M e09 | 22,590,291 / 12,244,330 | 20,484,006 / 11,717,564 | −9.3% / −4.3% |
| inc4M e01 | 32,011,068 | 28,066,162 | −12.3% |

Ablation on inc16M e05 (env knobs; all four arms fnv-identical, and
neither-arm peak+fnv+gross equal the base binary exactly):

| arm | peak | delta |
|---|---|---|
| neither (= base) | 75,673,153 | — |
| R10 only (`LZMESH_INCSNAP_BUDGET`=huge) | 73,584,546 | −2.8% |
| R9 only (`LZMESH_INCSNAP_ESC2=0`) | 59,942,746 | −20.8% |
| both (shipped default) | 57,854,083 | −23.5% |

Interaction: peak is the max over build phases. R10 alone only −2.8%
because the wa103 scoring phase (`esc = malloc(size+70000)` in
`lzmesh_wa103_score`, out of scope) becomes the peak once the C2 phase
drops; R9 caps lanes in that phase too, hence both-on −23.5%. R10's
phase-local effect is the full esc2 allocation: on inc it declines
(stats: calls=1/rep, decline=1, meas=0) so 18,939,904 B that used to be
live across the doomed C2 emit are never allocated; on success cells
(per64k census2 files, 8 with meas>0) esc2 is allocated at exactly
meas=65,596 B vs old `size+size/8+65536`.

Neighbors @16MiB e05 (35-cell tracker grid, all plen+fnv identical):
words 0.0%, dense4 0.0%, dense2 0.0%, runs/pool/sparse/per7 0.0%,
mixed −4.2% (e09: words/mixed 0.0%). Zero-eviction arms verified by
stats (`evictn=0` on words/dense4/dense2): the ntok budget term
retains token-heavy lanes in full. MT-default spots: inc16M e05
whole-routed = ST values; inc16M e09 chunked −0.7%; words16M e05
chunked +1.0% single-run with gross identical to the byte =
w8 scheduling jitter (ramHWM ±1%), bytes identical.

Time: load avg ~90 made wall-clock ABBA unresolvable (paired-ratio
quartiles spanned 0.35–2.27). In-process min-of-15 (both arms,
3 rounds): inc16M e05 mins base {62.3,67.2,66.6}ms vs new
{66.2,67.4,68.6}ms (≈+1% median-of-mins); zero-change controls
(words/dense4, no evictions, no esc2) showed ±6% min spread, so e05
time is within noise. inc16M e09 medians suggest ~+8% (L9 re-probe of
evicted traw/p16 blocks) with very wide spread — **parent perf
re-check requested on a quiet/gated bench**. Gross allocated on
inc16M e05 drops 165.1MB → 129.4MB (no esc2 malloc, no measure-call
lane copies); e01/e09 gross unchanged (eviction frees+reallocs the
same volume, peak down).

## R9 — retained memo lane budget (`lzmesh_enc.c:30391` budget,
`:30424` evict, `:30569` h3_multi save, `:37356` traw save)

The per-block probe-memo lanes saved by `lzmesh_h3_multi` loop 1
(`p16_mblk.lanes`, lit+tok+len+dist per block) and its twin
`traw_mb` in `u37_build` sum to ~1 B/B on inc-class (16,778,880 B at
16MiB: Σlitc=16,777,187, Σtokc=282) and stay live across the emit.
Cap: retain at most `budget = min(max(size/16, 4*ntok_est), 16MiB)`
bytes (ntok_est = last block end in h3_multi, pass-1 ntok at the
traw site); beyond it, free the oldest saved lanes (`ok=0`). Σlanes
≈ Σlitc + 2·Σtokc measured @16MiB — inc 16.8MB (tokc 282), words
3.0MB (1.35M tokc, budget 5.4MB → no eviction), dense4 4.2MB (2.1M),
dense2 8.9MB (3.0M), mixed 9.9MB (0.68M, budget 2.7MB → evicts lit
bulk). An evicted/unsaved block takes the pre-existing malloc-fail
path (stock re-probe in loop 2 / memo_in adoption; probe+rescue are
pure per the P16 note, FIX6 flips already force ok=0+re-probe), so
bytes are unchanged by construction. Measure-only calls
(dst==NULL) save nothing (memo freed unconsumed at the dst check).
`LZMESH_INCSNAP_BUDGET=<bytes>` overrides (0 = retain nothing,
huge = pre-R9), read once; budget=0 vs base pins pass in the new
unit test. Stats via `lzmesh_incsnap_stats` (`:30358`).

Ambistate compliance: both capped memos are call-scoped locals,
never TLS — eviction cannot create cross-call stale reads, and the
TLS generation rules (`lzmesh_h3_memo_*` ccfix2 provenance,
b64ends gen in `lzmesh_r10_memo_reset`) are untouched. Sequence
stress (below) covers reused-buffer/store-overwrite/stitch/streaming
interleavings at budgets 0/default/huge.

## R10 — esc2 sized by first-pass emit need (`lzmesh_enc.c:38272`)

The S2 snap-retry C2 candidate emitted into
`esc2 = malloc(size+size/8+65536)` (18,939,904 B @16MiB) before
knowing whether C2 declines. Now a NULL-dst measure pass returns
the dst-independent need (outpos+1, or 0 on the same
tier2/outpos/REPBAD declines); esc2 is allocated only on
meas>0, at exactly meas. Bound: a nonzero measure is
≤ size+65537 (loop-1 outpos ceiling), so esc2 never exceeds the old
cap. The emit call recomputes identical loop-1 verdicts on identical
inputs (only mutation between calls is FIX6 REP->NEW flips on the
private cp2 copy — idempotent, and already reflected in the
measure's post-rewrite accounting), so its internal need equals the
measure and cap==need passes its capacity/per-block guards exactly
as the old cap did; emitted bytes and the C1-vs-C2 comparison
(actual emit lengths) are unchanged. Fallbacks preserved: meas==0
or REPBAD → skip C2; malloc failure → skip C2; emit 0 despite
meas>0 → existing fall-through to the C1 tail.
`LZMESH_INCSNAP_ESC2=0` restores the old allocation verbatim
(neither-arm above). Decline path is strictly less work than before
(measure replaces the doomed emit's loop 1, minus esc2 malloc and
minus lane copies via the R9 measure-skip); success path adds one
probe-only measure pass (per64k cells: fnv identical, ~equal ms).

Note on sizes: Σlanes for the emit itself is bounded by
lit-bytes + ~2·ntok (each token contributes ≤1 tok symbol, ≤1 len
escape symbol class and ≤1 dist symbol class per block partition),
which is what the measure returns exactly per block as
fo+10/rhsz/bs+5 — no formula approximation remains in the shipped
path.

## Gates

- Census2 (batch_driver `dual --full` vs live Apple, regenerated
  inputs): **564 rows, viols=0, dualfail=0, fullfail=0**; plen diffs
  vs base-driver run = 0 (560 unique keys). Inc-bed (6 seeds ×
  {256K,1M,4M,16M} × e01/e05/e09 = 72 cells, dual --full):
  **viols=0**, plen diffs 0, also viols=0 with `LZMESH_INCSNAP_ESC2=0`.
- Battery smoke (port_cli vs oracle_probe, e01/e05/e09): **3696
  cells PASS**, 0 fail cells (209.6s).
- Unit: new `test_incsnap.c` 14/14 at budget=0 vs base-harvested
  pins (inc e01/e05/e09, words, dense4, mixed, runs + sequence).
  Full unit loop: every binary passes except `test_ramapi`
  `t_strict_exhaustion` (2 FAILs) — reproduced **identically on base
  HEAD** standalone (500 pass / 2 fail both arms; esc count
  nondeterministic 21–72 across runs; R10 is e05-only and this cell
  is e09-pool, budget=huge arm fails too). Pre-existing in this
  environment (load/MT-scheduling sensitive), not introduced here;
  parent verify on a quiet machine advised. CLI smoke green.
- Sequence stress (scratch `stress.c`, base vs new fnv logs):
  identical in ST / MT-default / forced-stitch configs; new at
  budget 0 and huge identical to default. Covers reused src/dst/
  scratch buffers, in-place src overwrite, small-dst partial writes,
  exact-scratch reuse, decode interleaves, streaming feed interleave
  with whole encodes, 4-thread concurrent encodes.
- Determinism: fresh-process outputs cmp-identical (inc16M e05,
  mixed16M e09); census2 lens identical base vs new.
- ASan: stress ST+MT, test_incsnap, 5 bench cells (inc/words/mixed/
  dense4, e01/e05/e09) — 0 reports, fnv match plain builds.
- `lzmesh_encode_scratch_size_ex` spot: fb=0 and ident=1 at query
  scratch on inc16M e01/e05/e09, words16M, mixed16M, dense4-16M e09,
  inc4M e05 (bound unchanged; peaks only decreased).

## Residuals / notes for parent

- After both caps the inc16M e05 peak (57.9MB) is bounded by the
  wa103 scoring phase's `esc = malloc(size+70000)` buffers
  (16.8MB) + toks presize (38.6MB) — next target if pursued, out of
  this brief's scope.
- e09 time: ~+8% median under load ~90 (min-of-15 and paired ABBA
  both unresolved at this load; controls ±6%). Re-run gated bench
  at merge.
- `test_ramapi` strict-exhaustion failure is pre-existing here
  (base-identical); if it passes on the parent machine it should
  pass for both arms.
- Scratch-size bound intentionally unchanged (envelope overcovers;
  reducing it is a separate recalibration with fb risk).

## Files changed

- `port/src/lzmesh_enc.c` (+218/−25): R9 budget/evict/skip-save at
  both p16 save sites + stats accessor + env knobs; R10
  measure-first esc2 in the S2 C2 block.
- `port/tests/unit/test_incsnap.c` (new): budget=0 pins vs base +
  sequence invariance.
- `REPORT.md`: this file.
- Scratch (not committed): harnesses, census2/inc-bed inputs +
  results, stress/ASan builds under
  `.../ramIncSnap/tmp-api-tmp/work/`.

RAMINCSNAPDONE r9=ship-20.8% r10=ship-2.8% identical=yes viols=0
