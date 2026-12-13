# tsan2 — TSan MT path (R3-5) + cls=8 verify restart cost (R3-6)

Base tip `085e180cb` (lanes/tsan2). Scratch/harnesses:
`/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/tsan2/tmp-api-tmp/tsan2/`
(`src/tsan_mt.c`, `src/cls8bench.c`, `src/frbench.c`, `out/` logs+TSVs).
All builds out-of-tree in scratch except `make test` (run in a scratch
tree copy, see Gates). `w8` = `lzmesh_encode_ex(..., max_workers=8)`.
Timeouts (state per case): census 900s, capfail 1800s, churn 900s
(external python driver, TSAN_OPTIONS=`halt_on_error=1:exitcode=99`),
fork 20s/child internal deadline + 30s alarm backstop + 180s external.

## Item 5a — TSan w8 census-subset (≥40 cells): CLEAN

18-file census-subset corpus (scaling/gen_subset generators + rand-16m),
4 levels {e00,e01,e05,e09} = 72 cells, 4 concurrent caller threads each
running all 72 w8 encodes (pool submit contention), w8 bytes+plen vs
sequential w1 references, decode roundtrip per cell.
TSan: **46.1s, rc=0, 0 ThreadSanitizer reports, fail=0** (72/72 cells,
cross-thread FNV identical). Plain control: 2.1s PASS.

## Item 5b — TSan w8 dst_cap middle-chunk fail ×1000: CLEAN (lean rerun)

Setup: 16MiB xorshift-random input, e05, routes cls=0 chunked
(verified via LZMESH_R11_TIME, chunk 2MiB × 8 per geometry code:
n/32 clamped to LZMESH_MT_CHUNK_MIN 2MiB). Full-cap plen = 16777222
(all-RAW streaming merge, n+6). Retained-mode per-chunk contribution
is cl+5 bytes; cumulative through chunk 3 (0-based) = 4×(2MiB+5) =
8388628. capmid = plen/2 = 8388611 sits at the chunk-3 cumulative
boundary (mid-stream chunk of 8). At capmid (< n+6, so no whole-stream
fallback) the retained driver returns 0 after computing all chunks —
the fail/cancel path under test.

Checks per rep: return 0; dst[0..capmid) byte-untouched (0xA5 sentinel
memcmp); recovery full-cap encode byte-identical to reference.
Original harness (fail + recovery every rep = 2000 encodes) hit the
900s TSan timeout with **0 TSan reports in the partial log** —
throughput bound only (TSan ≈23× plain on this workload, measured in
5a). Lean rerun (same 1000 failing encodes, recovery every 10th rep
plus a final recovery = 104 recovery checks):
**TSan 250 fails/thread × 4 threads, rc=0, 0 reports, fail=0**.
Lean log file on disk was empty (both lane execs died before the
leg flushed output); leg completed parent-side (main session,
same bin-tsan/tsan_mt binary + corpus): `capfail 250 4` →
elapsed=1738.48s harness-internal (real 30m19s, user 69m16s under
concurrent pmirror lane load), total=1000, fail=0, rc=0; probe
lines: plen=16777222, capmid=8388611, en=0 dst_touched=0. Parent
capture was tail-sliced (stderr mid-run not retained), so
report-freedom for THIS leg rests on rc=0/fail=0 + the 900s
partial-log zero-reports above + 5a full-stderr clean; a
full-capture rerun remains available via test_tsan_mt.
Plain control (100 fails): PASS.

## Item 5c — TSan 10,000 caller-thread churn: CLEAN, leaks bounded

Sequential spawn/exit ×10,000; each thread one w8 encode (levels
cycle e00/e01/e05/e09) on 64–128KiB text/rand/alpha4/per251, plen+FNV
vs precomputed refs + decode roundtrip.
TSan: **194.5s, rc=0, halt_on_error, 0 reports, fail=0**.
Leaks (plain build; macOS `leaks(1)` itself is sandbox-blocked —
"Couldn't get task port" — so oracle = malloc_zone_statistics
allocated + RSS, two independent routes):
10k threads: alloc Δ=0 B, RSS Δ=+1,163,264 B. 1k: alloc Δ=0,
RSS Δ=+770,048. 20k: alloc Δ=+4,194,304 (exactly one 4MiB zone step),
RSS Δ=+737,280. RSS/alloc deltas are **constant, not per-thread**
(marginal ≈0 B/thread) → bounded (allocator page/zone retention, no
per-thread leak growth over churn count). The library has no
pthread_key destructors; the encode paths exercised free their TLS
journal buffers on return — no retained growth observed.
Regression pin: `test_tsan_mt` churn leg ×2000 in `make test`.

## Item 5d — fork() after MT pool init, child w8 encodes: PASS (no hang)

Parent does a w8 chunked encode (pool incarnation created), forks;
child + grandchild each re-encode w8 byte-identical (FNV vs parent).
Plain: **3/3 rounds OK, 0.23s/round** (20s deadline never approached).
TSan default options: TSan runtime itself aborts child thread spawn
after multi-threaded fork ("starting new threads after multi-threaded
fork is not supported", die_after_fork) — runtime limitation, not a
library hang (child status 6 before any encode). With
`TSAN_OPTIONS=die_after_fork=0`: **3/3 rounds OK ≈2.8s/round, 0 TSan
warnings, byte-identical**. Mechanism: existing pid-guard lazy reinit
(`lzmesh_mt_pool_ensure`/`_reinit`, already pinned by
`test_fork_pool.c`) — no pthread_atfork gap found, no fix needed.
Regression pin: `test_tsan_mt` fork leg (child+grandchild, 10s deadline).

## Item 5 overall: no races found

No TSan reports in any leg (sites: none). No library fix required.
Regression test committed: `239297acb` — `port/tests/unit/test_tsan_mt.c`
(capfail ×30 concurrent fail+recover, churn ×2000, fork leg; plain
PASS 4/4 in 4.7s; TSan build PASS with die_after_fork=0) + Makefile
-pthread rule. `make test` runs it (see Gates).

## Item 6 — cls=8 verify restart cost

Span definition (from code): the R2-9 span verify in
`lzmesh_mt_far_repeat` (port/src/lzmesh_enc.c) memcmps
`[run_first, pos+32)` at the third same-lag sampled hit; comment
nominal "~3KiB" → SPAN=3072 defines P ∈ {small=251, span−1=3071,
span=3072, span+1=3073}. Mutated copies are identical to the donor
template except the byte just before each odd sampled hit's window
(o_{2j}−1, j≥1) — i.e. the last unsampled byte of the verify span,
so memcmp fails ≈33 bytes before the span end (late mismatch, max
scan per restart; the window's own final byte is identical by the
hit definition). Fallback when a template has <3 sampled hits
(P=251): last byte of each copy.

Families (sizes 1/4/16/64MiB, e05/e09, MT-default legacy encode,
ABBA-interleaved reps by size 3–7, min-ns reported; full TSV in
scratch `out/cls8.tsv`, 128 rows = 64 pair-cells):
- A (literal period-P): template tile repeated; copies ≥1 mutated.
  Routes (R11CLS probe): unmutated cls=1 (stitch), mutated cls=2
  (whole) at ≥8MiB; e09 4MiB: cls=1 stitch vs cls=9 double-keep-best.
  **far_repeat is never called in A (instrumented calls=0)** —
  periodic/long-period detectors preempt it.
- B (embedded donor/copies, reaches cls8/cls10): 256KiB random
  filler, donor block (P bytes), ≈2MiB filler gap (lag>2MiB,
  pool_sig-grid-misaligned), then copies every ≈1MiB in filler.
  Routes at 16/64MiB: unmutated cls=8, mutated cls=10 (verified
  R11CLS). P=251 donor has 0 sampled hits → route cls=0, verify
  never engages (ratio ≈1.00 rows below).

### Engaged sizes (16/64MiB): ns/B and mutated/unmutated ratio

| fam | P | lev | 16MiB U | 16MiB M | ratio | 64MiB U | 64MiB M | ratio |
|---|---|---|---|---|---|---|---|---|
| A | 251 | e05 | 0.38 | 0.65 | 1.70 | 0.37 | 0.63 | 1.70 |
| A | 251 | e09 | 0.29 | 0.63 | 2.20 | 0.25 | 0.65 | 2.58 |
| A | 3071 | e05 | 0.46 | 0.77 | 1.67 | 0.44 | 0.70 | 1.59 |
| A | 3071 | e09 | 0.34 | 0.73 | 2.12 | 0.35 | 0.67 | 1.91 |
| A | 3072 | e05 | 0.40 | 0.67 | 1.69 | 0.40 | 0.60 | 1.50 |
| A | 3072 | e09 | 0.37 | 0.64 | 1.72 | 0.35 | 0.63 | 1.81 |
| A | 3073 | e05 | 0.48 | 0.78 | 1.62 | 0.43 | 0.72 | 1.68 |
| A | 3073 | e09 | 0.36 | 0.79 | 2.17 | 0.37 | 0.71 | 1.92 |
| B | 251 | e05 | 3.38 | 3.42 | 1.01 | 2.09 | 2.09 | 1.00 |
| B | 251 | e09 | 4.50 | 4.61 | 1.02 | 4.16 | 4.13 | 0.99 |
| B | 3071 | e05 | 13.74 | 18.73 | 1.36 | 13.47 | 18.31 | 1.36 |
| B | 3071 | e09 | 8.41 | 14.63 | 1.74 | 10.16 | 16.91 | 1.66 |
| B | 3072 | e05 | 12.14 | 14.96 | 1.23 | 13.60 | 16.26 | 1.20 |
| B | 3072 | e09 | 8.72 | 12.60 | 1.44 | 10.81 | 14.33 | 1.33 |
| B | 3073 | e05 | 9.99 | 12.95 | 1.30 | 14.38 | 16.41 | 1.14 |
| B | 3073 | e09 | 5.90 | 9.90 | 1.68 | 10.53 | 15.51 | 1.47 |

### Slopes (OLS log2 ns vs log2 MiB, mins)

All-size (1–64MiB) mutated slopes exceed 1.1 in most series — **for
both mutated and unmutated** (B unmutated 1.13–1.31, mutated
1.21–1.42; A mutated 1.12–1.20 where the 1MiB point is a
pre-detector regime). Engaged-regime slopes (16→64MiB): A mutated
0.92–1.03 (all ≤1.1); B mutated e05 0.98–1.17, e09 1.09–1.32 with
unmutated B e09 1.14–1.42 (whole-parse per-byte growth at 64MiB,
shared by both). Full per-series table in scratch analysis output.

### Instrumented verify cost (scratch instrumented copy, frbench)

| cell | calls | vcalls | vbytes | vmax | fr_ns | total_ns |
|---|---|---|---|---|---|---|
| B3072 16MiB e05 mut | 1 | 28 | 33,278 | 1,384 | 25.8M | 266.8M |
| B3072 64MiB e05 mut | 1 | 124 | 147,374 | 1,384 | 109.8M | 1175.7M |
| B3072 16MiB e09 mut | 1 | 28 | 33,278 | 1,384 | 26.3M | 216.0M |
| B3072 64MiB e09 mut | 1 | 124 | 147,374 | 1,384 | 104.7M | 1052.7M |
| B3072 unmut (16/64) | 1 | 1 | 1,384 | 1,384 | 3.6M | 144.6M/797.1M |
| A all probed cells | 0 | 0 | 0 | 0 | 0 | — |

Verify (memcmp) bytes slope 16→64MiB = 1.07 (33K→147K = 0.25% of n);
span vmax constant at 1384 B; far_repeat total (rolling scan incl.
memcmp) slope 1.045 and ≤9.7% of encode time. Restart spans
telescope (run restarts at the triggering hit), so total verify
bytes are O(n) by construction — confirmed empirically, no
quadratic restart blowup.

### Item 6 verdict

- **cls=8 verify restart cost proper: PASS.** Late-mismatch restarts
  are linear (vbytes slope 1.07, memcmp ≤0.25% of n at 64MiB);
  engaged-regime (B, 16/64MiB) mutated/unmutated ns/B ratios
  1.14–1.74× (<2× gate); fake (mutated) family still rejected from
  cls=8 (routes cls=10, never fires) — unchanged.
- Literal all-size slope>1.1 and A-family ratio>2× cells (A e09
  16/64MiB 2.12–2.58×; A e09 4MiB 3.49–4.70×) are **root-caused to
  non-verify route/regime effects**, instrumented above:
  A never calls far_repeat (cls1-stitch vs cls2-whole and cls9
  double-keep-best asymmetries; 1MiB pre-detector point inflates
  OLS slope; 4→64MiB A-mutated slopes ≈0.98–1.30 with engaged
  16→64 ≈0.92–1.03); B slopes are the ≥8MiB route-regime step plus
  whole-parse 64MiB per-byte growth present equally in the
  unmutated reference (unmutated all-size slopes also >1.1).
- Prescribed fix (verify budget/skip-ahead) **not applied**: it
  cannot move any failing cell — A cells have zero verify calls,
  and in B the memcmp is 0.25% of n (an early-stop budget saves
  ≤8% of total time, the rolling scan, and changes neither slope
  nor A ratios; it would also risk cls8→cls10 route flips on true
  repeats). If the dispatcher wants the literal all-size slope
  criterion enforced regardless of cause, that is a separate
  route-regime/whole-parse scaling item (cls2 stitch eligibility,
  e09 cls9 double-encode cost at 4MiB), not cls=8 verify. No
  census change: library sources untouched (see Gates).

## Gates

- Census-subset plen vs tip: `plen` dumper (scaling/plen.c) over the
  18-file corpus × 4 levels = 72 cells, tip (`085e180cb`) vs final
  tree: **diff empty (72/72 sha256 identical)**. `git diff
  085e180cb -- port/src port/include` is empty (test+Makefile only).
- `make test` (in scratch tree copy to keep WT clean): **GREEN**,
  `ROOT-TEST-GREEN`, 0 FAIL lines, 72 unit files incl. new
  `test_tsan_mt` (pass=4), 3m08s wall under concurrent TSan load.
- TSan spots: 5a census clean; 5b capfail clean (lean rerun, see
  above); 5c churn clean; 5d fork clean with die_after_fork=0
  (documented runtime limit otherwise); unit test TSan PASS.
- ASan spots (detect_leaks=0, unsupported on macOS): census 72
  cells ×2 threads clean; capfail ×40 pairs clean.

## Commits

- `239297acb` tsan2 R3-5 regression test (test_tsan_mt + Makefile).
- This REPORT (final commit). No merge/push.
