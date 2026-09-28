# P1-PROFILE hotspots — port encode+decode, RELEASE (-O2)

STYLE: caveman. numbers-first. no filler. base 136a3b2b. zero port/ edits (read-only lane).
REPRO (lanes/p1-repro): harness + corpus + enc + samples committed under tmp/p1-profile/. sec7 = fresh-clone steps.

## 0. verdict

- enc e09/e01: 86-93% inside libc getenv (5-run medians; filed 84-94 CONFIRMED, e01 median corrects 84.4 -> 86.5).
- enc e05: huffman block emit 32.5 + package-merge 21.6 + owned-scan 15.1 (filed 34/22/15 CONFIRMED).
- enc e00: package-merge 48.2 + bit-emit loop 40.0 (filed 47/42 CONFIRMED).
- dec all levels: huffman sym decode 32-88 + replay loop 6-46 (filed ranges CONFIRMED; e00 replay band wide 5-17, median 6.5).
- CORRECTION: s2_mx_best tot at e01 38.7 -> 50.6 (lock-wait inflation under load; self 1.7 -> 2.0). top-10 membership + order unchanged.
- e01 cross-lane gap EXPLAINED (sec8): corpus ~4-7x + units 1.0486x + load scatter. no methodology error.
- SIMD outlook: poor almost everywhere (serial bitstreams, pointer-chasing, tiny trip counts). wins are scalar: cache env, word-at-a-time bit IO, table-driven loops.

## 1. method

- build: ship flags `cc -O2 -std=c11 -Wall -Wextra -Iinclude` (port/Makefile default). harness in-process (no stdio in window).
- tool: macOS `sample(1)`, 14s @ 1ms, 7-11.7k samples/config, 12 configs x 5 twin runs + 1 ship run. twin = `-g -O2` (identical sources/flags/link order; `__text` byte-identical size this box; rt out-bytes identical all 6 cells both binaries).
- self% = leaf samples; tot% = subtree. single-threaded, main thread only. bands = median (p10-p90) over 5 twin runs (p10-p90 = min-max at n=5); raw in samples/run{1..5}/, machine table samples/variance.tsv, driver summarize.py.
- ship-vs-twin: agree within 4 pts on every headline (dec within 1.5; worst = e05 h3_huf_block ship 28.6 vs twin med 32.5). top-10 order identical.
- noise: box heavily loaded (loadavg 170-290, 10 cores, parallel lanes). MB/s depressed 2-4x vs filed run (getenv lock amplifies contention); percentages stable (all headline bands <= ~3 pts wide except dec-e00 sym/replay tradeoff, one run spiked).

## 2. corpus (pinned, committed, regenerable)

- battery raw inputs (7 files, via mkvectors.py from port/tests/battery/battery.py full-tier cells; byte-identical to base-fresh vectors): s21 256K alphabet (e09+e05; the pair is byte-identical, suffix = filing level), s22 100K+255B alphabet (e01), s23 4K (e01), s24 64K+49B (e09).
- synthetic (gencorpus.py, seed-pinned): g1 sparse-256K (1% nonzero), g2 zeros-256K, g3 random-256K, g4 textlike-1M (match-rich), g5 sparse-1M (0.5%).
- profile matrix: enc {e09: s21,g4,g1; e05: s21; e01: s22-100K; e00: s24-64K} + dec {same streams}. g2/g3/g5 used for roundtrip/enc-timing only (zeros/random decode in <10us/op — nothing to sample).
- .enc streams via mkenc.py (port_cli at matching level, roundtrip + determinism verified per stream). note: s21 e05/e09 enc byte-identical (same input -> same bytes both levels).
- bench-corpus coverage: port/bench/corpus/ covers ZERO matrix cells (different gens/sizes; matrix = alphabet vectors + g1/g4). reused only for xrecon (sec8). profile corpus = 12 new files, committed + sha-pinned, drift-checked (mkvectors/gencorpus/mkenc --check).
- all roundtrip OK at every level (prof_harness rt, ship + twin).

sha256 pins (verify: `python3 {mkvectors,gencorpus,mkenc}.py --check`):

| file | bytes | sha256 |
|---|---|---|
| corpus/g1-sparse-256k.bin | 262144 | fd736156be955fb2a03937e9e9908b8caf0a1bf47bf3f0c9f8155cb184c45638 |
| corpus/g2-zeros-256k.bin | 262144 | 8a39d2abd3999ab73c34db2476849cddf303ce389b35826850f9a700589b4a90 |
| corpus/g3-random-256k.bin | 262144 | aca6fd5df954c25875bb112ebf82010a96506c6be4976cfee3ff46addb5f140f |
| corpus/g4-textlike-1m.bin | 1048576 | fa6dd141101a7aa0ca25a49e0a84eef1f6a57649f16895e7ccd41ad197db0f20 |
| corpus/g5-sparse-1m.bin | 1048576 | f3165ba592c33b609f0a0ca9715864113a28e52cfc63c7136a5e433545b44431 |
| corpus/s21-n262144-alphabet-0xe05.bin | 262144 | 27bf2d0d01fc65388a3aaff5e9a6ea8fbc9d491ba9281408a72257833ebeeb56 |
| corpus/s21-n262144-alphabet-0xe09.bin | 262144 | 27bf2d0d01fc65388a3aaff5e9a6ea8fbc9d491ba9281408a72257833ebeeb56 |
| corpus/s22-n100000-alphabet-0xe01.bin | 100000 | d5cf149b5d500de7b17dd012a57ed185446669d3c0d408764c5850976d1cb362 |
| corpus/s22-n255-alphabet-0xe01.bin | 255 | 417f1d1c6a068f0af2615ec66dc474c4d2661cd36bfcdd40bb98e8395db74e30 |
| corpus/s23-n4097-alphabet-0xe01.bin | 4097 | 34abc6342bbeefcb3e91616c1c28a122aecc1db40989c36bd224b9b900becbbe |
| corpus/s24-n49-alphabet-0xe09.bin | 49 | af59048fe6cb01ece53ff0f676ed984da171dfc1c4f5121e3bcbd5659ed30d84 |
| corpus/s24-n65536-alphabet-0xe09.bin | 65536 | 92859d0440353c3fd74e79f79854834c40e5074362b0354be4648bd517fcf0cf |
| enc/g1-256k.e09 | 9204 | 1bc31191b1c863039668befa3621d4ca5a41d0819639fd8a4c1b0d83c8460e4e |
| enc/g3-256k.e09 | 262150 | d21721ccceec4963bbcf1799d928760505f1e9c5631fef86740b5fbbd4f3565a |
| enc/g4-1m.e09 | 216553 | babbb645ee497391042a6a23d134bf43f056f1529065bc0766a6dc9f2cf077e5 |
| enc/s21-256k.e05 | 234032 | 84f01ef2d66f6e8d0dfee4c816eb77648d09bc1c9d567f92ee73d6471559770a |
| enc/s21-256k.e09 | 234032 | 84f01ef2d66f6e8d0dfee4c816eb77648d09bc1c9d567f92ee73d6471559770a |
| enc/s22-100k.e01 | 50572 | 468219b8a4f8bd3d0bd69069e7bdcebcb197d5c77383645b9234b082f73c5a0e |
| enc/s24-64k.e00 | 58568 | e61ffba34916ed71704ddf5acb975b077e6c17717883ba411dd8dc0b154d92e9 |

## 3. throughput (context — loaded box; median (p10-p90) over 5 twin runs)

| op | input | ms/op | MB/s |
|---|---|---|---|
| enc e09 | s21 256K alphabet | 3009 (1019-4620) | 0.1 (0.1-0.3) |
| enc e09 | g4 1M textlike | 6750 (3781-14353) | 0.2 (0.1-0.3) |
| enc e09 | g1 256K sparse | 648 (406-940) | 0.4 (0.3-0.6) |
| enc e05 | s21 256K alphabet | 31.0 (21.7-41.1) | 8.5 (6.4-12.1) |
| enc e01 | s22 100K alphabet | 255 (129-350) | 0.4 (0.3-0.8) |
| enc e00 | s24 64K alphabet | 5.33 (4.16-23.1) | 12.3 (2.8-15.8) |
| dec | s21 e09 256K | 4.55 (3.51-6.15) | 58 (43-75) |
| dec | g4 e09 1M | 9.22 (7.23-21.7) | 114 (48-145) |
| dec | g1 e09 sparse 256K | 0.52 (0.34-0.92) | 508 (286-762) |
| dec | s22 e01 100K | 2.05 (1.29-5.47) | 49 (18-78) |
| dec | s24 e00 64K | 1.31 (0.80-2.72) | 50 (24-82) |
| dec | s21 e05 256K | 4.95 (3.13-21.8) | 53 (12-84) |

filed run was 2-4x faster (quieter box). MB/s here = lower bounds under contention, not codec regressions (same commit, codec untouched; dec shape-split identical).

## 4. TOP 10 (5-run medians, bands in parens; filed values after =>; self% unless noted; file:line = def + hot loop)

### H1. libc getenv tree — e09 89-93 / e01 86.5 / e05 ~0 / e00 0; dec 0. CONFIRMED (e01 84.4 => 86.5)
- where: `__findenv_locked` + `os_unfair_lock_*` + `getenv`, called from port sites:
- sites: enc:12414 (i5_flood call, 40-50%), enc:12426 (i5_skipback call, ~50% s21), enc:11647 (i5_span call in catchup loop, 38-44% g4/g1), enc:10464+10473 (s2_mx_best, e01 33+4%), enc:12104+12389 (e01 cut gates, e01 25+23%), minor :11308-:11337 (i5_direct), :12103/:12388/:12449/:12235.
- root: uncached env one-liners inlined into per-byte path: `lzmesh_i5_tr` enc:11076 (I5_SLOT, called 2-5x/pos), `lzmesh_f2_keyed_on` enc:11236, `lzmesh_f3_storeg_on` enc:11249, `lzmesh_t4_*_on` enc:11701-11769, `lzmesh_yf_l9cut_on` enc:14688, `lzmesh_ze01_l1cut_on` enc:14730, S2DBG gates enc:10464/10473 (10473 INSIDE q-chain loop = per-link getenv). cached counterexamples exist in-tree (veb_tc enc:11179, veb_tctr enc:11189 use static-init).
- rate: ~4-8 getenv()/byte at e09 (each ~100-200ns + lock). e05/e00 clean (skip i5/s2 paths).
- vector: N/A (fix = cache-to-static like veb_tc, or delete; not a lane-P1-profile call).

### H2. lz_u6h_decode_sym — dec:1066, hot dec:1074-1086; enc 0 / dec 86-88 alphabet, 36 textlike, 32 sparse. CONFIRMED
- per-symbol table decode, called O(symbols) from substream loop dec:1178-1185.
- inner cost is `lz_u6h_peek` dec:937-949 (inlined): BIT-BY-BIT loop, 10 iters x (div+mod+shift+or) per symbol. div/mod per bit = the hotspot.
- vector: NO (serial bitpos dependency). scalar fix shape: 16b word load + shift/or (2 loads, 0 div), or cache 16b refill. ~10x cheaper per symbol.

### H3. lzmesh_pack1_solve — enc:6690, hot enc:6724-6762; enc e00 48.2 / e05 21.6 / e01 0.8 / e09 ~0; dec 0. CONFIRMED
- length-limited huffman (package-merge): per-level pair loop :6736-6746 + `pm_sort` :6674 + expand loop :6757-6762. trip counts: n<=256 syms x limit(<=10) levels; sorts on tiny arrays.
- vector: NO (data-dependent order, tiny n). scalar: insertion-sort already small-n; win = fewer solve calls (tryq retry loop) or counting-sort by (freq,sym).

### H4. lz_u3_replay — dec:1556, hot dec:1589 (loop) + :1702-1710 (copy); enc 0 / dec textlike 35, sparse 46, alphabet 6-7. CONFIRMED
- per-token dispatch loop over ss[0].n tokens. self splits: lit-copy loop :1670-1676, dist/match-len calls, `lz_u3_match_copy` dec:373-377 (byte loop `dst[w+i]=dst[w+i-d]`, overlap-legal).
- vector: PARTIAL. match_copy vectorizes iff d>=16 (else overlap chain). split: 16B-vec fast path + byte tail. token dispatch itself serial (recents/len_used/dist_used carried).
- memmove already shows 1.8% under sparse (some copies routed there).

### H5. lzmesh_u35_emit_inner — enc:8509, hot enc:8590-8592; enc e00 40.0; else 0; dec 0. CONFIRMED (42 => 40.0)
- per-input-byte `u35_put` (enc:8499: bit loop `while(n--)`, RMW-or into lane bytes) + payload zeroing :8567-8568. gather: codes[src[i]]/lens[src[i]].
- vector: NO across bytes (bitpos serial, lane interleave i&7). scalar: buffer 32/64b accumulator per lane, flush words (kills per-bit RMW).

### H6. lzmesh_h3_huf_block — enc:15774, hot enc:15934-15966; enc e05 32.5 / e01 1.3 / e09 <=1; dec 0. CONFIRMED (34.0 => 32.5)
- same bit-emit shape as H5 x 4 substreams: payload zero :15934-15935, meta emit :15940-15943, sym emit :15944-15951, suffix-bit loop :15955-15966 (per-bit RMW-or).
- vector: NO (same serial-bit reason). scalar: word accumulator per lane.

### H7. lz_u3_dist_resolve — dec:1515, hot dec:1535-1545; enc 0 / dec textlike 19.9 / sparse 7.7 / alphabet ~0. CONFIRMED (21.4 => 19.9)
- per-new-dist: ss_byte + `lz_u3_suffix_bits` dec:1481 (bit loop like peek, sb<=31 bits) + dist math. trip count = #new-dist tokens.
- vector: NO (bit-serial). scalar: word-load bit reader shared with H2.

### H8. lzmesh_u37_owned — enc:12849, hot enc:12867-12879; enc e05 15.1 / e01 1.1 / e09 <=0.7; dec 0. CONFIRMED
- O(size) scan per call: run-split + 256B seen[] + fresh/maxr reduction. called per block from u37_build/emit path (tot 15% = all self).
- vector: PARTIAL. run-split is adjacent-compare (NEON cmeq on 16B lanes works); seen[] scatter is scalar. cheaper fix: fuse into an already-O(n) pass (parse/hist) or skip when block small.

### H9. lzmesh_u35_lengths — enc:8246, hot enc:8262-8263; enc e00 9.3 self / 59.7 tot (via tryq->pack1); dec 0. CONFIRMED
- self = freq histogram `freq[s[i]]++` over n bytes (gather-scatter on 256 counters) + table copies :8276-8288. tot dominated by H3 via u35_tryq :8135.
- vector: histogram PARTIAL (256-way scalar counters; NEON needs per-lane privatization, n small ~64K — marginal). real win = H3 (its child).

### H10. lzmesh_v2sm_deal — enc:14074, hot enc:14080-14092; enc e05 6.7; dec 0. CONFIRMED (6.3 => 6.7)
- per-sym `s3_or` (enc:13409, bit loop) into 8 lane accs, nq syms. same bit-RMW shape as H5/H6.
- vector: NO. scalar: word accumulator.

## 5. below-top-10 (>2% somewhere, for the record; 5-run medians)

- u37_parse SELF enc:11995: e01 5.0 / e05 5.6 / e09 2.5-3.2. hot: table inits :12073 (qlink[size] per block) + :12077 (big[1<<hb] per block); rest = walk dispatch. vector: inits are fills (memset-class); walk serial.
- g1_build enc:13179: e05 3.9 self / 26 tot (child = H3). self = hist :13190-13191 + qfloor loops.
- u6h_substream loop dec:1094: dec self 2.0-4.7 @ :1178-1185 (i%8 lane select + call). scalar: unroll x8, kill modulo.
- k2_drain enc:11032: e05 2.8 (FIFO flush, calls i4_flush per queued).
- u19_want enc:3155: e05 2.7 (runs scan, O(n)).
- u27_layout enc:4307: e05 2.6 (run-tokenize while-loop, serial).
- u37_slot_best enc:10570: e05 2.6 / g4 1.5 (hash probes + u37_extend byte loop enc:10301-10307; extend vectorizes w/ 16B compare + ctz).
- u35_rank_assign enc:7920: e00 1.7 (insertion sort n<=256).
- s2_mx_best enc:10448: e01 tot 50.6 (43.0-54.1) / self 2.0 (filed tot 39 — CORRECTED, lock-wait inflation under load; rest = H1 getenv; chain walk itself short).
- i5_catchup SELF enc:11625: e09 text/sparse 1.8 (rest = H1).
- u3_match_len dec:1452 + u3_decode_len dec:1385: sparse 2.7+2.9 (branchy varint; serial).
- u6h_build dec:991: sparse 3.0 (table fill :1039-1055, memset-class + scatter).
- veb_tc_skip enc:11201 / veb_nostore enc:11119: <=0.4 each (cheap predicates; veb_tc cached).
- ??? unknown: 0.7-2.5% (unresolved frames, likely dyld/kernel edge; not actionable).

## 6. level x input cross-table (5-run medians; bands in variance.tsv)

enc:
| func | e09 s21 | e09 g4 | e09 g1 | e01 s22 | e05 s21 | e00 s24 |
|---|---|---|---|---|---|---|
| getenv tree (tot) | 93.0 | 89.0 | 89.8 | 86.5 | 0.2 | 0.0 |
| u37_parse | 3.0 | 3.2 | 2.5 | 5.0 | 5.6 | — |
| h3_huf_block | 0.9 | 0.1 | 0.0 | 1.3 | 32.5 | — |
| pack1_solve | 0.4 | 0.0 | 0.2 | 0.8 | 21.6 | 48.2 |
| u37_owned | 0.3 | 0.3 | 0.7 | 1.1 | 15.1 | — |
| v2sm_deal | 0.1 | — | — | — | 6.7 | — |
| u35_emit_inner | — | — | — | — | — | 40.0 |

dec:
| func | e09 s21 | e09 g4 | e09 g1 | e01 s22 | e00 s24 | e05 s21 |
|---|---|---|---|---|---|---|
| decode_sym | 88.4 | 36.0 | 32.4 | 85.5 | 87.4 | 88.3 |
| replay | 6.1 | 35.2 | 45.8 | 6.9 | 6.5 | 6.3 |
| dist_resolve | 0.0 | 19.9 | 7.7 | 0.2 | 0.0 | 0.0 |
| substream(loop) | 4.2 | 2.0 | 2.2 | 4.7 | 4.3 | 4.4 |

## 7. repro (fresh clone; macOS for sample(1), anything for regen+timing)

```
git clone <repo> && cd <repo> && git checkout lanes/p1-repro
make -C port liblzmesh.a port_cli          # ship flags (codec read-only)
cd tmp/p1-profile
python3 mkvectors.py && python3 gencorpus.py && python3 mkenc.py   # regen corpus + enc
python3 mkvectors.py --check && python3 gencorpus.py --check && python3 mkenc.py --check  # drift gates
sh build_twin.sh                           # prof_harness + prof_harness_g, rt-equiv check
python3 run_profiles.py [tags...]          # ship matrix -> samples/ (14s sample/config)
PROF_BIN=./prof_harness_g SAMPLE_OUT=samples/runN python3 run_profiles.py  # one twin pass
python3 parse_sample.py [tags...]          # tables ( honors SAMPLE_OUT )
python3 summarize.py samples/run1 ...      # variance.tsv + headline medians (p10-p90)
PROF_EXTRA=1 PROF_BIN=./prof_harness_g SAMPLE_OUT=samples/xrecon python3 run_profiles.py xrecon-enc-e01-text256k  # sec8 mechanism
```

- files: prof_harness.c (in-process driver), run_profiles.py (12-config matrix, SAMPLE_OUT/PROF_BIN-aware), parse_sample.py (sample(1) -> self/tot tables), summarize.py (multi-run medians), mkvectors.py (battery cells -> corpus/), gencorpus.py (synthetic -> corpus/), mkenc.py (port_cli -> enc/), build_twin.sh (-g twin + equiv check).
- committed evidence: corpus/ (12) + enc/ (7) + samples/run{1..5}/ + samples/ship/ + samples/xrecon/ + samples/variance.tsv. binaries (*.o, *.a, prof_harness*, port_cli) NOT committed (rebuilt by steps above).
- iters sized for ~20-50s runs on a quiet box (sample takes middle 14s); loaded boxes run longer, percentages unaffected.

## 8. e01 reconciliation (bench ~3.7 vs profile 0.8-1.2) — EXPLAINED, no methodology error

- gap as filed: bench text-256k L1 3.77 MiB/s (= 3.95 MB/s) vs profile s22 e01 0.8-1.2 MB/s => 3.3-4.9x.
- units: MiB/s vs MB/s = x1.0486 exact (4.86% of the gap).
- corpus (dominant): same binary + level, back-to-back on this box —
  bench harness: s22 0.19-0.27 MiB/s vs text-256k 0.88-1.16 (3.3-6x) vs mixed-128k 0.88-3.08;
  prof_harness: s22 0.4 MB/s (280ms/op) vs text-256k 2.8 MB/s (93ms/op) = 7x.
  corpus effect 3-7x spans the filed 3.3-4.9x gap under varying load. sizes differ too (s22 100000->50572 @e01; text 262144->82232 @L1).
- mechanism: text-256k @e01 spends 66.6% in getenv tot (samples/xrecon/) vs s22 86.5% — alphabet input drives more s2/getenv work per byte (s2_mx_best tot ~38 both; the delta is getenv outside s2: cut gates + per-byte knobs).
- residual scatter = host load (loadavg 170-290 during repro; getenv lock amplifies contention; MB/s depressed 2-4x box-wide, both harnesses).
- verdict: corpus x units x load fully explain the gap. apples-to-apples runs agree (same input + same harness + same minute = same number).

## 9. provenance — repro run

- date: 2026-09-28 (5 twin passes + 1 ship pass back-to-back, 12 configs each).
- host: Apple M1 Max, 10 cores; macOS 27.0. loadavg 170-292 during runs (parallel lanes; see sec1 noise note).
- toolchain: Apple clang 21.0.0; CFLAGS `-O2 -std=c11 -Wall -Wextra -Iinclude` (+ `-g` twin).
- lane commit: lanes/p1-repro (base 94cf880c; codec untouched — `git diff HEAD -- port/` clean).
- corpus sha256: sec2 pins (regen + `--check` green for all three generators).
- raw: samples/run{1..5}/*.sample (60) + samples/ship/ (12) + logs; parsed: samples/variance.tsv.

## 10. APPLIED-HINTS

- none (black-box profile; no memo/hint consumed).
