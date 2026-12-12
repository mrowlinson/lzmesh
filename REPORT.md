# PERFF1 — F1 fixpoint iteration economics: ship cap 24->12 (L5 wa103)

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/perfF1/wt/r`, branch
  `lanes/perfF1` off `d08a8b6d9`. Scratch (all outputs):
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/perfF1/tmp-api-tmp/`
  (harness/: `mapping.py`, `caprun.py`, `abba.py`, `batch_driver.c`,
  `census_regen.py`, instrumented copies `enc_inst*.c`).
- Scope honored: F1 fixpoint loop only (`lzmesh_u37_build` in
  `port/src/lzmesh_enc.c`). No decoder/API/detector-threshold changes.
- Ship: one line — L5 wa103 iteration cap `24 -> 12`. All other caps
  unchanged (L5 non-wa103 base 6 + wave-to-40, L1 wa103 6, else 2).
  Iterations >=6 are unscored (scored pool `LZMESH_WA103_MAXIT=6`):
  cutting them only switches the outcome from converged framing to
  the existing `!conv` fallbacks (spendfix rescue, then keep-best,
  then pass-1 fail-safe).

## Iteration economics (mapped)

Method: instrumented copy of tip `lzmesh_enc.c` (scratch only; sizes
verified byte-identical to release base on every mapped cell) timing
each iteration's reparse / shipped-score / split / rawflags-probe and
scoring every iteration offline. Beds: 47 custom mixed-family files
(words/inc halves, reversed, 64K-interleaved, desert 64K..4M inserts,
zip synthetics; 256K-64M) + census2 inputs >=256K, ST, e05 primary
(100 cells) + e01/e09 controls on heavy cells.

Iteration counts (e05, 100 cells): its=0 x75, 1-5 x15, 6 x1, 7 x1,
8 x1, 11 x1, 12 x1, 17 x1, 24 x4. Fixpoint-heavy cells are exactly:
mixed family (words->inc: wa103 fires, gap = inc tail) and
interleave family (wa103, never converges: its=24 exhausted).
incwords/words/inc/desert<=1M: its<=3. e01/e09 controls: its=0
everywhere (fixpoint block is L5-only in practice: L1/L9 run the
wa_tiled driver, `f1=0`). One s2_blind-only cell seen (zipc1m,
wa=0 sb=1, conv it2); the !wa103 wave-to-40 extension was exercised
by no bed — left untouched.

Per-iteration cost at 16M (load-inflated medians, 64 tail-cell
iterations): reparse 42ms, shipped score 33ms (iterations 0-5 only;
populates the h3_split memo so split ~1ms there vs ~10ms unscored),
rawflags probe ~6ms. Unscored tail iteration ~= 58ms; scored ~= 82ms.

Score trajectories (offline score of every iteration's takes):
- mixed family (census + custom, 1M-64M): score CONSTANT across all
  iterations (uniq=1, range 0B). Iterations move cuts (first-diff
  block index advances 68->202 over 17 iters on mixed16) without
  changing framed size. Converged size == every iteration score.
  Pass-1 score is SMALLER than converged on every mixed cell
  (mixed16: 9706084 vs 9706974) — converged framing never wins here.
- desert4M-insert cells: minimum at it0 (6172364 / 14074778),
  converged worse by +261B / +36B.
- interleave cells: scores oscillate per iteration (range 674B-3.8KB,
  min at it1/it3/it20 by size), all worse than pass-1; final outcome
  at tip is already pass-1 via keep-best/fail-safe after spendfix
  declines. Late iterations never win on any measured cell:
  min(pass1, it0..it5) <= converged on 12/12 heavy cells.

Spendfix (the !conv L5 rescue that preempts keep-best) is itself a
fixpoint loop (cap 24 parse+probe iterations): mixed16 converges at
internal it9 (~350ms load-inflated, ~9 iterations), interleave
declines after ~190ms (S3 projection bail). This cost bounds what a
cap can save: cutting iterations only pays where saved tail
iterations exceed spendfix cost.

## Options measured (sizes vs base/converged, ground truth)

12 heavy cells x {cap4,cap6,cap8,cap12} + early-stop eps={0,64,1024}
(score improvement < eps twice consecutively, offline-scored):

| cell (e05 ST) | base its | cap4 | cap6 | cap8 | cap12 | early64 |
|---|---|---|---|---|---|---|
| census gen-mixed-8388607 | 12 conv | =base | =base | =base | =base | =base |
| census gen-mixed-8388608 | 8 conv | =base | =base | =base | =base | =base |
| census gen-mixed-16M | 11 conv | =base | =base | =base | =base | =base |
| custom mixed-16M | 17 conv | =base | =base | =base | =base | =base |
| custom mixed-64M | 24 !conv | =base | =base | =base | =base | =base |
| interleave-4M/16M/64M | 24 !conv | =base | =base | =base | =base | =base |
| desert4194304-16M | 6 conv | =base | =base | =base | =base | =base |
| desert4194304-64M | 5 conv | +7B | =base | =base | =base | =base(+7B)* |
| interleave-1M | 7 conv | +164B | +164B | =base | =base | +164B |
| mixed-4M | 4 conv | =base | =base | =base | =base | =base |

*=early64 bails at it2 -> spendfix (+7B vs converged). "="+delta vs
base size; every capped size still <= Apple (margins in results/).
Mechanism: capped cells land on spendfix framing, which equals
converged framing on all >=8M measured cells (byte-identical on
mixed16, direct cmp) and <= +164B at 1M. !conv24 cells are
cap-invariant for any cap>=6 (spendfix declines identically;
keep-best pool is frozen after it5) — pure wasted iterations at tip.

Not shipped:
- Early-stop (eps 0/64/1024): eps=0 never fires on flat mixed scores
  (improvement 0 not < 0); eps>=1 bails at it2 on mixed/desert and
  matches cap4 outcomes (incl. +7B desert64, +164B interleave1M
  spendfix deltas). Gains ~2 scored iterations over cap6 on flat
  cells only; needs a tuned constant and pool-shrink risk when
  spendfix declines. Dominated by cap12 on risk-adjusted basis.
- Pick-best-before-spendfix reorder (measured in instrumented copy):
  pool-best <= converged on 12/12 cells and skipping spendfix would
  gain ~+10% even on census mixed16 — but pool framing is
  stock-split framing, and the pdf-e05 class is documented
  (wraw10/11 reports) at +178B over oracle under stock framing vs
  spendfix oracle-exact at tip. That is exactly the
  late-iterations-win shape the brief protects. Rejected.
- Incremental reparse: not attempted. (a)/(b) sufficient; split-mutates-
  litruns hazard (perfST2 dead-end note) makes block-level reuse
  unsound without a full suggested-key redesign.

Cap choice: 12 (not 6) because (i) it preserves every measured
converged cell byte-identically (max census conv = it11; zip-e05
conv it8 from WRAW18 also preserved), (ii) !conv24 waste harvest is
the dominant measured cost (+30-38% below), (iii) cap6's pocket
(conv it6-11 cells paying spendfix) hit 4 measured cells incl. the
canonical census mixed16, cap12's pocket (conv it13-23) hit 1
(custom mixed16, size still == base via spendfix).

## Gates (patched, cap12)

- census2 (own driver built from WT sources, --full semantics:
  port vs live Apple sizes + dual cross-decode; driver validated by
  reproducing tip census2 exactly: 564/0/0/0 at base):
  **cells=564 viols=0 dualfail=0 fullfail=0**, MT and ST modes.
  Size diffs vs base: 0 cells both modes.
  Note: `parent-verify/finalcensus2/` was cleaned mid-lane; inputs
  regenerated in scratch with the original census2 generators
  (evidence/lane-reports/run_census2.py) and verified identical
  (gen-mixed-16M: its=11, scores match pre-cleanup mapping).
- Mixed beds (47 files x 4 levels = 188 cells, same driver):
  ST **viols=0**, size diffs vs base: 0 cells.
  MT: 1 viol — `desert1048576-16777216 e05` (3532502 vs Apple
  3523538) present IDENTICALLY at base tip (pre-existing on this
  synthetic bed, size unchanged by patch); MT diff vs base is only
  interleave-16M e05 -839B (improvement).
- `make test`: ROOT-TEST-GREEN.
- Byte identity: ST sizes identical to base on 188/188 bed cells and
  564/564 census2 cells; mixed16 ST output byte-identical (cmp).

## Timing (ABBA release base vs patched12, ST, interleaved medians)

Machine load 9-24 during measurement (other lanes active) — absolute
times indicative, interleaved ABBA authoritative; parent quiet ABBA
will re-measure.

| cell | base | patched | gain |
|---|---|---|---|
| interleave-16M e05 | 1.733s | 1.176s | +32.2% |
| interleave-64M e05 | 6.538s | 4.299s | +34.3% |
| mixed-64M e05 | 7.531s | 5.263s | +30.1% |
| census gen-mixed-16M e05 | 0.680s | 0.694s | -2.0% (identical work; noise) |
| custom mixed-16M e05 | 1.062s | 1.242s | -16.9% (pocket: conv it16 -> 12 iters + spendfix) |
| words-16M e05 (neighbor) | 0.111s | 0.114s | -2.3% (noise, identical path) |
| mixed-16M e01 / e09 (neighbors) | 0.103s / 0.229s | 0.102s / 0.231s | +1.5% / -0.9% (flat) |

For comparison cap6 measured (same method): interleave16 +54.2%,
mixed64 +40.5%, interleave64 +50.9%, custom mixed16 +15.9% median —
at the cost of spendfix pockets on conv it6-11 cells incl. census
mixed16 (-5.8% median of 3 runs) and +164B on interleave-1M.

## Residual risks (disclosed)

- Conv it13-23 pocket: capped cells pay K iterations + spendfix
  (~9 parse+probe iterations) and can regress up to ~17% time
  (custom mixed16 measured) — size unaffected (spendfix == converged
  measured). Cells in this pocket are slow-wave convergers; rarer
  than cap6's pocket in mapped distribution.
- s2_blind wave-to-40 path untouched and unexercised by beds; a
  wave-heavy unseen cell keeps tip behavior exactly.
- Real zip-e05 (conv it8) preserved byte-identically under cap12;
  synthetic zip beds (stored/deflated mixes, 0.6-9.4MB) all
  size-identical base vs patched.
- MT chunk0 runs the same loop; census2 MT diffs = 0, beds MT diff
  is one improvement (-839B interleave16 e05).
