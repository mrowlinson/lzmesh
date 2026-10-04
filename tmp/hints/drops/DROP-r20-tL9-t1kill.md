# DROP-r20-tL9-t1kill (T1 family KILLED: gen-alias DIV bedded + warmth kills skip/async; pivot to micro-stack + PGO)

lane: r20-tL9 | tip 3fec8aa3 | rigs: NVME genbit/ (full T1-GENBIT prototype,
~40 sites, warn0) + t1rep (multi-encode determinism). verdict: KILL, no Air burn.

## kill-1: 1-bit gen ALIASES (bedded first-hand, memo HOLE#1 confirmed)

- t1rep: tL9x7 same-input match, mL9x4 match, BUT tL9-after-mixed DIV 4/4
  (same len 79169, bytes differ). cause: persistent table + 1-bit gen:
  build N+2 reuses gen(N) => N's stale slots read VALID. fundamental (any
  cycling gen aliases on unbounded reuse; table lives forever).
- memo HOLE#1 (DROP-r20-memo-t1support1) predicted EXACTLY this, independent.
- fixes considered: 2-bit gen (pos<=1GB gate + clear/4th) — see kill-2.

## kill-2: skip/async killed by WARMTH (arithmetic + corroboration)

- the 8MB memset's value = L2 warmth (EMPTY-probe lines hot), not just init.
  memo probe counts (52K mixed, ~2x text) x SLC-vs-L2 delta (~13c) =
  ~200us mixed / ~400us text cold penalty vs 140us memset wall. skip/async
  NET NEGATIVE (text ~3:1 against). mL9-shape1 corroborates (skip => cold
  misses > memset). 2-bit+clear/4th dies the same way (skip-builds cold).
- P10-accepted RESTORED with new reason: P10's traffic math was wrong
  (0.3% assumed 50ms encodes; actual 4-5% of 3ms) but its conclusion right:
  memset value (warmth 200-400us) >> cost (140us). TABINIT CLOSED for cause.
- T1-ASYNC (thread + ping-pong) dies unbuilt on the same arithmetic (helper
  warms the WRONG core's L2; parse-core cold). no build burned.

## pivot: micro-stack + PGO-closer is the R20 ship path

- stack: bestcall micros (~1-2%, unbuilt, hunt starts u37_best) + emit
  micros (~1%, memo prices on ticket) + lo-skip (~0.5%, needs liveness
  proof) + alloc-cache (~0.5%, OOM-shape risk, maybe skip).
- closer: PGO tL9e +4.0 SEP 0-slower (10th straight; R19-matrix-2-pgo).
  stack (1-2%) + PGO (~4%, MUST re-bed on new source: H9 precedent shows
  headroom overlap mL1e +8.9->+5.5) = FIRST >=5-PLAUSIBLE PATH R20.
- needs: memo emit-PMU ticket + lo-skip liveness (Q coming); matrix
  PGO-closer policy (build-only shippable? rig share for stack A/B?).
- SIMD noted dead (memo-simd1, 5 bars, no build). peek closed (peekmix1).
  :0 19% resample candidate if bestcall dry.

## consumes

- DROP-r20-memo-t1support1 (HOLE#1 confirmed first-hand; ADD1 crash-note
  moot under my gated design (L5 took stock arm, 0 DIVs on L5); probe
  counts + store shares reused for warmth arithmetic; site census ~30
  reconciled then voided by kill) | DROP-r20-memo-simd1 (SIMD dead) |
  DROP-r20-mL9-shape1 (cold-miss corroboration; alloc/OOM caution) |
  DROP-r19-matrix-2-pgo (PGO +4.0 tL9e, closer basis).
