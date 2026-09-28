# P1-PROFILE hotspots — port encode+decode, RELEASE (-O2)

STYLE: caveman. numbers-first. no filler. base 136a3b2b. zero port/ edits (read-only lane).

## 0. verdict

- enc e09/e01: 84-94% inside libc getenv (uncached debug-knob checks, per input byte). removing = ~7-16x enc speedup at e09/e01 before touching any algorithm.
- enc e05: huffman block emit 34% + package-merge 22% + owned-scan 15%. no getenv (L5 skips i5 path).
- enc e00: package-merge 47% + bit-emit loop 42%. no getenv (u35 path).
- dec all levels: huffman sym decode 33-88% (bit-by-bit peek w/ div+mod per bit) + replay loop 6-46% (match_copy byte loop). input-shape decides split.
- SIMD outlook: poor almost everywhere (serial bitstreams, pointer-chasing, tiny trip counts). wins are scalar: cache env, word-at-a-time bit IO, table-driven loops.

## 1. method

- build: ship flags `cc -O2 -std=c11 -Wall -Wextra -Iinclude` (port/Makefile default). harness in-process (no stdio in window).
- tool: macOS `sample(1)`, 14s @ 1ms, 7-10.5k samples/config, 12 configs. DWARF came from a `-g -O2` twin binary (identical sources/flags/link order; `__text` +64B vs ship, same out-bytes on all corpus, speeds within noise) because ship has no line table. sample resolves file:line itself; no atos needed.
- self% = leaf samples; tot% = subtree. single-threaded, main thread only.
- noise: box shared with parallel lanes; MB/s varies run-to-run (±30%). percentages stable across 2 full runs (ship + twin agree on every headline number).

## 2. corpus (p1-bench filed nothing; chose + documented here)

- battery raw inputs (tmp/verify-aa/base-fresh/vectors, 7 files): s21 256K alphabet (e09+e05), s22 100K+255B alphabet (e01), s23 4K (e01), s24 64K+49B (e09). all roundtrip OK at every level.
- synthetic (gencorpus.py, seed-pinned): g1 sparse-256K (1% nonzero), g2 zeros-256K, g3 random-256K, g4 textlike-1M (match-rich), g5 sparse-1M (0.5%).
- profile matrix: enc {e09: s21,g4,g1; e05: s21; e01: s22-100K; e00: s24-64K} + dec {same streams}. g2/g3/g5 used for roundtrip/enc-timing only (zeros/random decode in <10us/op — nothing to sample).
- .enc streams pre-encoded with port_cli at matching level. iters sized for ~20-50s runs (sample takes middle 14s).

## 3. throughput (context, noisy box — ranges over 2 runs)

| op | input | ms/op | MB/s |
|---|---|---|---|
| enc e09 | s21 256K alphabet | 486-690 | 0.4-0.5 |
| enc e09 | g4 1M textlike | 2805-4400 | 0.2-0.4 |
| enc e09 | g1 256K sparse | 303-441 | 0.6-0.9 |
| enc e05 | s21 256K alphabet | 19.6-21.7 | 12-13 |
| enc e01 | s22 100K alphabet | 84-121 | 0.8-1.2 |
| enc e00 | s24 64K alphabet | 3.7-3.9 | 17-18 |
| dec | s21 e09/e05 256K | 2.9-3.7 | 71-92 |
| dec | g4 e09 1M | 6.0-16.4 | 64-176 |
| dec | g1 e09 sparse 256K | 0.3-0.6 | 412-860 |
| dec | s22 e01 100K | 1.1-2.6 | 38-91 |
| dec | s24 e00 64K | 0.7-0.8 | 81-92 |

## 4. TOP 10 (self% unless noted; file:line = def + hot loop)

### H1. libc getenv tree — enc e09 89-94 / e01 84 / e05 ~0 / e00 0; dec 0
- where: `__findenv_locked` + `os_unfair_lock_*` + `getenv`, called from port sites:
- sites: enc:12414 (i5_flood call, 40-50%), enc:12426 (i5_skipback call, ~50% s21), enc:11647 (i5_span call in catchup loop, 38-44% g4/g1), enc:10464+10473 (s2_mx_best, e01 33+4%), enc:12104+12389 (e01 cut gates, e01 25+23%), minor :11308-:11337 (i5_direct), :12103/:12388/:12449/:12235.
- root: uncached env one-liners inlined into per-byte path: `lzmesh_i5_tr` enc:11076 (I5_SLOT, called 2-5x/pos), `lzmesh_f2_keyed_on` enc:11236, `lzmesh_f3_storeg_on` enc:11249, `lzmesh_t4_*_on` enc:11701-11769, `lzmesh_yf_l9cut_on` enc:14688, `lzmesh_ze01_l1cut_on` enc:14730, S2DBG gates enc:10464/10473 (10473 INSIDE q-chain loop = per-link getenv). cached counterexamples exist in-tree (veb_tc enc:11179, veb_tctr enc:11189 use static-init).
- rate: ~4-8 getenv()/byte at e09 (each ~100-200ns + lock). e05/e00 clean (skip i5/s2 paths).
- vector: N/A (fix = cache-to-static like veb_tc, or delete; not a lane-P1-profile call).

### H2. lz_u6h_decode_sym — dec:1066, hot dec:1074-1086; enc 0 / dec 86-88 alphabet, 37 textlike, 33 sparse
- per-symbol table decode, called O(symbols) from substream loop dec:1178-1185.
- inner cost is `lz_u6h_peek` dec:937-949 (inlined): BIT-BY-BIT loop, 10 iters × (div+mod+shift+or) per symbol. div/mod per bit = the hotspot.
- vector: NO (serial bitpos dependency). scalar fix shape: 16b word load + shift/or (2 loads, 0 div), or cache 16b refill. ~10x cheaper per symbol.

### H3. lzmesh_pack1_solve — enc:6690, hot enc:6724-6762; enc e00 47 / e05 22 / e01 1 / e09 ~0; dec 0
- length-limited huffman (package-merge): per-level pair loop :6736-6746 + `pm_sort` :6674 + expand loop :6757-6762. trip counts: n<=256 syms × limit(<=10) levels; sorts on tiny arrays.
- vector: NO (data-dependent order, tiny n). scalar: insertion-sort already small-n; win = fewer solve calls (tryq retry loop) or counting-sort by (freq,sym).

### H4. lz_u3_replay — dec:1556, hot dec:1589 (loop) + :1702-1710 (copy); enc 0 / dec textlike 35-46, sparse 45, alphabet 6-7
- per-token dispatch loop over ss[0].n tokens. self splits: lit-copy loop :1670-1676, dist/match-len calls, `lz_u3_match_copy` dec:373-377 (byte loop `dst[w+i]=dst[w+i-d]`, overlap-legal).
- vector: PARTIAL. match_copy vectorizes iff d>=16 (else overlap chain). split: 16B-vec fast path + byte tail. token dispatch itself serial (recents/len_used/dist_used carried).
- memmove already shows 1.8% under sparse (some copies routed there).

### H5. lzmesh_u35_emit_inner — enc:8509, hot enc:8590-8592; enc e00 42; else 0; dec 0
- per-input-byte `u35_put` (enc:8499: bit loop `while(n--)`, RMW-or into lane bytes) + payload zeroing :8567-8568. gather: codes[src[i]]/lens[src[i]].
- vector: NO across bytes (bitpos serial, lane interleave i&7). scalar: buffer 32/64b accumulator per lane, flush words (kills per-bit RMW).

### H6. lzmesh_h3_huf_block — enc:15774, hot enc:15934-15966; enc e05 34 / e01 1.8 / e09 <=1; dec 0
- same bit-emit shape as H5 × 4 substreams: payload zero :15934-15935, meta emit :15940-15943, sym emit :15944-15951, suffix-bit loop :15955-15966 (per-bit RMW-or).
- vector: NO (same serial-bit reason). scalar: word accumulator per lane.

### H7. lz_u3_dist_resolve — dec:1515, hot dec:1535-1545; enc 0 / dec textlike 21 / sparse 8 / alphabet ~0
- per-new-dist: ss_byte + `lz_u3_suffix_bits` dec:1481 (bit loop like peek, sb<=31 bits) + dist math. trip count = #new-dist tokens.
- vector: NO (bit-serial). scalar: word-load bit reader shared with H2.

### H8. lzmesh_u37_owned — enc:12849, hot enc:12867-12879; enc e05 15 / e01 1.4 / e09 <=0.9; dec 0
- O(size) scan per call: run-split + 256B seen[] + fresh/maxr reduction. called per block from u37_build/emit path (tot 15% = all self).
- vector: PARTIAL. run-split is adjacent-compare (NEON cmeq on 16B lanes works); seen[] scatter is scalar. cheaper fix: fuse into an already-O(n) pass (parse/hist) or skip when block small.

### H9. lzmesh_u35_lengths — enc:8246, hot enc:8262-8263; enc e00 9 self / 58 tot (via tryq->pack1); dec 0
- self = freq histogram `freq[s[i]]++` over n bytes (gather-scatter on 256 counters) + table copies :8276-8288. tot dominated by H3 via u35_tryq :8135.
- vector: histogram PARTIAL (256-way scalar counters; NEON needs per-lane privatization, n small ~64K — marginal). real win = H3 (its child).

### H10. lzmesh_v2sm_deal — enc:14074, hot enc:14080-14092; enc e05 6.3; dec 0
- per-sym `s3_or` (enc:13409, bit loop) into 8 lane accs, nq syms. same bit-RMW shape as H5/H6.
- vector: NO. scalar: word accumulator.

## 5. below-top-10 (>2% somewhere, for the record)

- u37_parse SELF enc:11995: e01 5.6 / e05 5.3 / e09 2-2.5. hot: table inits :12073 (qlink[size] per block) + :12077 (big[1<<hb] per block); rest = walk dispatch. vector: inits are fills (memset-class); walk serial.
- g1_build enc:13179: e05 3.8 self / 26 tot (child = H3). self = hist :13190-13191 + qfloor loops.
- u6h_substream loop dec:1094: dec self 2.4-5 @ :1178-1185 (i%8 lane select + call). scalar: unroll ×8, kill modulo.
- k2_drain enc:11032: e05 2.8 (FIFO flush, calls i4_flush per queued).
- u19_want enc:3155: e05 2.7 (runs scan, O(n)).
- u27_layout enc:4307: e05 2.6 (run-tokenize while-loop, serial).
- u37_slot_best enc:10570: e05 2.6 / g4 1.5 (hash probes + u37_extend byte loop enc:10301-10307; extend vectorizes w/ 16B compare + ctz).
- u35_rank_assign enc:7920: e00 1.7 (insertion sort n<=256).
- s2_mx_best enc:10448: e01 tot 39 / self 1.7 (rest = H1 getenv; chain walk itself short).
- i5_catchup SELF enc:11625: e09 text/sparse 1.8 (rest = H1).
- u3_match_len dec:1452 + u3_decode_len dec:1385: sparse 2.7+2.9 (branchy varint; serial).
- u6h_build dec:991: sparse 3.0 (table fill :1039-1055, memset-class + scatter).
- veb_tc_skip enc:11201 / veb_nostore enc:11119: <=0.4 each (cheap predicates; veb_tc cached).
- ??? unknown: 0.7-2.5% (unresolved frames, likely dyld/kernel edge; not actionable).

## 6. level × input cross-table (self%, -g run)

enc:
| func | e09 s21 | e09 g4 | e09 g1 | e01 s22 | e05 s21 | e00 s24 |
|---|---|---|---|---|---|---|
| getenv tree (tot) | 93.6 | 89.0 | 89.4 | 84.4 | ~0 | 0 |
| u37_parse | 1.9 | 2.4 | 2.4 | 5.6 | 5.3 | — |
| h3_huf_block | 1.0 | 0.2 | — | 1.8 | 34.0 | — |
| pack1_solve | 0.6 | 0.1 | 0.3 | 1.0 | 21.8 | 47.3 |
| u37_owned | 0.5 | 0.4 | 0.9 | 1.4 | 15.3 | — |
| v2sm_deal | 0.2 | — | — | — | 6.3 | — |

dec:
| func | e09 s21 | e09 g4 | e09 g1 | e01 s22 | e00 s24 | e05 s21 |
|---|---|---|---|---|---|---|
| decode_sym | 87.8 | 37.1 | 33.2 | 85.6 | 87.7 | 88.3 |
| replay | 6.8 | 34.5 | 45.2 | 6.9 | 6.3 | 6.3 |
| dist_resolve | — | 21.4 | 7.9 | 0.3 | — | — |
| substream(loop) | 4.6 | 1.6 | 2.4 | 4.4 | 5.0 | 4.5 |

## 7. repro (worktree tmp/wt-p1-profile, branch lanes/p1-profile)

- corpus: tmp/p1-profile/corpus/ (battery vectors + gencorpus.py outputs). enc: tmp/p1-profile/enc/.
- harness: tmp/p1-profile/prof_harness.c (SCRATCH, uncommitted): `cc -O2 -std=c11 -I../../port/include -o prof_harness prof_harness.c ../../port/liblzmesh.a`
- profiles: `python3 run_profiles.py [tags...]` (launches harness, `sample pid 14 -file`). tables: `python3 parse_sample.py [tags...]`. raw: samples/*.sample (+logs), ship-run twins in samples_ship/.
- dbg/: -g -O2 twin sources+binary (line attribution only; same bytes out).

## 8. APPLIED-HINTS

- none (black-box profile; no memo/hint consumed).
