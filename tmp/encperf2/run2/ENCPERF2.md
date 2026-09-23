# ENCPERF2 — Apple encode performance parity (run2, independent)
- role: cleanroom-re, encperf2 (encode matters as much as decode)
- date: 2026-09-17T02:30Z (UTC)
- status: MEASURED. predictions committed before probes (PREDICTIONS.md ../, written before any probe ran).
- style: terse fragments. numbers + transcript refs on every claim.

## W0. Wall / provenance (read first)
- INPUTS CONSULTED (exhaustive): LZMESH/KICKOFF-CLEANROOM.md; docs/03-clean-room-re.md (full, windows); docs/02-format-spec.md lines 1-1001 (windows); docs/10-provenance-and-licensing.md lines 133-298 (ONE window); /usr/lib path via dlopen (resolves through dyld, no on-disk file); own synthetic inputs; files I created in run2/.
- NOT consulted: every other LZMESH doc, any third-party source, any porting-track material, any other agent output.
- PRE-EXISTING FILES: tmp/encperf2/ already held another author's work (ENCPERF2.md, ep2.c, *.py, inputs/, logs/, matrices/, out/, CLEANROOM-LOG.md) before I arrived. Listed names ONCE to avoid collision. Never opened. Nothing overwritten. All my outputs in run2/ (+ PREDICTIONS.md, encperf2.c at top level, both mine, new files).
- NO commits. NO reads outside allow-list. NO lldb used (timers sufficient; TEXT-only lldb was permitted, not needed).

## W1. Host (measured, not assumed)
- Apple M1 Max, 32GB (hw.memsize 34359738368), macOS 27.0 build 26A428. Matches 03 §1 host.
- codec: dlopen("/usr/lib/libcompression.dylib") OK. No on-disk file at that path (ls fails) → served from dyld shared cache. Single build only (see U10).
- scratch bytes (dlsym, MEASURED): E00 enc 323468; E01 enc 1372044; E05 enc 1388428 (= 03 Appendix 1388428 EXACT); E09 enc 8728460; dec 65536 all levels (= 64K doc figure). Ref: run2/encperf2.log:1-4.
- method: own C harness, provided scratch reused, CLOCK_MONOTONIC, warmup discarded, medians. Reps: 1-4K 200; 16K 100; 64K-1M 30; 4M 10; 16M 5. Roundtrip verified every cell: 96/96 OK.
- caveat: shared multi-agent box. Contention noise visible (p99 tails, med/min gaps to 2.5x in sweep3 session, ±9% cross-session). Within-run relatives robust; absolutes ±10%. See U7.

## W2. Measured encode matrix (MB/s MiB/s, median) — 96 cells
Ref: run2/encperf2_raw.csv:2-97. Rows levels, cols sizes.
### Z/zeros (enc MB/s)
| lv | 1K | 4K | 16K | 64K | 256K | 1M | 4M | 16M |
| E00 | 976.6 | 1302.1 | 1953.1 | 1524.4 | 2016.1 | 1932.4 | 1768.4 | 1812.2 |
| E01 | 488.3 | 651.0 | 1736.1 | 4166.7 | 9615.4 | 14084.5 | 15748.0 | 16359.9 |
| E05 | 488.3 | 651.0 | 1736.1 | 4166.7 | 9615.4 | 13698.6 | 14466.6 | 16276.7 |
| E09 | 488.3 | 651.0 | 744.0 | 710.2 | 2747.3 | 7092.2 | 12176.6 | 13888.9 |
### T/text-like (enc MB/s)
| lv | 1K | 4K | 16K | 64K | 256K | 1M | 4M | 16M |
| E00 | 244.1 | 558.0 | 822.4 | 880.3 | 1004.0 | 849.6 | 930.2 | 961.8 |
| E01 | 88.8 | 211.1 | 332.4 | 249.5 | 291.7 | 321.6 | 306.5 | 261.3 |
| E05 | 81.4 | 186.0 | 289.4 | 235.4 | 230.6 | 254.5 | 226.9 | 200.8 |
| E09 | 81.4 | 177.6 | 264.8 | 200.0 | 243.4 | 213.2 | 169.4 | 166.3 |
### R/random (enc MB/s)
| lv | 1K | 4K | 16K | 64K | 256K | 1M | 4M | 16M |
| E00 | 162.8 | 488.3 | 822.4 | 827.8 | 925.9 | 927.6 | 770.0 | 849.1 |
| E01 | 122.1 | 279.0 | 538.8 | 753.0 | 737.5 | 878.7 | 795.3 | 739.8 |
| E05 | 108.5 | 244.1 | 488.3 | 664.9 | 733.1 | 725.7 | 769.5 | 627.1 |
| E09 | 108.5 | 244.1 | 381.1 | 413.9 | 485.9 | 736.7 | 633.0 | 605.3 |
### H/hard-text extra (enc MB/s, sweep3)
| lv | 64K | 256K | 1M |
| E00 | 868.1 | 969.0 | 792.4 |
| E01 | 285.4 | 230.2 | 169.8 |
| E05 | 102.8 | 113.8 | 103.4 |
| E09 | 62.2 | 85.5 | 81.0 |
Ref: run2/sweep3_raw.csv:22-33. H ratios 0.60-0.69 (vs T 0.17): harder, fewer matches.

## W3. Decode matrix (MB/s) + corrected small-size E/D
- main-run decode (single-shot; 0 = timer-quantized, unreliable): csv:2-97 dec_MBps col.
- T decode saturates ~1.5-2.4GB/s by 16K: E00 streams ~2.3GB/s (no matches), E01/05/09 streams ~1.4-1.7GB/s (match replay costs). Z E01-streams (one 16MB overlap copy): 4.4-5.4GB/s. Z E00-streams (many small runs): ~30GB/s. R (raw memcpy): 21-62GB/s.
- looped decode truth (200/loop, med of 15): sweep2_raw.csv:120-129. Z: 1K 140ns (7.0GB/s), 4K 565ns (7.0GB/s), 16K 2615ns (6.0GB/s). T(E05): 1K 2900ns (337MB/s), 4K 4905ns (797MB/s), 16K 10670ns (1466MB/s). R: 1K 20ns (48GB/s!), 4K 65ns (60GB/s), 16K 370ns (42GB/s).
- corrected small E/D (= dec_ns/enc_ns): T/E05 1K 0.24 (matches single-shot 0.25 ✓). Z/E00 1K 0.14. R/E00 1K 0.0033 (encode 300x slower than memcpy-decode). R/E05 1K 0.0022. Small-R E/D predicted 0.83 → measured ~0.003. Decoder has ~zero fixed cost on raw blocks; encoder pays full parse + failed-Huffman attempt.
- E/D > 1 exists: Z/E01 16M = 3.73 (encode 16.4GB/s one memcmp vs decode 4.4GB/s overlap copy). Full per-cell E/D in csv E_D_ratio col (use looped values for 1K-16K Z/R).

## W4. Predictions scorecard (PREDICTIONS.md ../ vs measured)
- P2 magnitudes: UNDERESTIMATED Apple 2-7x on T/E05-E09 (pred E05/T/1M 62 → meas 254.5; E09 31 → 213.2). E01/T close (280 → 321.6). Z/E01+ catastrophically under (pred 310 → meas 14084.5 at 1M): missed skip-ahead power.
- P3 decode: T row VALIDATED within 6% (pred 325/781/1562 → looped 337/797/1466 at 1/4/16K). Z/R rows REJECTED 10-275x (memcpy/run paths far faster than guessed).
- P4 E/D: T cells roughly hold (E05/T/1M pred 0.11 → 0.156; E09 0.053 → 0.141). R small cells rejected (see W3). Z/E01+ >1 unpredicted.
- P5.1 linear: HOLDS. Fits n≥16K: R² ≥ 0.9978 all 12 series. Rinf: E00/T 963, E01/T 261, E05/T 200, E09/T 166, E00/R 847, E01/R 739, E05/R 627, E09/R 605, E01/Z 16530, E05/Z 16437, E09/Z 14676, E00/Z 1810 MB/s. C0: E00 ≈ +50us; E01/05/09 negative (-70..-640us) = mild superlinear droop at 16M. Ref: run2/analysis.txt:1-13.
- P5.2 no fixed-block steps: HOLDS. No >20% drop at 64K/256K/1M on any level/alpha.
- P5.3 split micro-cliffs: HOLDS (no cliff found). Dense sweeps 8-12K/28-36K/70-92K (all single block-count per window) smooth; split-crossing sweep 36-74K step 2K: 1→2 blocks between 53248 and 55296, first-raw ≈ 53-57K, timing +12% med / +14% min across the step (within noise; U7). Block-split perf cost ≈ 0. Refs: sweep2_raw.csv:2-36, sweep3_raw.csv:2-20. NOTE predicted boundaries (9.5K/31K) were wrong corpus: T/E05 first split ≈ 54K (budget in *encoded* bytes + T ratio 0.17 → more raw coverage). Mechanism consistent with S5.4.
- P5.4 hash steps: UNCONFIRMED (K8 triggered). B sweep (2^k-3/-1/+127, k=10..17, E00/E05/E09): no step at any 2^k-1 above 10-30% noise floor. Timing flat ~3.5-4.5ns/B (E09/T) past 8K. Byte-effect test (same prefix, different total n) NOT run — B sweep varied content with n, confounded. Ref: sweep2_raw.csv:37-109. Followup U1.
- P5.5 16M droop: HOLDS, upper end. 4M→16M: E09/T -1.8%?? (169.4→166.3) small; E05/T -11.5% (226.9→200.8); E01/T -14.8%; R/E05 -18.5% (769.5→627.1). Range 2-19%. Contention confound (U7).
- P5.6 latency: REJECTED 3-10x (Apple faster). C:lat 2000 reps 1K/T: E00 min 3 p50 4 p99 4 max 19us; E01 10/11/41/362; E05 11/12/64/138; E09 11/12/68/176us. Pred p50: 12/17/66/125us. Lazy rarely bites at 1K. Tails real: E01+ p99 4-6x p50 (U8/contamination? no — contention or algorithmic; U5).
- P6 hot-path: shares REVISED (see W5). Lazy far cheaper than guessed; finder verification-dominated; skip-ahead dominant.
- K1 (E00/E01 gap <10% kills F-model): NOT triggered. Gap 164% at T/1M (850 vs 322). Direction held, magnitude 3.8x predicted.
- K2 (E05 R≈T kills lazy-skip): NOT triggered (marginal). 726 vs 254 = 2.86x (pred 4x). Direction held.
- K3 (E09≈E05 kills +1-model): TRIGGERED (marginal, 19.2% at 1M: 254.5 vs 213.2; 21-34% at 4-16M). +1 search costs 15-35%, not 100%. Model magnitude wrong.
- K4 (1K ≥ 50% of 256K kills overhead-model): NOT triggered. Ratios 22-35%. Holds.
- K5 (power-of-two cliff kills no-fixed-block): NOT triggered. One +21% *increase* E09/T 64K→256K (amortization, not cliff).
- K6 (E00/R < E00/T kills raw-fallback): NOT triggered at 1M (928 > 850, +9%) BUT inverted at 16M (849 < 962, -12%). R pays failed-Huffman attempt per block (S5.5 test 4 + rollback); T pays successful Huffman. Gap ±12%, not 2.7x. P6.1 magnitude killed.
- K7 (dec Z ≤ T kills run-model): NOT triggered. 5319 vs 1671 = 3.2x (pred 4x). Holds.
- K8 (zero hash-steps kills table-model): TRIGGERED. No steps above noise. Model unconfirmed, not disproven (U1).

## W5. Hot-path attribution (REVISED, us/MB at 1M, medians)
- T/1M: E00 1177 (H+E base) | E01 3110 (+1932 F) | E05 3930 (+820 L+extraF) | E09 4690 (+760 +1search). E09/T shares: base 25%, F 41%, L 17%, P1 16%. Ref: analysis.txt:18-19.
- H/1M: E00 1262 | E01 5890 (+4628 F) | E05 9671 (+3781) | E09 12339 (+2668). E09/H: base 10%, F 38%, L 31%, P1 22%. Finder dominates when skip-ahead rare.
- R/1M: E00 1078 | E01 1138 (+60!) | E05 1378 (+240) | E09 1358 (-20). Hash-miss path ≈ free (5%). Finder cost = MATCH VERIFICATION (memcmp), not hashing: T-F 1932 vs R-F 60 = 32x.
- Z/1M: E00 518 | E01 71 (-447) | E05 73 | E09 141. Finder SAVES time: skip-ahead collapses 16M positions → ~1 memcmp (16MB in 978us = 16.4GB/s ≈ memcmp speed). Level order INVERTED on runs: E01/E05 9x faster than E00.
- Huffman share (E00): T vs R within ±12% (850 vs 928 at 1M; 962 vs 849 at 16M) → Huffman net ≈ small (failed-attempt cost on R ≈ success cost on T). P6.1 (64%) killed. REPEAT bypass helps 2x on Z (E00/Z 1810 vs E00/T 963).
- unified model: time ≈ positions_processed×(hash+verify+lazy) + symbols_emitted×Huffman + emit. Skip-ahead controls positions_processed. Everything else second-order.

## W6. Ratio facts (encode quality, observed as side data)
- E01+ on Z: ALWAYS 27 bytes, all sizes 1K-16M (csv). Single-token run. E00/Z grows 27→7021 (multi-block literals-only). 27B @16M matches S3.13 worked shape.
- R: ALWAYS n+6 bytes, all levels/sizes (single whole-input raw + FF; S5.3 step-4 collapse). csv: R rows.
- T/E05 ratio improves with n: 0.40 (1K) → 0.166 (1M) → 0.168 (16M). More context, better matches.
- E09 vs E05 size on T: -0.34%..+0.37%, sign flips (4M: +2604B E09 BIGGER; 16M: +1553B). E09 buys ~nothing on T. Ref: analysis.txt:62-70.
- E09 vs E05 on H/1M: -2.0% (631896 vs 644915). Only corpus where E09 helps.
- E01 BEATS E05 ratio on H: 1M 0.6016 vs 0.6150 (-2.2%); 262K -1.9%. Greedy > lazy on noisy text (lazy misfire, INFERRED; U9).

## W7. Port PERF MUSTs (verdicts; S=spec byte-identity MUST already, P=perf)
- PM-01 skip-ahead: CONFIRMED, #1 factor. MUST skip hashed bytes inside taken matches. Evidence: Z E01 16.5GB/s vs E00 1.8GB/s (9x); H (no skip) E01 170 vs T 322 (1.9x slower). Hash width 8B/minmatch9: keep per spec (byte-identity), no new timing evidence.
- PM-02 rep0-before-hash: PLAUSIBLE, unisolated. Keep SHOULD. Followup U4.
- PM-03 lazy take-as-is (no-match/rep): CONFIRMED direction. MUST keep fast paths (R E05-E01 only +21%; T +26%; H +64% — scales with candidate density).
- PM-04 len>39 / PM-05 backward-ext: NO timing evidence. Keep spec MUSTs (byte-identity). U3.
- PM-06 hash sizing: timing UNCONFIRMED (K8). Keep spec MUST (byte-identity S5.7.d). U1.
- PM-07 lanes/batch/zero-pad: no encoder-timing evidence (needs port A/B). Keep spec MUSTs (correctness). Unresolved perf magnitude.
- PM-08 mode-select (REPEAT/RAW bypass): CONFIRMED weak. MUST keep: E00/Z (REPEAT) 2x E00/T (Huffman) at 1M (1932 vs 850). Rollback cost visible: E00/R ≈ E00/T (±12%) despite R emitting raw — failed Huffman attempt isn't free.
- PM-09 budget block-cut: CONFIRMED neutral. Split cost ≈ 0 (E sweep). Keep spec MUST (byte-identity). First-split T/E05 ≈ 54K raw (content-driven, not 9.5K — that figure was another corpus).
- PM-10 recent[] hot: no evidence. SHOULD (judgment). Unresolved.
- PM-11 overlap copy: CONFIRMED with twist. Z E01-stream (one 16MB overlap) decodes 4.4GB/s; Z E00-stream (chunked runs) 30GB/s; R memcpy 35-60GB/s. Apple does NOT fully optimize giant overlap. Port MUST be byte-forward (correctness); SHOULD special-case dist==1 via memset (10x upside, 4.4 → ~50GB/s).
- PM-12 branch-light/fused/clz: no direct evidence. SHOULD. Unresolved.
- PM-13 scratch reuse: DOWNGRADED to SHOULD. NULL vs provided at 1M/E05: +3.0% med, +0.0% min, identical bytes (174544; determinism ✓). Ref: sweep2_raw.csv:115-117.
- PM-14 level tiers: CONFIRMED + inversion. E00 fastest on T/H/R (963/792/847 @16M/1M/16M) but 9x SLOWEST on Z (1812 vs 16360). MUST expose 0/1/5/9; MUST document inversion.
- PM-15 raw collapse: CONFIRMED. n+6 single raw always on R. MUST parse fully then collapse (byte-identity forbids early-out on identical path); size-port MAY early-out (labeled, S5.9).
- PM-16 (NEW) MUST optimize match VERIFY (wide memcmp, early exit), not hash. Evidence: R-F 60 vs T-F 1932 us/MB (32x). Hash ≈ free.
- PM-17 (NEW) SHOULD default max level E05; E09 opt-in. Evidence: E09 +16-34% time for -0.3..+0.4% size on T; -2% only on H.
- PM-18 (NEW) MUST bound tail risk: pre-touch scratch, bound chain walks. Evidence: E01+ 1K p99 4-6x p50, max 138-362us vs E00 max 19us. Root cause unresolved (U5).
- PM-19 (NEW) parity bars (M1-class, 0.75× Apple min, T unless noted): E00/T ≥700, E01/T ≥200, E05/T ≥150, E09/T ≥120, E00/R ≥600, E01/Z ≥10000 (skip-ahead!), R-decode ≥20000 (memcpy), T-decode ≥1100 MB/s. Single-build, ±10% (U7/U10).

## W8. Evidence lines (claim ← transcript)
- E1 scratch E05=1388428 ← encperf2.log:3. E09=8728460 ← :4. E00=323468 ← :1. dec=65536 all ← :1-4.
- E2 96/96 roundtrip OK ← encperf2_raw.csv roundtrip_ok col, :2-97.
- E3 Z-27B ← csv :2-5,:14-17,:26-29 (E01+ Z all sizes enc_bytes=27); 16M :87-89.
- E4 R n+6 ← csv R rows e.g. :94-97 (16777222 = 16777216+6).
- E5 inversion ← csv :86 (E00/Z/16M 1812.21) vs :87 (E01/Z 16359.92).
- E6 T tiers 1M ← csv :66 (849.62) :67 (321.60) :68 (254.45) :69 (213.22).
- E7 lazy cheap ← analysis.txt:19 (L=820us/MB T) vs pred 40-55% share; H L=3781 (sweep3 :30-32 math).
- E8 +1 search 16-34% ← csv :68-69 (1M), :80-81 (4M), :92-93 (16M) ratios.
- E9 verify-dominated ← analysis.txt:18-21 (T-F 1932 vs R-F 60).
- E10 E09≈E05 size ← analysis.txt:62-70.
- E11 E01>E05 ratio on H ← sweep3_raw.csv:30-32 (630789 vs 644915 @1M).
- E12 split≈54K, cost≈0 ← sweep3_raw.csv:11 (55296→2 blocks, firstraw 54708) vs :10 (53248→1); timing :10-11 med 189000→212000.
- E13 walk grammar holds ← sweep2 E: walk_ok=1 all (sweep2_raw.csv:2-36), rawsum==n.
- E14 no hash steps ← sweep2_raw.csv:37-109 (flat ±noise).
- E15 NULL scratch +3% ← sweep2_raw.csv:115-117.
- E16 tails ← sweep2_raw.csv:111-114 (p99/max).
- E17 looped decode ← sweep2_raw.csv:120-129.
- E18 decode overlap 4.4GB/s vs chunked 30GB/s ← csv :90-93 dec cols vs :86 (29739.78) + :89 (4740.74).
- E19 linear R²≥0.9978 ← analysis.txt:2-13.

## W9. Unresolved (U1-U11)
- U1 hash_bits timing/bytes: no step found; OF-08-style prefix test not run. Need same-prefix/different-total-n byte-compare + 200-rep timing at 8K/64K E09.
- U2 16K→64K dip (E01/T -25%, E05/T -19%, recovers by 256K): cache/table or contention? Need interleaved A/B.
- U3 lazy sub-costs (bkw-ext/len39/+2): unisolated. Need crafted-length patterns.
- U4 rep0-first: unisolated. Need period-8 vs random pair.
- U5 tail root cause (max 362us E01/1K): contention vs algorithmic (chain worst-case/page fault). Need isolated box + PC sampling.
- U6 alphabet risk: T too easy (0.17); H 3 sizes only; no real corpora (code/binaries). Bars ±30% on unseen data.
- U7 contention: cross-session ±9% (main 3.93ms vs sweep 4.29/4.16ms @1M E05/T); med/min to 2.5x in sweep3. Absolutes ±10%.
- U8 small-decode per-level: looped D:dec E05 streams only; cross-level assumed ±20% (from ≥64K spreads).
- U9 E01>E05 ratio on H: lazy-misfire INFERRED only. Needs token inspection (other role).
- U10 single Apple build (27.0 26A428 M1 Max). 03 R3.41 wants two. Bars single-build.
- U11 E09/R/1M +52% vs 256K: probable contention outlier; unconfirmed.

## W10. Files (all mine, run2/ unless noted)
- ../PREDICTIONS.md (predictions, pre-probe commit) | ../encperf2.c (main harness) | encperf2 (binary, rebuilt from source) | encperf2_raw.csv (96 cells) | encperf2.log (scratch + progress) | sweep2.c sweep2 sweep2_raw.csv sweep2.log (dense/latency/scratch/looped) | sweep3.c sweep3 sweep3_raw.csv sweep3.log (split-localize + hard-text) | analyze.py analysis.txt (fits/deltas) | ENCPERF2.md (this file)
- build: cc -O2 -o <name> <name>.c -ldl (in run2/). No deps beyond system libc + dyld.
