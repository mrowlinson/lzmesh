# PERFST1 — ST encode hot-spot hunt + optimization

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/perfst1/wt/r`, branch `lanes/perfst1` off tip `7a3c7521b`. Scratch: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/perfst1/tmp-api-tmp/` (TMPDIR there; corpus/builds/logs there; no `/tmp`, no repo `tmp/` writes).
- Diff: `port/src/lzmesh_enc.c` only (+136/−3 pre-report). No MT geometry/routing, decoder, or API changes. Byte-identity vs tip holds on every gated cell (stronger than the size/dual-decode gate requires).
- Profile method: sandbox blocks `sample`/`xctrace` (verified: `sample` rc255, xctrace kext policy error), so used counter instrumentation in scratch builds + an in-process SIGPROF sampling driver (2ms ITIMER_PROF, backtrace PCs resolved offline via nm + `atos` line attribution) on scratch copies only. Timing: in-process driver (NULL scratch per encode, determinism + roundtrip verified), ours with `LZMESH_MT_DISABLE=1` (whole-stream ST) vs Apple `compression_encode_buffer` via dlopen, ABBA-rotating.

## Corpus (defined here; names were not defined in-repo)

| cell | definition |
|---|---|
| text16 | 16MiB word-text (mkcorpus word list, seed 11) |
| dense16 | 16MiB dense small-token records (8B structured records, seed 22) |
| words64 | 64MiB word-text (seed 33) |
| inc16 | 16MiB incompressible (random bytes, seed 44) |

Sizes checked ≤ Apple on all 12 profile cells at tip (ours smaller by 22KB–183KB compressible; inc equal RAW framing +22B both).

## 1. Timing vs Apple (tip, ST whole-stream, MT off; medians of 7 ABBA reps)

Cycles/byte at nominal 3.9GHz P-core (ratio is frequency-independent; box load 13–17 during runs, same-session ABBA).

| cell | ours ms | Apple ms | ratio | ours ns/B (cyc/B) | Apple ns/B (cyc/B) | size ours vs Apple |
|---|---|---|---|---|---|---|
| text16 e01 | 134.1 | 34.3 | 3.91 | 8.0 (31.2) | 2.0 (8.0) | 5,128,725 vs 5,173,919 |
| text16 e05 | 151.3 | 50.5 | 2.99 | 9.0 (35.2) | 3.0 (11.7) | 4,969,504 vs 5,003,175 |
| text16 e09 | 221.0 | 71.4 | 3.10 | 13.2 (51.4) | 4.3 (16.6) | 4,909,819 vs 4,948,092 |
| dense16 e01 | 87.2 | 23.3 | 3.75 | 5.2 (20.3) | 1.4 (5.4) | 3,471,801 vs 3,525,721 |
| dense16 e05 | 118.4 | 29.4 | 4.02 | 7.1 (27.6) | 1.8 (6.9) | 3,364,070 vs 3,408,266 |
| dense16 e09 | 132.8 | 42.3 | 3.14 | 7.9 (30.9) | 2.5 (9.9) | 3,354,982 vs 3,406,378 |
| words64 e01 | 588.1 | 134.6 | 4.37 | 8.8 (34.2) | 2.0 (7.8) | 20,520,008 vs 20,703,291 |
| words64 e05 | 542.0 | 202.6 | 2.68 | 8.1 (31.6) | 3.0 (11.8) | 19,892,847 vs 20,024,645 |
| words64 e09 | 705.0 | 258.5 | 2.73 | 10.5 (41.1) | 3.9 (15.3) | 19,649,522 vs 19,814,846 |
| inc16 e01 | 135.9 | 13.5 | 10.06 | 8.1 (31.6) | 0.8 (3.1) | 16,777,222 = |
| inc16 e05 | 554.4 | 13.8 | 40.14 | 33.0 (128.9) | 0.8 (3.2) | 16,777,222 = |
| inc16 e09 | 297.3 | 14.5 | 20.48 | 17.7 (69.1) | 0.9 (3.5) | 16,777,222 = |

Gap ranking: inc16 (10–40×) ≫ text/dense/words (2.7–4.4×). Compressible gap is parse-loop bound (below); inc gap is repeated scan/probe work on RAW-bound output.

## 2. Profile (tip; SIGPROF leaf attribution + counters; % of encode self-time)

| cell | top leaf functions (self %) | counters |
|---|---|---|
| text16 e01 | `lzmesh_u37_build` 84.7% (unified parse inlined; line 31499 parse call), h3_multi 5.4%, p16_huf_measure 2.9% | b64ends: 1 call, 16MiB scanned; freq8: 671 calls / 4.6MB |
| text16 e05 | u37_build 80.1% (p23 online inlined), h3_multi 10.8% | b64ends: 0 calls; freq8: 568 / 4.1MB |
| text16 e09 | u37_build 65.5% + `lzmesh_u37_parse` 22.2% (inlined + outlined arms), h3_multi 6.0% | b64ends: 1 call / 16MiB; freq8: 559 / 4.0MB |
| dense16 e01/e05/e09 | u37_build 61–84%, h3_multi 7–12%, h3_split 11% (e05) | b64ends: 1 call (e01/e09), 0 (e05) |
| words64 e01/e05/e09 | u37_build 67–87%, u37_parse 22% (e09), h3_multi 5–11% | b64ends: 1 call / 64MiB (e01/e09), 0 (e05) |
| inc16 e01 | u37_build 81.6% (parse + 1 wa_tiled reparse), g1_freq8 8.4%, u35_lengths 3.6% | b64ends: 2 calls / 33.5MB; freq8: 1080 calls / 67MB (4× input) |
| inc16 e05 | `p23_parse_L5_online` 33.2%, `p23_jwin_add` 22.9% (b64ends windows), h3_split 10.8%, g1_freq8 10.0%, p23_g6_store 5.3%, p23_i4_windows 4.3% | b64ends: 1142 calls / 171MB scanned, **124MB of it exact-span repeats** (288 distinct spans); freq8: 4322 calls / 268MB (16× input) |
| inc16 e09 | u37_build 89.7% (parse ×3 incl. 2 wa_tiled rounds), g1_freq8 6.0% | b64ends: 2 calls / 33.5MB; freq8: 1490 / 92MB |

Ablations (scratch builds, medians): b64ends-off → inc e05 554→298ms, inc e01 136→95ms, text/dense ≈0. jwin_add-off → inc e05 −10% only. g6_store-off → slower (more rollback work). wa_tiled rounds counted: e01 1 reparse, e09 2, text 0 (PERFOPT8 skip fires) — not the pathology.

Top-3 hot spots: (1) parse loop in `u37_build` (inlined unified/online parse, 60–90% compressible; p23+jwin on inc-e05), (2) `lzmesh_h3_b64ends` scans (whole-buffer bcuts scan every e01/e09 encode; repeated sea/window scans on inc-e05), (3) repeated `lzmesh_g1_freq8` histograms inside redundant probes on RAW-bound blocks (inc: 4–16× input bytes histogrammed).

Rejected after measurement: NEON-first b64ends block scan (classify-16B-then-find-first-change) measured **+13…+20% slower** on inc/text — short-run data pays full 16B classification per ~4B run. Superseded by the screen below (NEON only as a no-run prover, scalar path untouched for short runs). Readj1 stays-closed list honored: no NEON match finders, tagged-row, lazy-duel, or DP cuts touched; parse insert/query policy unchanged.

Side finding (pre-existing at tip, not in diff scope): `port/bench/bench.c` segfaults on inc16-e05 with `LZMESH_MT_DISABLE=1` (scratch-buffer reuse across encodes; reproduces on unmodified tip at -O2/-O3; CLI single-shot fine; NULL-scratch driver fine). Filed here for parent; bench harness issue, not fixed in this lane.

## 3. Optimizations landed (all exact; byte-diff vs tip = 0 on every gated cell)

### OPT-1 — b64ends: exact-span memo + NEON no-run screen (`lzmesh_h3_b64ends`)

- Memo: 256-entry direct-mapped `_Thread_local` cache keyed by (gen, src, lo, hi, cap); generation flushed at `lzmesh_u37_build` entry beside `h3_memo_gen` (scope = one build, src immutable inside). Exact-span repeats (inc-e05: 854 of 1142 calls) become memcpy of ≤16 ends.
- Screen (NEON, any span ≥4080B): stock counts an end only for a run reaching 4096 (incl. back-extension at `rs==lo`). Such a run covers ≥255 consecutive aligned-to-lo all-b64 16B blocks, or backext+leading≥4096. Neither ⇒ return 0 (cached). Mask helper `lzmesh_h3_b64mask16` proven exact: unity test over all 256 byte values × 16 lane positions vs the classification table, plus b64ends equivalence vs a scalar reference on 300 randomized spans (gen flushed per trial). Loads stay inside [lo,hi) (16B gated by remaining span); scalar tail <16B unchanged.

### OPT-2 — probe verdict memo for pre-publish declines (`lzmesh_h3_multi` + traw pass)

- `h3_probe` returns sok=0 with indeterminate outs on pre-publish decline; the *decision* (RAW) is determinate and was being re-derived (freq8-heavy) in build probe → multi loop1 → loop2. Now: verdict-only zeroed `p16_mblk` entries (`ok=1, sok=0, is_comp=0, rhsz=0`, calloc) are saved (a) in `h3_multi` loop1 for loop2 adoption and (b) in the wa_tiled traw pass (`ens2 && !sk2`) for emit adoption. OOM-decline paths excluded (`verdict_known`/ensure-success gates): cap-grown re-probe shape preserved. FIX6 rewrite unreachable for verdict state (`!is_comp && !rhsz` skips it, as stock), so no interaction.

## 4. Gates (per optimization, cumulative final tree; fail → revert rule honored by construction checks below)

- (a) Census: 639 generated inputs (text/dense/inc × sizes 0…1MiB + b64/periodic/runs tiles) × e00/e01/e05/e09 = **2556 cells**, tip vs final vs live Apple (oracle_probe): **byte-diff vs tip = 0/2556**, dual-decode (both decoders on our bytes) **0 fails**, violations: tip 27 → final 27, **0 new violations, 0 cells grew** (27 are pre-existing on this synthetic census at tip; readj census battery remains the parent's full-enumeration gate). Profile cells (12) byte-identical ST and MT-default. `make test` (below) covers the shipped vectors.
- (b) Perf ABBA rotating visit design (3 visits × 5 in-process reps/side, MT off; medians):

| cell | tip ms | final ms | delta |
|---|---|---|---|
| text16 e01 | 160.5 | 138.0 | **−14.0%** |
| text16 e05 | 171.1 | 173.4 | +1.3% (noise; tip-vs-tip control on this cell: +11.3%) |
| text16 e09 | 242.5 | 213.0 | **−12.2%** |
| dense16 e01 | 121.3 | 122.9 | +1.3% (min −10.1%) |
| dense16 e05 | 143.7 | 147.1 | +2.4% (control +0.8%; b64ends calls=0, verdict path not taken on COMP blocks) |
| dense16 e09 | 130.4 | 133.1 | +2.1% (min +7.5%) |
| inc16 e01 | 155.1 | 89.3 | **−42.4%** |
| inc16 e05 | 663.4 | 289.7 | **−56.3%** |
| inc16 e09 | 309.6 | 310.6 | +0.3% median (min −19.9%; earlier paired-single runs −15…−20%; tip itself swings 310–431ms across sessions) |
| words64 e01 | 676.4 | 578.1 | **−14.5%** |
| words64 e05 | 690.7 | 672.3 | −2.7% |
| words64 e09 | 1005.4 | 850.1 | **−15.5%** |

Box load 13–17/18 CPUs during perf runs; tip-vs-tip control (text16-e05 +11.3%, dense16-e05 +0.8% medians) sets the noise floor — non-target cells are within control noise, target cells separate by multiples of it. Verdict: PASS with noise disclosed (same caveat class as perfRAM9's e01/e09 ABBA).
- (c) `make test` ROOT-TEST-GREEN (api_contract, roundtrip 152, port unit incl. zrun_edge_table 31 pass, CLI smoke; BUILDDIR in scratch). ASan+UBSan clean: 15 enc/dec roundtrips (inc16/text16/census spots × e01/e05/e09, MT off) + MT-default text16-e05, 0 sanitizer reports. Scalar build (`-DLZMESH_SCALAR=1`) compiles warning-free, inc16-e05 byte-identical.
- (d) Parse-affecting? **No** — all three mechanisms are exact (memo/screen/verdict); byte-diff vs tip = 0/2556 census + 12/12 profile cells, so no size/diff-rate tradeoff to report.

## 5. Remaining gap (not landed; for parent sequencing)

- Parse loop proper (60–90% compressible, inlined in `u37_build`): insert/query hash work is already 4/8-unrolled with hoisted gates; no exact mechanism found this lane beyond the scan/probe repeats above. Parse-affecting insert-skip policies were not attempted (census risk vs readj1 closed avenues).
- inc16 remains 7–20× Apple (final ≈90ms e01 / 290ms e05 / 311ms e09 vs Apple ≈14ms): p23 online per-position query+insert+snapshot machinery on RAW-bound data. A proven-RAW early-out would need an exactness argument at probe level (future lane; cf. perfRAM8 segmented-toks running in parallel on the same file — this diff is localized to b64ends + probe memo + one gen++ line to ease merge sequencing).

PERFST1DONE profile=parse-loop(inlined-u37_build,60-90%)+b64ends-scans(inc-e05-171MB-124MB-repeats)+freq8-probe-repeats(inc-268MB) opts=landed:3(b64ends-memo+NEON-screen,probe-verdict-memo-loop1loop2+buildtraw)/skipped:1(NEON-first-scan-reverted-measured-slower) stWin=inc16-e05=-56.3% census=2556cells-0bytediff-0newviol(27pre-existing)-dualfail0
