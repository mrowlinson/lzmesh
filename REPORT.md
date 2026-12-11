# READJ12 — census-v2 violation classes fix (11 cells)

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/readj12/wt/r`, branch
  `lanes/readj12` off tip `93ec070bc`. Scratch:
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/readj12/tmp-api-tmp/r12sc/`
  (TMPDIR there; no `/tmp`, no repo `tmp/`).
- Gates: census-v2 (564 cells, batch_driver `--full` vs live Apple) viols
  11->0 + dual/full clean; make test green; perf ABBA documented per class.
- Inputs regenerated with parent's deterministic generators
  (`run_census2.py`): 115/115 generated inputs byte-identical to parent
  (`finalcensus2/inputs`, sha256 checked). Tip driver reproduced parent
  summary exactly: 11 viols, every plen/alen matches `summary.json`.

## Result (numbers first)

- Census-v2 full: **viols 11 -> 0**, dualfail 0, fullfail 0, cells grew
  vs tip **0**, shrank 78, same 482. New viols **0**.
- `make test`: **ROOT-TEST-GREEN** (1481 PASS; one pin conversion, below).
- Determinism: workers 1 vs 8 portenc identical 48/48 subset cells.
  ASan+UBSan subset (48 cells): clean, 0 viols.
- Perf ABBA (7-9 rounds rotating, median port_enc ns/cell): runs stitch
  **0.42-0.58x tip** (faster); pool whole-route **4.4x/3.5x** ST trade
  (documented, readj4/7 style); sparse-e00 **+10%** (8.2 vs 7.5 ms @8MiB,
  u35 keep-best cost); neighbors (words/mixed/inc/dense4) within ~±3%.

## Per-class diagnosis + fix

### runs (7 cells: 8388608-e09 +172, 8388609 +182/+184/+184, 16MiB +246/+399/+399) — FIXED (stitch)

- Diagnosis: `LZMESH_MT_DISABLE=1` (whole) <= Apple on all runs cells
  (Δ 0/-1); forced chunk4m loses +75..+187B (chunk restart cost).
  `LZMESH_MT_STITCH=1` fixed 16MiB + 8388608-e09 but 8388609 stayed at
  chunked bytes: stitch trace shows ci=4 (cl=1 tail chunk) never parses
  (`lzmesh_r10_parse_chunk` declines `cl<4`) -> whole stitch declines
  -> stock chunked fallback. Chunked loss = per-chunk block/Huffman
  restart + cross-boundary run re-emission (~100B/chunk).
- Fix (2 parts, both gated):
  1. Stitch tail merge: final chunk `cl<4096` merges into previous
     chunk in `lzmesh_mt_encode_stitch` setup (was: decline-all).
     Env-stitch alone now fixes 8388609-e05 (1069 <= 1070).
  2. Run-heavy detector `lzmesh_mt_run_heavy` (cls=5 in geometry2,
     e01/e05/e09): ~4096 sampled probes, forward same-byte run >=64
     (byte 0 excluded), fires at >50%. Census scan >=8MiB: runs
     99-100%, every other class 0%. Dispatch un-routes cls=5 to
     stitch (`stitch_want`, like cls=1); stitch decline -> whole.
- Result: 16MiB e01 -341 (beats whole Δ0), e05/e09 Δ0; 8388609
  e01 -79, e05/e09 -1; 8388608-e09 -1. Perf: stitch MT beats tip
  chunked MT (0.42-0.58x enc ns); whole-ST would be 3-6x tip.

### pool (2 cells: 16MiB e05 +17983, e09 +15148) — ROUTED (whole)

- Diagnosis: 64x4KiB fragments in random order. No single lag reaches
  the long-period screen (lag equality ~1/64 fragment repeats), so
  cls=0 chunked; chunk-local parse + prime window cannot reach
  fragment matches at multi-MiB distances. Stitch only extends the
  last match across boundaries: still +16807/+13891. Whole-stream:
  -5465/-8940 vs Apple. e01 chunked beats Apple by 682KiB (kept).
- Fix: fragment-pool detector `lzmesh_mt_pool_frag` (cls=4,
  e05/e09 only, in geometry2 after long-period): sampled 32B windows
  (stride 4096, >=8 distinct bytes) repeating an earlier sampled
  window at dist >=1MiB (first occurrence kept), fires at >=75% of
  >=1024 eligible, early-reject <50% after 1024 (scan cost ~0).
  Census scan: pool 92%; periodic/longrep (88-98%) return in earlier
  detectors; all other >=8MiB classes <=2% or ineligible
  (sparse/runs windows <8 distinct bytes). Zero FP on census-v2.
- Result: e05 -5467, e09 -8942 (whole route). Perf trade: whole-ST
  72ms vs chunked-MT 16ms @16MiB e05 (4.4x) — size gate wins,
  readj4/7 precedent. e01 stays chunked MT (win kept).

### sparse (1 cell: 8388608 e00 +5) — FIXED (u35 keep-best)

- Diagnosis (hypothesis corrected: NOT chunk framing — whole-stream
  also +5, block ds schedules identical port vs Apple, 136 blocks):
  16 blocks differ by Δfo ±1..2 (first diff at the fo header byte).
  Parsed blk11 tables (python lane parser): symbol seqs identical;
  Apple lit multiset {(1,1),(6,16),(7,32)} vs tip
  {(1,1),(5,1),(6,13),(7,34)} (unsym=49 -> pr3_exact10 arm).
  `lzmesh_u35_tryq` took a single desc-dealt table: no asc flip, no
  qfloor candidates (readj6 covered only the g1/p16 twins).
- Fix: keep-best in `lzmesh_u35_tryq` (mirrors READJ6): stock-desc
  (exact stock finish via extracted `lzmesh_u35_tryq_finish`, stock
  hard-decline semantics preserved) + asc flip + pr3-arm qfloor
  desc/asc, scored by exact tot_b=fo+11, strictly-smaller replaces.
  blk11 winner is the asc flip (fo 7917 = Apple). Never grows vs
  stock by construction. Cost: +10% ST e00 on sparse-like blocks
  (extra finishes; absolute +0.8ms @8MiB).
- Result: 8388608-e00 +5 -> **-33**; neighbors improve too
  (8388607 -5->-35, 8388609 -1->-39).

### mixed (1 cell: 16385 e01 +1) — FIXED (core exhaustive ≤64)

- Diagnosis: single COMP block; footer counts/modes and dist-RAW
  region identical to Apple; parsed tables: seqs equal all streams.
  tok multiset tip {(2,2),(3,1),(4,3),(5,2),(6,2),(7,5),(8,6),(9,16)}
  (pr3 PM@10, maxlen 9) vs Apple maxlen-8 multiset; len/dist: tip
  desc-deal, Apple asc-deal. 3 HUF streams -> coordinate descent
  (3 passes) stuck at local optimum: each flip alone doesn't pay,
  combined flip pays 1B (lane2 183->182).
- Fix: shared `lzmesh_huf_select_core` exhaustive search whenever
  combo product <=64 (was nhuf<=2 only; cap keeps MT neighbors at
  tip perf — words-16MiB-e05 back to 1.001x after detector trim).
  Strictly-smaller replaces: fo never grows vs stock-desc.
- Result: mixed-16385-e01 9793 -> **9792** (= Apple).

## Gates run

- Census-v2 full (564 rows incl. duplicate inc-16MiB tag rows x4,
  batch_driver `--full`, live Apple): tip 11 viols (parent-exact)
  -> new **0 viols, 0 dualfail, 0 fullfail, grew 0**.
- `make test` (BUILDDIR=scratch): ROOT-TEST-GREEN. One pin:
  `xqual fire-e00` pin== -> pin<= (u35 keep-best shrink
  3544581->3544567, roundtrip-checked; READJ8 precedent in-file).
- Perf ABBA medians (port_enc ns/cell, tip -> new):
  runs-16MiB-e05 18.4ms -> 10.7ms (0.58x);
  runs-8388609-e05 18.3ms -> 7.7ms (0.42x);
  pool-16MiB-e05 15.7ms -> 71.5ms (4.57x, whole-ST route);
  pool-16MiB-e09 20.8ms -> 71.8ms (3.46x);
  sparse-8388608-e00 7.5ms -> 8.4ms (1.10x, u35 candidates);
  mixed-16385-e01 137us -> 138us (1.01x);
  words-16MiB-e05 1.00x, mixed-16MiB-e05 ~0.99-1.04x,
  inc-16MiB-e05 0.98x, dense4-16MiB-e05 0.99x.
- Determinism (workers 1 vs 8, encdump portenc): 48/48 identical.
  ASan+UBSan subset: clean.

## Files changed

- `port/src/lzmesh_enc.c`: pool/run detectors (cls=4/5), stitch
  tail merge, u35 keep-best (+finish helper), core exhaustive ≤64.
- `port/tests/unit/test_wa104_xqual.c`: fire-e00 pin== -> pin<=.

No decoder/API changes. No stitch architecture redesign (decline
conditions only). Scope: encoder emit/dispatch only.

READJ12DONE classes=runs:fixed(stitch+tailmerge),pool:routed(whole-e05/e09),sparse:fixed(u35-keepbest),mixed:fixed(exhaustive64) viols=11->0 newviols=0 perf=runs-faster-stitch,pool-whole4.4x-trade,sparse-e00+10pct,neighbors-flat
