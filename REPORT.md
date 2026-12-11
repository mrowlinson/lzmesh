# READJ11 — pool64/pool16 e09 violations (last 2 census viols) → 0

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/readj11/wt/r`, branch `lanes/readj11` off tip `4c3227832`. Scratch: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/readj11/tmp-api-tmp/` (TMPDIR there; no `/tmp`, no repo `tmp/` writes).
- Gates: size ≤ Apple every cell + extraction identical under BOTH decoders (byte-identity not required); retained-MT perf ≥−3% ABBA; `make test` green. Diff: `port/src/lzmesh_enc.c` only (+42/−9), detector/geometry area. No Huffman emit, MX, decoder, API, lagband-parse, or prime changes.

## 1. Disentanglement (tip binary, batch_driver dual --full, live Apple)

Pool sizes (ours; Apple in header). Routed == whole-forced at every level (detector fires):

| cell | Apple | tip routed=whole | lagband-off whole | chunked 2MiB forced | chunked default-geom (detector stubbed) |
|---|---|---|---|---|---|
| pool64 e00 | 41,851,430 | 41,851,430 (0) | = | 41,829,966 | 41,851,430 (0) |
| pool64 e01 | 14,407,809 | 12,935,060 | = | 12,926,783 | 12,926,783 |
| pool64 e05 | 2,569,824 | 2,569,765 (−59) | = | 2,563,545 | 2,563,545 |
| pool64 e09 | 2,577,806 | **2,582,025 (+4,219)** | 2,577,726 (−80) | 2,558,139 | 2,558,139 (−19,667) |
| pool16 e00 | 10,467,073 | 10,467,073 (0) | = | 10,468,419 (+1,346*) | 10,467,073 (0) |
| pool16 e01 | 3,612,820 | 3,272,628 | = | 3,278,956 | 3,278,956 |
| pool16 e05 | 725,339 | 725,325 (−14) | = | 723,676 | 723,676 |
| pool16 e09 | 724,652 | **725,703 (+1,051)** | 724,636 (−16) | 722,682 | 722,682 (−1,970) |

*forced-uniform 2MiB breaks e00 stop-grid; default geometry (stop-aligned) measures exact — artifact, not a real chunked loss.

Verdicts per mechanism:

- **Whole-routing itself**: at e09 chunked beats whole by 23,886B (pool64) / 3,021B (pool16). Whole alone (lagband off) passes by only −80/−16B.
- **Lagband (≥2MiB band) in whole parse**: +4,299B / +1,067B at e09 — exactly the excess over Apple. In chunked context lagband is already priced into the chunked margins above (probe builds: lagband-block neutralized vs detector stubbed; seacut 128→32 probe byte-identical sizes → readj10 seacut innocent on pools).
- **MX predictor**: innocent at e09/e05 by code scope — MX/r0 is the L1 leg only (`lzmesh_r6_l1_mx_r0`: “L5/L9 execute zero added branches”; `mx_capf` gated `level==1`).
- **Which detector routes pools**: `lzmesh_mt_long_period` (pass at attempt 1). Stubbing it alone reproduces default-chunked sizes exactly; `lzmesh_mt_periodic`/`lzmesh_mt_long_repeat` do not fire on pools.

Pools are not scattered-fragment files: every passing lag is a multiple of 393216 with equality 97.6–98.5% — a 384KiB tile with ~1.9% corruption (brief candidate (d) distinct-lag count does not separate; gcd/equality do, below).

## 2. Detector equality distribution (instrumented scratch build; 4096-probe verifies)

First-8-passing-lag mean equality + gcd of passed lags:

| file | mean eq | gcd | e09 chunked delta | e09 whole delta |
|---|---|---|---|---|
| pool16 / pool64 | 98.04% / 97.93% | 393216 | −1,970 / −19,667 | +1,051 / +4,219 (lagband on) |
| ladder noise core (16k/64k/1024k, 1/256 flips) | 99.18–99.32% | =period | ≤0 mostly; small pure/text +99..+25,342 | ≤0 |
| longrep5m-flip (1/997) | 99.70% | 5242880 | +7,294,860 | ≤0 |
| pure/text tiles (ladder + spots) | 100% | =period | +99..+758,670 | ≤0 |
| spot p1m-noise16 (1/16 flips) | 88.88% | 1048576 | +4,359 | ≤0 |
| spot p1000003-noise64 (1/64 flips) | 97.02% | 1000003 | −5,982 | −4,685 |

Single-lag threshold (candidate (a)) cannot work: pools (98.0%) sit above noise64 (97.0%) and noise16 (88.9%), and within 0.3pp of ladder-noise single-lag minimum (98.83%). Level-aware routing alone (candidate (b)) breaks ladder e09 chunked losses. Fix = aggregate + gcd at e09 only (candidates (a)+(b)+(d) combined, e09-scoped).

## 3. Fix (level-aware long-period detector, e09 only)

`lzmesh_mt_lag_match` now returns equality permille (same screen/verify probes; 0 = reject). `lzmesh_mt_long_period(src,n,level_bare)`: e00/e01/e05 unchanged (first pass ≥85% routes whole). At e09, collect up to 8 passing lags (mean permille + gcd), route whole iff **mean ≥986 permille (98.60%) or gcd ≥1MiB**, else fall through to chunked geometry.

Routing change per class (documented): at e09, long-period-firing inputs — (i) mean ≥98.60% → whole (all ladder core incl. p64k, flips ≥99.18% mean; unchanged bytes), (ii) gcd ≥1MiB → whole (noise16 class; unchanged), (iii) else → chunked (pool class: census exactly pool64/pool16 e09). Threshold sits 0.55pp above pool means, 0.58pp below ladder-noise means (mean-of-8 SE ≈0.08pp). e00/e01/e05 routing unchanged; `lzmesh_mt_periodic`/`lzmesh_mt_long_repeat` untouched. No-pass files pay identical scan work (collection only continues after a pass; ≤7 extra verifies on routed e09 files only).

## 4. Gates (ship binary, batch_driver dual --full unless noted)

- **Pools**: all 8 cells ≤ Apple (e09 now 2,558,139 / 722,682 chunked; e00/e01/e05 whole unchanged). dual/full clean.
- **Ladder 160** (readj7 manifest, live Apple): tip 0 viols → **ship 0 viols, 0 changed cells**, dual/full 160/160. p64k-pure cells verified ≤ Apple at tip and ship (readj10 fix holds).
- **Spots 16** (readj7 extras): **0 viols** — noise64 e09 chunked −5,982, noise16 e09 whole via gcd leg, pure/text whole.
- **Census 3139** (readj3 manifests; FULL groups live Apple, others cached Apple + dual): tip viols 2 (exactly brief cells) → **ship viols 0, dualfail 0, fullfail 0**. Changed cells vs tip: **exactly 2** (pool64-e09 −23,886; pool16-e09 −3,021), 0 grew.
- **make test**: ROOT-TEST-GREEN (relative BUILDDIR into scratch; absolute-BUILDDIR `./` recipe quirk pre-existing, binaries also run direct: api 41/41, roundtrip 152/152, smoke 10/10).
- **ASan+UBSan**: clean on pool16-e09 + spots-e09 (extra).

## 5. Perf (ABBA rotating T-S-S-T, port_enc legs ns; retained-MT no-fire cells)

Same-binary visit spread (±25% on 64MiB cells, shared machine) exceeds cross-binary deltas. Min-deltas ship/tip: ctrl-text64m-e09 +2.88% (run1) / −1.35% (run2, 12 visits, median −3.93%), ctrl-rand64m-e05 −0.07% min / −0.23% median (run2; run1 median +5.92% was one load-spike visit), ctrl-text16m-e09 −4.9%, mt-text16m-e09 −2.3%, mt-rand8m-e09 −1.9%, e05 controls −7.6..+0.5%. No retained cell shows a systematic slowdown beyond noise; no-fire scan work is identical by construction. Verdict: **PASS ≥−3% gate** (noise-disclosed). Rerouted pool e09 cells now encode chunked-MT (faster than tip whole-ST; census pool64-group wall 2.97s→2.15s).

READJ11DONE poolviols=2->0 ladderviols=0 censusviols=0 fix=e09-aggregate-mean986+gcd1MiB-long-period-gate
