# CENSUS3 — adversarial coverage: detector boundaries + size boundaries + decoder fuzz

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/census3/wt/r`, branch
  `lanes/census3` off tip `7afc21cf3`. Scratch (all artifacts):
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/census3/tmp-api-tmp/c3/`
  (TMPDIR there; no `/tmp`, no repo `tmp/`).
- Gates: size <= Apple per file + dual-decode identical + full legs clean
  (`batch_driver dual --full` vs live Apple libcompression, in-process).
- Harness: `batch_driver.c` (evidence `perfharness1-src/`), census2-pattern
  driver copied to scratch. Generators: `gen_census3.py` (seeded,
  deterministic; main shapes generated at 8MiB max and sliced per size).

## Result (numbers first)

- Part A census3: **1143 cells, viols 8 -> 1**, dualfail 0, fullfail 0
  (post-fix). Fixed classes **2** (moderate-run routing, pool gate).
  Open class **1** (alpha5-e09 parse, below — reported, not guess-fixed).
- Extra probes below the brief sweep floor (rd10/15/20/25/27 x e01/e05/e09,
  15 cells): pre-fix 7 viols -> post-fix **1** (rd20-e05, below).
- Census2 full rerun post-fix: **564 cells, viols 0**, dual/full clean,
  grew 0 / shrank 0 vs tip (560 unique tag-keys; script count 564).
- `make test` (BUILDDIR=scratch): **ROOT-TEST-GREEN**, no pin changes.
- Part B fuzz: **2868 cases, crashes 0** (0 hang, 0 ASan, 0 UBSan).
- Part C determinism: **150 MT cells, workers 1/2/4/8/16 all identical**
  (enc plen+hash; 16 clamps to 8 per API). encode_ex vs encode lengths
  agree on 135 overlapping cells.

## Part A coverage (1143 cells)

- Main grid: 29 boundary sizes {0,1,15,16,17,63,64,65,4095..4097,16383..16385,
  65535..65537,262143..262145,1048575..1048577,4194303..4194305,8388607..8388609}
  x shapes {zero,inc,words,runs,sparse,dense2,dense4,per7} x 4 levels = 928.
  Pre/post: **0 viols** (466 shrank/same split unchanged by fixes).
- Run-density sweep: fraction of >=64B same-byte runs 30..70% step 5 at
  8MiB+1KB, e01/e05/e09 = 27. **Pre-fix 6 viols** (below).
- Pool-repeat sweep: fragment repeat 50..95% step 5, 16MiB, e05/e09 = 20.
  **Pre-fix 1 viol** (below).
- Periodic periods {4093,4096,65521,65536,1000003,2^20-1} at 8388609 x4 = 24. 0 viols.
- Alphabet sweep n=64K symbols {2,3,4,5,8,16,64,255,256} x4 = 36.
  **Pre-fix 1 viol** (alpha5-e09 +14; below).
- Distance repeats dist 2^k+{-1,0,+1}, k=12..20, n=2*dist+64KiB, x4 = 108. 0 viols.

## Fixed class 1 — moderate run density (cls=6, whole route)

Cells pre-fix: rd30-e01 +26, rd35-e01 +237, rd40-e01 +86, rd50-e01 +1679 /
e05 +806 / e09 +1627 (8MiB+1KB). Extra probes: rd15-e05 +151, rd20-e01 +34,
rd25-e01 +593, rd27 all levels +1424..+2244.

Diagnosis (route matrix default/whole/stitch x rd10..70, all levels):
probe fractions (readj12 run probe, replicated): rd10 9.7%, rd15 14.6%,
rd20 ~19.5%, rd25 ~24.4%, rd27 ~26.5%, rd30 29.4%, rd35 34.5%, rd40 39.5%,
rd45 44.5%, rd50 49.4%, rd55+ >50% (cls=5 stitch, passes). Whole-stream
measures <= Apple on every sweep cell except rd20-e05 (deltas mostly
-39..-1190); stitch does not (rd35-e01 +44, rd50 +541..+1456, rd25-e01 +469,
rd27 +1167..+2168). The >50% stitch gate misses rd50 (49.4%) outright.

Fix (`lzmesh_mt_run_probe` + geometry2): probe returns 2=heavy (>50%, cls=5
stitch, unchanged), 1=moderate (>=12.5%, <=50%) -> **cls=6 whole route**
(return n, no stitch_want), 0=none. Floor 12.5% sits between rd10 (9.7%,
stays chunked, pass) and rd15 (14.6%, fires). FP scan: every other >=8MiB
class on census3 (main shapes) and census2 measures 0.0000 probe hits;
census2 rerun grew=0/shrank=0 proves no census2 cell re-routed.

Result: det chunk 47 cells viols 7 -> 0. Six previously-passing rd cells
grow under whole route but stay <= Apple (rd30-e09 -59, rd35-e09 -60,
rd40-e05 -616, rd40-e09 -72, rd45-e01 -82, rd45-e09 -106 deltas vs Apple).
Perf: det-chunk port_enc leg totals 1.082s -> 2.264s per 47 cells (2.09x,
single-pass sums); 3-cell median wall now vs forced-chunk (`LZMESH_MT_CHUNK`)
1.91x. Whole-ST trade on a narrow gated class (pool precedent 4.4x).

## Fixed class 2 — pool gate 75% -> 70% + optimistic early reject

Cell pre-fix: pool90-16MiB-e05 +599 (e09 passed chunked by -1558).

Diagnosis: growing-pool sweep full-scan hit fractions 39.3% (pool50) ..
73.3% (pool90) .. 80.8% (pool95). Pool90 sits at 47.7% hits at sample 1024
(distances >=1MiB cannot exist early in a growing pool), so the old
<50%-at-1024 early reject cut the scan, and 73.3% missed the 75% gate
anyway. Whole-stream measures -14707 vs Apple on pool90-e05. Pool85
(68.3%) stays chunked and passes (-5607).

Fix (`lzmesh_mt_pool_frag`): fire gate 75% -> 70%; early reject now breaks
only when hits + all remaining samples cannot reach 70% (optimistic bound
over `nsamp - samp`). Census2 pool (92%) already fired; no other >=8MiB
class on census2/census3 measures in (70%,75%) except periodic tiles that
return in earlier detectors (per4096/per65536 = 87.5% but cls=1 first).

## Open class A — alpha5-65536 e09 (+14) NOT fixed (parse divergence)

Block framing parse (port vs Apple encdump streams; parser in scratch
`parse_blocks.py`):
- e01: schedules + footer counts identical port vs Apple (16505/34055/14976 ds).
- e05: schedules + counts identical (13541/32863/19132); port smaller in
  every block (-73/-294/-22 = -389 total).
- e09: Apple ds schedule 14018/33483/18035 vs port 13909/33265/18362;
  modes match per block, tok/lit counts diverge (blk2 lit 950 port vs 899
  Apple). Net +14 (blk1 -48, blk2 -57, blk3 +119).

Token sequences/schedules differ, so this is not a table-selection miss on
identical tokens (readj12 sparse/mixed pattern does not apply); it is the
e09 parse/block-split choice diverging from Apple's e09 parse on 5-symbol
iid input. No bounded gated fix is evidenced; a guess-route (e.g. e05 parse
for small alphabets) has no bed support and risks new viols where Apple
e09 beats e05 by more (here Apple e09 23141 vs Apple e05 23472). Reported
precisely; needs a parse-exactness bed lane for the e09 small-alphabet family.

## Open class B — rd20-e05 whole-stream emit schedule (+1018 @8MiB+1KB) NOT fixed

Extra-probe cell below the brief sweep floor (whole route via cls=6 applied;
still +1018 vs Apple; chunked was +1192). Evidence it is whole-stream, not MT:
slices of the same input (all <8MiB, whole-stream path) e05 deltas grow
+10 @256KiB, +67 @1MiB, +464 @4MiB; e01/e09 negative at every size.
Block parse @1MiB slice: Apple e01=e05=e09 identical streams/schedule
(22300/40624/76179/78163... ds); port e01=e09 match that schedule
(842431 vs Apple 842442); port e05 instead emits a steady ds=70000 schedule
(lit 56196/block, modes 136 vs Apple 128) totalling 842509. Root cause is
the port e05 emit/block-cut path diverging from Apple where Apple e05==e01;
not a routing or table-selection issue evidenced anywhere in this lane.
Needs an e05-schedule bed; not guess-fixed.

## Part B — decoder robustness fuzz (ASan+UBSan, 2868 cases, 0 crashes)

Harness: `fuzz_driver.c` (scratch) — exact-size src/dst mallocs (ASan
redzones), per-case `lzmesh_decoded_size` + `lzmesh_decode` at dst_cap =
original n; CASE-line-before-decode attribution, batch restart on
crash/timeout (120s/batch). Bases: 14 cells (inc/words/dense2/dense4/runs/
sparse/per7 @64KiB, alpha2/5/64, dist-2^12, words/inc/rd20 @256KiB) x
{portenc, appleenc} = 28 streams from encdump.

Cases (seed 424242, `gen_cases.py` + `cases_meta.json`):
- truncations {0,1,2,50%,99%,len-1} x28 = 168
- single-bit flips 1400 + multi-bit (2-8 flips) 700 = 2100
- garbage valid-ish headers 300 (base-header prefix + random tail;
  COMP header copy + tail; RAW tag + random ds incl 0x7FFFFFFF + tail)
- supplement: 300 flip cases re-run at dst_cap {0,1,17,4096}

Result: **completed 2568/2568 (main) + 300/300 (cap), 0 crash, 0 hang,
0 ASan/UBSan hit.** Rejects (ret=0) 1212, accepts (ret>0) 1356 — corrupt
streams decoding to wrong bytes without crashing is the documented
no-checksum behavior; per brief, acceptance alone is not a failure here.
No decoder fix made (no root cause found; `lzmesh_dec.c` untouched).

## Part C — determinism (150 MT cells)

Manifest: all Part A cells >= 8MiB (main 8388608/8388609 x8 shapes x4,
rd30-70 pinned, rd10-27 probes, pool90s, periodic) = 84 rows / 150 cells.
`det_driver` via `lzmesh_encode_ex(max_workers)`:
workers **1/2/4/8/16 byte-identical** (len+fnv64, `cmp` clean, 0 fails).

## Gates run

- Census3 full post-fix: 1143 cells, viols **1** (alpha5-e09), dualfail 0,
  fullfail 0. Pre-fix plen compare: grew 6 (all rd whole-route, still
  <= Apple), shrank 11, same 1126.
- Census2 full post-fix (adapted `run_census2_c3.py`, gen code identical
  to parent script except ROOT/TMPDIR paths; exact47 vectors): 564 cells,
  viols **0**, dual/full clean, grew 0 / shrank 0 vs tip build.
- `make test BUILDDIR=<scratch>/build_root`: **ROOT-TEST-GREEN**.
- ASan+UBSan `batch_driver` subset (8 viol cells, `--full`): clean, 0 viols.
- Detector FP scans: python replicas of both detectors over census3 +
  census2-class inputs (`scan_detectors.py`); numbers in fix sections above.

## Files changed

- `port/src/lzmesh_enc.c` only: `lzmesh_mt_run_probe` (was run_heavy;
  2/1/0 return), geometry2 cls=6 moderate-run whole route,
  `lzmesh_mt_pool_frag` gate 70% + optimistic early reject. No decoder,
  API, or test changes. Scratch harness/scripts/results under
  `.../census3/tmp-api-tmp/c3/` (`gen_census3.py`, `gen_cases.py`,
  `run_fuzz.py`, `fuzz_driver.c`, `det_driver.c`, `results/`, `inputs/`).

CENSUS3DONE cells=1143 viols=2fixed+1open(alpha5-e09) fuzzcases=2868 crashes=0 determinism=pass
