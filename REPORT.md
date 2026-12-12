# RAMBOUND2 — recalibrate scratch bounds after EscFuse/IncSnap/StageRing shrinks

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramBound2/wt/r`, branch
  `lanes/ramBound2` off `c39d67129`. Scratch + TMPDIR:
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramBound2/tmp-api-tmp/`
  (`work/`: `meas.c` tracker harness copied from
  `evidence/lane-reports/ramScratchBound-meas.c`, `qprobe.c`,
  `fit3.py` mirror+fit, grid/gate TSVs, census drivers).
- Scope: bound functions only in `port/src/lzmesh_enc.c`
  (`lzm_build_bound` + new `lzm_pl3_bound`/`lzm_poolwin_bound`,
  `lzmesh_encode_scratch_size_ex` pool term). Bound-only: encoded
  bytes identical (proven below). No API signature changes.
- Prior calibration ramScratchBound (`9dae4c00f`) predates poolfragXL,
  ramEscFuse, ramIncSnap, ramStageRing. This lane re-measures the
  envelope on the current tip (11 shapes × 14 sizes × levels e00/e01/
  e05/e09, ST + MT-default, seeds 0/111/222/333 — seed formula
  `0x9E3779B9+shapeIdx*7919+sizeIdx+SEEDADD`) and recalibrates terms
  DOWN to envelope + ≤5% total margin where safe.

## Defects found on tip (pre-fix, measured this lane)

Old bound vs measured peaks on tip `c39d67129` (tracker high-water,
fallback delta at query scratch):

- ST seed0 envelope query/peak: e01 1.045–1.198 (16M 1.288);
  e05 1.344–2.248; e09 1.099–1.757. Bounds overcover (shrinks landed).
- MT-default fb>0 on OLD bound, 4 cells seed0 (+4 @3M/6M intermediates):
  pool/periodic e09 @2M ratio 0.893 (peak 28.20MB vs query 25.17MB),
  @4M 0.694 (58.41MB vs 40.51MB), @3M 0.763, @6M 0.616. Cause:
  poolfragXL cls=9 dispatch (chunk 1MiB below 8MiB threshold / 2MiB
  above, `prime_all=min(n,16MiB)`, double-keep-best) landed after the
  ramScratchBound base; the bound's pool term still mirrors the
  retired POOLSTITCH cls=4 geometry (chunk n/2 cap 8MiB) gated to
  `n >= threshold`, so the cls=9 leg is uncovered at 2–6MiB. MT cls=9
  peaks are byte-identical across seeds 0/111/222 (capacity-driven).
- ST multi-seed fb>0 on OLD bound, 2 cells: pool@2M e09 seeds
  111/333 ratio 0.701 (peak 35,918,112B vs query 25,168,718B).
  Cause: POOLFRAGXL whole keep-best wrapper (`lzmesh_encode_whole`,
  gate n≥2MiB, pool_weak sig): peak = tmp(n+n/8+4096) + max
  other-level stock peak. At n=2MiB exactly, seeds 111/333 take the
  e01 candidate's u35m6 h6 gate (gate size ≤2MiB,
  `LZMESH_U35M6_NMAX=0x200000`; slot table 2^22×8B=32MiB) while tmp
  is live → binary peak modes 17.33MB (gate off) / 35.92MB (gate on),
  identical for lv5/lv9. Prior lane could not see this: its base
  predates the wrapper. fb cells still encode byte-identically via
  malloc fallback (ident=1 pre-fix too).

## Fix (bound-only, `port/src/lzmesh_enc.c`)

- e01: slope 7.15, const 1MiB, h6 max-term unchanged (multi-seed
  envelope still tight: fit would need slope 7.29 at const 1MiB —
  NO-GO, see below). Prev switch corrected 16MiB → 8MiB span:
  actual alloc is 4·span up to span 8MiB, then RAMCHAIN adaptive
  ring ≤2^23 entries = 32MiB (`LZMESH_PREV_CAP_ENTRIES`,
  threshold 2^22). Removes 32MiB overcharge at span 16MiB,
  16MiB at 12MiB.
- e05: single affine 13.6·n+12MiB + 17MiB floor →
  three-slope PL envelope **11.5 / 10.0 / 11.75 B/B** (kinks
  8/16MiB) + 8.375MiB, prime/8 kept. Floor subsumed (PL@256K
  11.25MiB ≥ envelope×1.02). Fit on non-pool multi-seed envelope
  (mixed/mixedNR token-growth; incl. mixedNR@16M 176.0MiB spike
  and mixed@64M multi-seed max 728.6MiB).
- e09: 7.10·n + 8.8MiB, prime 2.125 →
  **4.34·n + 8.9375MiB, prime 0.85**. Affine fit on non-pool
  envelope (capacity slope was ~2.79/MiB; mixedNR envelope ~4.1;
  fit A=4.34/B=8.9375MiB ≥ envelope×1.02 at all 14 sizes,
  build-level ratios 1.020–1.077). Prime 0.85 from workers-sweep
  per-worker build slopes (pool cls=9: (1M,2M)≈12.8MB,
  (1M,4M)≈12.3MB, (2M,8M)≈19.9MB, (2M,16M)≈28.1MB per worker;
  geo inc e09 (2M,2M) slope ≈19–22MB) — minimal Ap9 passing every
  MT cell at total ratio ≥1.04 in the exact mirror (0.80 fails
  pool@8M at 1.025; 0.85 passes at 1.041).
- POOLFRAGXL whole-window term `lzm_poolwin_bound` (lv5/lv9,
  prime==0 whole builds, gate n≥2MiB): tmp(n) + Pb(n), Pb PL
  **6.5 / 0.25 / 3.0 B/B** (kinks 8/16MiB) + 1.625MiB, fit on
  poolbase points (pool peak − tmp; 2M point uses gate-off mode).
  At n==2MiB exactly, window = max(above, tmp + h6_bound(n))
  (gate intersection derived above). lv1 needs no window term
  (pool peaks ≤ lv1 envelope; own h6 max covers @2M: measured
  32.00MiB vs query 35.97MB).
- Chunked pool term: retired cls=4 block replaced by cls=9 leg
  term (lv9 only, n≥2MiB, no forced chunk): chunk9 = 1MiB
  (n < threshold) / 2MiB, prime_all=min(n,16MiB),
  term = w_eff·build(chunk9,prime_all) + staging(sumcaps) +
  fixed(2MiB+64·nch), margin +3% (geo keeps +1%). cls=7 (e01/e05
  pool → whole) covered by whole term incl. poolwin.
- Unchanged: geo chunk term + staging sumcaps `n+n/64+4096·nch`,
  fixed 2MiB, lv0 terms (whole 1MiB; staging-only chunked),
  global margin +3% + 256KiB (<64MiB) + header reserve.

## NO-GO terms (kept, with reason)

- lv1 slope 7.15 / const 1MiB: multi-seed envelope fit at target
  ×1.02 build-level requires A=7.29 (const capped 1MiB) — queries
  would *grow* ~+2% at 32–64MiB. Shrink only via prev-switch band
  (span 8–16MiB). Binding cell dense4@3M/4M total ratio 1.041/1.045
  (same class prior lane shipped at 1.044).
- lv1 h6 `+1MiB` slack: slot term is byte-exact vs measured peaks
  (8.00/16.00/32.00MiB at 256K/512K/1M–2M); ≤2% at ≤2MiB only.
- Chunked staging sumcaps + lv0 terms: retained mode reserves
  sumcaps by construction (driver budgets slots+spill to sumcaps);
  StageRing halves *streaming* slot reserve, not the retained
  worst. Retained-mode gate below verifies (min ratio 1.050).
- Geo +1% / global +3% margins: unchanged (MT scheduling variance
  measured ±1.5% run-to-run; worst MT ratio 1.041 incl. margins).

## Validation (post-fix binary, tracker harness meas_new)

Method per cell: peak = ws high-water with oversized scratch
(fb_huge=0 required); fb_q = fallback delta at exactly query
scratch; ident = bytes(query) == bytes(NULL) == bytes(huge).

| Grid | Cells | fb>0 | ident fail | min query/peak* |
|---|---|---|---|---|
| ST seed0 lv0159 | 396 | 0 | 0 | 1.045 |
| MT-default seed0 lv0159 | 396 | 0 | 0 | 1.041 |
| ST seed111 lv159 | 297 | 0 | 0 | 1.045 |
| MT seed111 spots lv159 | 192 | 0 | 0 | 1.045 |
| ST intermediates seed0 | 165 | 0 | 0 | 1.041 |
| MT intermediates seed0 | 120 | 0 | 0 | 1.041 |
| MT retained (dcap=4096) spots | 108 | 0 | 0 | 1.050 |
| MT workers=1 spots | 81 | 0 | 0 | 1.072 |
| MT workers=8 spots | 81 | 0 | 0 | 1.041 |

*peak ≥1MiB cells. Binding cells: pool@8M lv9 MT 1.041 (cls9 term),
dense4@3M lv1 1.041, dense4@4M lv1 1.045, pool@8M lv9 ST 1.049.
Multi-seed envelope (ST, 4 seeds × 11 shapes) new-query/max-peak:
e01 1.041–1.198 (≤2M = h6 structural), e05 1.052–1.249 at standard
sizes (intermediates seed0-only dips @24M 2.251/@48M 2.336 — monotone
PL interpolates; seed0 envelope there is a lower bound), e09
1.049–1.205. ST seeds 222/333 were measured pre-fix for the fit
mirror (all rows pass predicted query ≥ peak×1.04); post-fix
binary rerun on seeds 0/111 full + spots above.

Pre-fix fb cells now covered: MT pool/periodic lv9 @2M ratio 1.362,
@3M 1.366, @4M 1.388, @6M 1.453; ST pool@2M lv9/lv5 mode-B seeds
ratio 1.069 (query 38,403,344B vs peak 35,918,112B).

## Byte identity / census2

- Harness ident=1 on every gate cell (1,836 cells).
- Cross-binary enclen (old tip binary vs new binary, same cells):
  ST s0 396/396, MT s0 396/396, ST s111 297/297, MT s111 192/192,
  intermediates 165/165 + 120/120 — **0 diffs**.
- Census2 (batch_driver dual --full, manifest finalcensus2):
  base lib (tip c39d67129) vs new lib drivers built from
  `perfharness1-src/batch_driver.c`: **plen diffs=0** on 560
  unique cells (564 rows; 4 duplicate tag/level rows dedup
  identically both sides; driver reports cells=564 breaks=0 both
  runs). New lib: **viols=0, dualfail=0, fullfail=0**.
- `make test`: ROOT-TEST-GREEN (port unit suite + CLI smoke).

## ASan spot

`meas_asan` (new sources, -fsanitize=address): shapes inc/pool/
mixed, sizes 256K–4M, levels e00/e01/e05/e09, ST + MT-default
(60+60 cells) + pool@2M lv9 seed111 mode-B cell: no sanitizer
reports (stderr empty), fb=0, ident=1 on all cells; pool@2M
ratio 1.069 reproduced under ASan.

## Query-size reduction (embedder-visible, new vs old)

ST query (whole bound) / MT query (max of branches), % change:

| lv | path | 256K | 1M | 2M | 4M | 8M | 16M | 32M | 64M |
|---|---|---|---|---|---|---|---|---|---|
| e01 | ST | 0 | 0 | 0 | 0 | 0 | **−17.8** | 0 | 0 |
| e01 | MT | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| e05 | ST | −33.2 | −22.1 | −10.0 | −17.7 | −16.9 | −21.4 | −17.6 | −15.6 |
| e05 | MT | −33.2 | −22.1 | −10.0 | −17.7 | −18.6 | −18.7 | −17.6 | −15.6 |
| e09 | ST | −5.1 | −16.2 | **+52.6†** | −13.5 | −4.5 | −35.9 | −37.4 | −38.1 |
| e09 | MT | −5.1 | −16.2 | **+52.6†** | **+100.1†** | −13.3 | +15.7 | −18.7 | −29.5 |

Ranges over 14 sizes: lv0 0% (NO-GO); lv1 ST −17.8..0% (only
12M −11.9% / 16M −17.8% nonzero), MT 0%; lv5 ST −33.2..−10.0%,
MT −33.8..−10.0%; lv9 ST −38.1..−4.5% excl. †, MT −29.5..+15.7%
excl. † sizes 2M/3M (+52.6/+79.0%), 4M (+100.1%), 6M (+136.0%).

† fb-fix increases: old queries at lv9 2–6MiB (MT) and 2MiB (ST)
were *undercovered* (fb>0 on measured pool/periodic contents —
see Defects). New queries cover measured peaks at 1.36–1.45×
there (shared `build_bound` conservatism at chunk=1MiB: intercept
dominates) and 1.069× at ST 2MiB. lv9 MT@16M +15.7% (old query
covered pool peak at 1.39×; new 1.61× — per-worker build bound
from sweep maxima, concurrency-safe vs load-staggered measured
overlap). Callers sizing exact scratch by query must budget the
larger (correct) sizes at those cells.

## Residual risk

- Bound is content-free; worst-case content beyond the measured
  shape/seed envelope (e.g. ntok/n above the mixed-family envelope,
  or a pool content taking the h6 gate at a size shape not in the
  grid — gate is size-capped ≤2MiB and poolwin window is exact at
  2MiB) can still exceed it: `encode_ex` falls back per-allocation
  with identical bytes; `lzmesh_encode_strict` fails safe with 0.
  Envelope now covers: 11 shapes × 4 seeds × 14 sizes × 4 levels
  ST (222/333 at 64M on envelope-candidate shapes), MT-default,
  MT intermediates, retained-dst, worker caps 1/8, census2 inputs.
- MT peaks carry scheduling variance (±1.5% run-to-run on pool;
  measured under load avg 60–90 — quiet-machine concurrency can be
  fuller; per-worker terms are sweep-max based, worst MT total
  ratio 1.041 at pool@8M lv9).
- Intermediate sizes (3/6/12/24/48MiB) envelope is seed0 (+pool
  seed111 spots); monotone PL terms interpolate between standard
  multi-seed sizes.
- Queries shrank where previously overcovered: e05@64M ST
  953MB → 804MB (envelope peak 764MB incl. multi-seed spike);
  e09@64M ST 500MB → 310MB (peak 287MB). lv9@2M ST query grows
  25.2MB → 38.4MB (mode-B pool peak 35.9MB; previously fb).

RAMBOUND2DONE query_d=lv1:0..-17.8% lv5:-33..-10% lv9:-38..+53% fb_grid=0/1836cells identical=yes
