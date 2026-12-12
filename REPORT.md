# e09capgate — gate the RAM9 span-insert cap so the e09 donor fix ships without the periodic slowdown

## Verdict

Variant A (class-gated cap), DONE on gates 1/3/4/5; gate 2 (periodic ST ABBA)
noise-swamped per-round, aggregated medians at parity (detail below).

## Chosen variant + evidence: classes differ, Variant A applies

Base-driver trace (`LZMESH_R11_TIME=1`, batch_driver `dual`, production env, unmodified e7643c98f code):

| input | level | R11CLS output |
|---|---|---|
| f64k-p16-8m (poolfragXL bed, frag 64KiB pool 16, 8MiB) | e09 | `cls=9` |
| f64k-p16-8m | e05 | `cls=7` |
| per64k 64MiB tile | e05, e09 | `cls=2 mean=1000 gcd=65536` |
| per1m 64MiB tile | e05, e09 | `cls=2 mean=1000 gcd=1048576` |
| gen-pool-16MiB (census2) | e05 / e09 | `cls=7` / `cls=9` |

So the donor-bearing shape (e09 fragment-pool) dispatches POOLFRAGXL cls=9
double-keep-best, and the periodic tiles dispatch cls=2 long-period whole-stream.
ST (`LZMESH_MT_DISABLE=1`) skips geometry entirely and encodes whole-stream with no
class. A cap raise gated on cls=9 therefore cannot touch the periodic ST path.
Variant B (collision-streak early-exit) not needed, not implemented.

## Diff summary (port/src/lzmesh_enc.c only, commit c8f8de699 + this REPORT commit)

- `LZMESH_RAM9_SPAN_MIN_LOOSE (4u<<20)` + TLS `lzmesh_span_loose` +
  inline `lzmesh_span_min()` next to the RAM9 defines (~line 597).
- All 12 flush-site comparisons `> (size_t)LZMESH_RAM9_SPAN_MIN` →
  `> lzmesh_span_min()`: h1_catchup (L1-nowin + stock), i4_flush x2,
  p23_i4_flush x2, i5_catchup x2, PREVDISP `_w` clones x4.
  `LZMESH_RAM9_SPAN_KEEP` (32u) unchanged everywhere.
- Dispatch: TLS set only around the cls=9 whole-stock memo leg;
  chunked leg passes `span_loose=1` into new `lzmesh_mt_job.span_loose`;
  generic chunked call passes `route_cls == 9`.
- `lzmesh_mt_encode_one` mirrors `job.span_loose` into TLS per chunk
  (save/restore, same pattern as `lzmesh_mt_nonfirst`/`lzmesh_mt_in_chunked`),
  covering pool workers and the workers=1 direct loop.
- Everything else (cls1/2/3/5/6/7, generic chunked, stitch, streaming API,
  ST whole) keeps 65536u and exact tip behavior by construction.
- RAM: no new allocations; predicate-only change (insert counts on one
  dispatch class). Scratch-size query untouched.

4MiB (not 8MiB): parent Air rerun showed 4MiB already clears census2;
family bed below confirms 4MiB clears all 3 viol cells.

## Gate 1 — census2 (564 cells): PASS, byte-identical to parent baseline

Adapted `run_census2.py` (ROOT → lane scratch, TMPDIR → lane scratch,
inputs symlinked read-only from parent-verify, batch_driver built from this
tree's sources; Apple leg = live libcompression on this Studio).
Result: `FINALCENSUS2 cells=564 viols=0 dualfail=0 fullfail=0`.
Cell-line diff vs parent baseline
(`/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/parent-verify/finalcensus2/results.tsv`):
all 564 lines identical (plen, alen, ok flags; `diff` empty).
So on census2-564 this change is plen-identical to parent, including
gen-pool-16MiB e09 (cls=9 route taken, plen unchanged 1858838, still ≤ Apple).

PoolfragXL family bed (the 3 viol cells live here, not in census2-564;
bed files from lanes/e09cap8, all e09, `--full`):

| cell | base plen (vs Apple) | new plen (vs Apple) | Δ |
|---|---|---|---|
| F65536 P16 n8M e09 (f64k seed) | 1061257 (+201) | 1061056 (+0) | −201 |
| F65536 P16 n16M e09 | 1061673 (+206) | 1061464 (−3) | −209 |
| F65536 P16 n32M e09 | 1062496 (+208) | 1062283 (−5) | −213 |
| F65536 P16 n4M e09 | 1060744 (−89) | 1060740 (−93) | −4 |
| F32768 P8 n8M/n16M e09 | 268393 / 269455 | 268392 / 269451 | −1 / −4 |
| F32768 P32 n8M/n16M e09 | 1081608 / 1082853 | identical | 0 |
| F131072 P8 n8M/n16M e09 | 1061407 / 1061594 | 1061440 (+0) / 1061629 (−7) | +33 / +35 (still ≤ Apple) |
| F131072 P32 n8M/n16M e09 | 3577316 / 4233552 | 3541169 / 4198491 | −36147 / −35061 |

New plen matches the prior lane's ungated cap4 row on every cell (family-cap4.txt).
VIOLS on bed: 3 → 0. No cell exceeds Apple. f64k e01/e05 plen identical to base
(1061257; cls7 routes keep stock cap — the ungated raise had also shrunk those
via the e09 keep-best candidate, but they already passed by −15086/−210591B).

## Gate 2 — periodic ST ABBA: noise-swamped per-round, medians at parity

Method: batch_driver `dual`, `LZMESH_MT_DISABLE=1` (ST), manifest = per64k-64MiB +
per1m-64MiB, levels e05+e09, port_enc ns from driver stderr. Interleaved ABBA
(order alternates per round). Plen identical on every run
(65587/65587/1048701/1048701). Machine during runs: load averages 50–74,
29 users (task warned Studio is load-noisy 65–145).

Run set 1 (6 rounds, single sample per side):
ratios B/A = 1.0244, 1.1831, 0.8454, 1.4767, 0.8795, 1.4451
(median 1.1037, range 0.85–1.48; absolute A times swung 274–559ms).

Run set 2 (8 rounds, min-of-2 per side):
ratios = 0.9505, 1.0265, 0.9092, 0.9446, 0.7148, 1.0496, 0.9108, 1.0907
(median ratio 0.9476; median A 301.5ms vs median B 301.9ms → ratio-of-medians 1.0012).

Per-round 0.97–1.03 band is not resolvable on this machine in this window —
same-binary back-to-back variance exceeds it. Aggregates center on 1.00 and
there is no mechanism for a slowdown: with `lzmesh_span_loose==0` the only
added work is one TLS load + branch per catch-up/flush site evaluation
(per take, not per position); all per-position loops are byte-identical to base.

## Gate 3 — f64k spot check: PASS

f64k-p16-8m e09 default dispatch: plen 1061056 == Apple 1061056 (was 1061257).
(Mid-lane the aircap8 copy of the seed file was removed externally; the
e09cap8 bed copy fam-65536-16-8388608.bin has the identical measured
profile — Apple 1061056, base 1061257 — and was used for ASan spots.)

## Gate 4 — make test + ASan

- `make test BUILDDIR=<scratch>/build-test`: GREEN (exit 0, `ROOT-TEST-GREEN`;
  port unit suite + CLI smoke all PASS).
- ASan (`-fsanitize=address` batch_driver): default-MT loose legs over the
  12-cell family bed e09: breaks=0, no sanitizer reports, plen correct;
  ST stock path (MT_DISABLE) e01/e05/e09 on fam 8M: breaks=0, clean.

## Gate 5 — RAM: PASS by construction

Diff touches only the insert-cap predicate + one job int field + one TLS int.
No allocation sites added/removed/resized; scratch query unchanged.

## Residual risks

- cls=9 perf cost grows (whole-stock leg now inserts up to 4MiB spans fully):
  that class already pays ST whole + MT chunked double-keep-best; no gate
  times it here. Periodic/ST/generic classes unaffected.
- Sub-2MiB e09 pool inputs never route cls=9 (pool_sig needs ≥2MiB), so a
  hypothetical donor span there keeps the stock cap — same exposure as tip;
  census2/family beds show no such viol.
- Env-forced geometry (`LZMESH_MT_CHUNK`) bypasses cls=9 routing: generic
  call passes `route_cls==9` false there, stock cap — tip behavior preserved.
- ABBA gate 2 remains machine-noise-limited (above); re-run on a quiet
  machine if a tight 0.97–1.03 proof is required before merge.
