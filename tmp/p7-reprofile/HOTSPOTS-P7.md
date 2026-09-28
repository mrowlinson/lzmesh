# P7-REPROFILE hotspots — post-P6 encode+decode, RELEASE (-O2)

STYLE: caveman. numbers-first. no filler. base 4d107cc0. zero port/ edits (docs+data lane).
REPRO: harness reused from tmp/p1-profile/ (prof_harness.c verbatim); driver + samples committed here; sec9 = fresh-clone steps.

## 0. verdict

- getenv: GONE. 86-93% (P1) -> 0.0-0.1% everywhere (P2 cache). biggest single shape change.
- enc NOW: u37_parse 43-75 (e09) / 52 (e01) / 15 (e05) + i5_catchup 30-34 (e09 match-rich) + s2_mx_best 29 (e01) + pack1_solve 52 (e00) / 23 (e05).
- dec NOW: substream(inlined sym) 86-95 alphabet / replay 32-43 + match_copy 33-40 match-rich. decode_sym/pack1 H2/H4 same rank, 2-7x faster absolute.
- killed since P1: u37_owned 15.1 -> 0.0 (P4 N3), u35 bit-RMW 40 -> acc_put 9-15 (P6), dist_resolve 8-20 -> 0.0 inlined (P2 bitio).
- P8 targets (sec8): T1 sym loop, T2 parse table-inits, T3 flood/span, T4 pack1 msort, T5 s2 chain, T6 mcopy scalar tail, T7 hist loops, T8 lit-copy.

## 1. method

- build: ship flags `cc -O2 -std=c11 -Wall -Wextra -Iinclude` (port/Makefile default). harness in-process (no stdio in window).
- tool: macOS `sample(1)`, 14s @ 1ms, 7-11.5k samples/config, 12 configs x 5 twin runs + 1 ship run + 1 DWARF-lines run.
- twin = `-g -O2` (identical sources/flags/link order; `__text` size identical all 3 binaries; rt out-bytes identical all 6 cells all binaries).
- self% = leaf samples; tot% = subtree. single-threaded, main thread only. bands = median (p10-p90) over 5 twin runs (min-max at n=5); raw in samples/run{1..5}/, machine table samples/variance.tsv, driver summarize_p7.py (P1 script + P7 metrics).
- lines pass: full-DWARF twin (lib rebuilt `-g -O2` in scratch, NOT committed; `__text` identical) x 12 configs, one pass, for file:line attribution of inlined bodies (decode_sym_fast, i5_flood/span, tryq, dist_resolve all inline; function-level medians CANNOT see them). aggregator line_hotspots.py (tree-aware self per (func, line)). lines/ committed as evidence, excluded from medians.
- ship-vs-twin: agree within 4.5 pts on every headline (worst = e01 s2_mx_best ship 24.7 vs twin med 29.0, same scatter-prone config P1 flagged; dec within 2). top-10 order identical.
- iters rescaled for post-P2..P6 throughput (P1 iters would finish in <2s). target ~22-30s/config:

| tag | P1 iters | P7 iters | ship secs |
|---|---|---|---|
| enc-e09-s21 | 40 | 750 | 23.7 |
| enc-e09-g4 | 7 | 160 | 25.9 |
| enc-e09-g1 | 60 | 1200 | 16.9/26.8t1 |
| enc-e05-s21 | 950 | 2700 | 21.9 |
| enc-e01-s22 | 230 | 2100 | 24.6 |
| enc-e00-s24 | 5000 | 19000 | 25.1 |
| dec-e09-s21 | 6500 | 40000 | 24.0 |
| dec-e09-g4 | 3200 | 7000 | 27.7 |
| dec-e09-g1 | 60000 | 120000 | 39.3 |
| dec-e01-s22 | 17000 | 100000 | 27.7 |
| dec-e00-s24 | 26000 | 160000 | 25.4 |
| dec-e05-s21 | 6500 | 43000 | 26.4 |

- g1 enc bumped 950 -> 1200 after ship (16.9s too close to 14s window); twin+lines runs use 1200.
- noise: runs 1-3 quiet (loadavg 30-50), runs 4-5 + lines under loadavg 400-900 (parallel lanes). MB/s bands wide (up to 5x); percentages stable (headline bands <= ~6 pts, mostly <= ~2).

## 2. corpus (reused P1 pins verbatim, verified)

- corpus/ + enc/ = tmp/p1-profile/{corpus,enc} (12 + 7 files). NO new corpus: `mkenc.py --check` green 7/7 at 4d107cc0 (encode byte-identical P1->P7), so decode inputs are literally the same bytes. sec2 pins in tmp/p1-profile/HOTSPOTS.md apply unchanged.
- all roundtrip OK at every level (rt, ship + twin + DWARF twin).
- bench-corpus note: unchanged from P1 (profile corpus != port/bench/corpus by design).

## 3. throughput (median (p10-p90) over 5 twin runs; loaded-box context, sec1)

| op | input | ms/op P7 | MB/s P7 | ms/op P1 | speedup |
|---|---|---|---|---|---|
| enc e09 | s21 256K alphabet | 31.8 (28.9-159) | 8.2 (1.6-9.1) | 3009 | 94x |
| enc e09 | g4 1M textlike | 201 (170-677) | 5.2 (1.5-6.2) | 6750 | 34x |
| enc e09 | g1 256K sparse | 22.3 (18.9-63.1) | 11.7 (4.2-13.9) | 648 | 29x |
| enc e05 | s21 256K alphabet | 11.1 (8.1-43.6) | 23.7 (6.0-32.3) | 31.0 | 2.8x |
| enc e01 | s22 100K alphabet | 14.6 (11.8-35.6) | 6.9 (2.8-8.5) | 255 | 17x |
| enc e00 | s24 64K alphabet | 4.13 (1.50-6.09) | 15.9 (10.8-43.8) | 5.33 | 1.3x |
| dec | s21 e09 256K | 0.77 (0.61-2.16) | 339 (122-431) | 4.55 | 5.9x |
| dec | g4 e09 1M | 4.19 (3.70-11.1) | 250 (94-284) | 9.22 | 2.2x |
| dec | g1 e09 sparse 256K | 0.40 (0.21-1.42) | 661 (185-1264) | 0.52 | 1.3x |
| dec | s22 e01 100K | 0.39 (0.26-0.57) | 257 (177-390) | 2.05 | 5.3x |
| dec | s24 e00 64K | 0.19 (0.16-0.32) | 350 (207-411) | 1.31 | 7.0x |
| dec | s21 e05 256K | 1.06 (0.63-2.06) | 249 (127-419) | 4.95 | 4.7x |

- load confound: P1 box was ALSO loaded (170-290); both MB/s columns depressed, ratios roughly comparable. e00-enc 1.3x and g1-dec 1.3x bands overlap P1 (treat as ~neutral-to-small).
- enc e09 29-94x = P2 getenv-cache (was 89-93% getenv) + P5 hoist/wordload. enc e01 17x = same. dec 2-7x = P2 bitio + P3 NEON + P6 symphoist/mcopy8.

## 4. TOP 10 (5-run medians, bands in parens; self% unless noted; def line + hot loop from lines pass)

### H1. lz_u6h_substream + inlined decode_sym_fast — dec:1350, hot dec:1470-1483; dec 85.9-95.4 alphabet, 11-14 match-rich
- per-symbol: 3 byte loads + shift/or/mask (dec:1318-1319) + tab load + 4-5 branches (dec:1300-1331), inlined at call line dec:1473 (63-72% of ALL samples) + loop/cursor dec:1470 (22-25%).
- P1 H2 was decode_sym 32-88 + peek div/mod; P2 killed div, P6 hoisted caps + deleted peek. same rank, 5-7x faster absolute on alphabet.
- P8 T1. vector: NO (serial bitpos). scalar: single u32 load (check asm fuse first), cold-guard hoist, x2 unroll.

### H2. lzmesh_u37_parse — enc:12468, hot enc:12546/12550 + :12589 + :12887 + :12899; enc e09 43-75 / e01 52 / e05 15
- split (lines pass): table-init fills big[1<<hb]/head (enc:12546-12552) 9-19%; inlined i5_flood@12887 20-41% (e09); inlined i5_direct@12899 up to 16% (e09s21); inlined u37_best@12589 2-10%; cut gates@12576-12577/12862 4-8% (e01); inlined h1_store_visit@12902 3% (e01); inlined h1_catchup@13221 6% (e01).
- P1: 2.5-5.6 self (buried under 86-93% getenv). P2 exposed it; now the #1 enc function.
- P8 T2 (inits = memset-class) + T3 (flood/span/verify). vector: inits YES (fills); walk NO (serial pos/step).

### H3. lzmesh_pack1_solve — enc:6847, hot enc:6912 + :6889; enc e00 52.4 / e05 23.4 / e09s21 6.7 / e01 4.6
- per-level `pm_msort` call line enc:6912 (inlined merge body) = 44% e00 / 22% e05; initial `pm_sort` enc:6889 = 2-4%.
- P1 H3: 48.2/21.6 — same shape, same rank on e00/e05 ( untouched by P2-P6 except P2 msort rewrite).
- P8 T4. vector: NO. scalar: counting-sort by (freq,sym), or fewer solve calls (tryq retry loop).

### H4. lz_u3_replay — dec:1866, hot dec:1907 loop + :2012 + :2027 + :1938; dec g4 43.4 / g1 32.4 / alphabet 1-3
- split: inlined dist_resolve@2027 15% g4 / 4% g1 (P1 H7, now inside replay); lit-copy byte loop@2012-2013 3%; lit_run@1938 2%; match_take@2041 1.5%; token fetch/dispatch rest.
- P1 H4: 35/46 — same rank on match-rich, ~2x faster absolute.
- P8 T8. vector: NO (serial token state). scalar: memcpy-route lit-copy, word suffix reader (shared with T1).

### H5. lz_u3_match_copy — dec:573, hot dec:575-586; dec g1 40.3 / g4 33.1 / alphabet ~0
- split: scalar-tail call dec:585 = 21-28% (d<16 or n<16 matches dominate); NEON 16B loop dec:579 = 3%; bookkeeping 581/586 = 2-17%.
- P1: byte loop inside replay tot. P3 added NEON (d>=16&&n>=16) + P6 mcopy8 u64/d<8 paths — but corpus matches skew short/small-d, so scalar tail still rules.
- P8 T6. vector: PARTIAL (already taken for d>=16; remainder is overlap-chained d<8 + short n).

### H6. lzmesh_i5_catchup — enc:12072, hot enc:12094 (inlined i5_span); enc e09 g4 30.1 / g1 34.1 / s21 1.7
- catchup window scan: per-pos h2/hash + span verdicts (i5_span enc:11810, inlined), 28-33% at the call line.
- P1: 1.8 self (rest was getenv inside span gates). P2+P5 stripped gates; the scan itself remains.
- P8 T3. vector: NO (verdict chain). scalar: batch/skipback tuning, h2+h3 fuse.

### H7. lzmesh_s2_mx_best — enc:10801, hot enc:10819 chain + inlined head_eq/extend; enc e01 29.0 self == tot
- hash-chain walk (J1 uncapped): head-verify + u37_extend per link, D3-shadow early-out.
- P1: tot 50.6 / self 2.0 (getenv inside q-loop). getenv gone; the walk itself = 29%, all self.
- P8 T5. vector: NO (pointer chase). scalar: chain-cap study (correctness-gated), word head-compare, extend already NEON.

### H8. lzmesh_u35_lengths — enc:8432, hot enc:8450 + :8457; enc e00 self 24.3 / tot 82.5
- split: hist `freq[s[i]]++`@8450 6.3%; inlined u35_tryq body@8457 19.2% (q-floor loop + rank/canon/bitmap/gather around the pack1 calls, which stay outlined = H3).
- P1 H9: self 9.3 / tot 59.7. self grew (tryq inline) as emit shrank (H5 killed by P6 acc).
- P8 T7 (hist) + T4 (child pack1). vector: hist PARTIAL (256-way; privatize, n small — marginal).

### H9. lzmesh_u35_acc_put — enc:8718, hot enc:8732-8741; enc e00 14.7 / e05 9.4
- P6-W4 word accumulator: mask@8731 + flush-guard@8732-8738 + or/advance@8739-8741. per-call cost, called per code (emit loops enc:8841-8845, h3 paths).
- P1 H5/H6 were per-BIT RMW (40.0/32.5). P6 killed that; residual = per-CODE call + branchy flush check.
- below P8 cut (diminishing), unless fused into emit loops (inline + hoist flush check out of per-code path).

### H10. lzmesh_g1_build self 10.6 + lzmesh_h3_huf_block self 10.6 — enc e05 (tie)
- g1_build enc:13657: hist@13669 4.5% + gather-add `dbits+=lens[s[i]]`@13732 3.5% (+ child H3).
- h3_huf_block enc:16292: gather-add `bitc[i&7]+=lens[sp[i]]`@16386 6.6% (+ children g1/acc).
- P1 H6/H10: 32.5/6.7 with same gather shape; bit-RMW children replaced by acc_put.
- P8 T7. vector: NO (gather + i&7 interleave). scalar: unroll x8 over lanes, fuse hist into parse.

## 5. below-top-10 (>2% somewhere; 5-run medians)

- u37_slot_best enc:10921: e05 7.8 / e09 1-3. 7/5/3B hash-probe cascade + head-verify + extend (hot :10933/:10935/:10949/:10965).
- u27_layout enc:4445: e05 6.9 / e01 2.4. run-tokenize while-loop (:4477-4483 byte-run extend). serial.
- k2_drain enc:11383: e05 6.7. FIFO flush, inlined i4_flush@11389.
- u6h_build dec:1200: e01dec 8.0 / e00dec 4.4 / else 2-4. table fill: O(maxlen*nsym) scan :1248 + scatter :1260-1264. memset-class + scatter.
- u35_rank_assign enc:8106: e00 5.0 / e05 1.9. insertion sort :8132-8135, n<=256.
- match_len dec:1752: g4 4.5 / g1 3.0. escape ladder via decode_len@1766.
- decode_len dec:1685: g1 5.6 / g4 2.4. shortv-fast@1694 + escape fetches :1699/:1708.
- v2sm_deal enc:14562: e05 3.5 (P1 H10 6.7, shrank — acc_put child now).
- u37_extend enc:10627: g1 3.4 / g4 2.1. NEON dispatch@10631 (P3 N1, inlined body).
- h3_probe/h3_split/u4_dist_split: g4 3.1/3.0/2.6 (block-split analysis; part = memset fills 3.4%).
- i5_direct (outlined remainder): g4 3.3. u35_emit_inner self: e00 2.0 (was H5 40.0 — hollowed by P6).
- u37_owned: 0.0 everywhere (was H8 15.1 — P4 N3 fail-fast killed it). dist_resolve frame: 0.0 (inlined into replay@2027, still 4-15% there). getenv frame: <=0.1. decode_sym frame: 0.0 (deleted by P6, inlined fast form inside H1).

## 6. level x input cross-table (5-run medians; bands in variance.tsv)

enc:
| func | e09 s21 | e09 g4 | e09 g1 | e01 s22 | e05 s21 | e00 s24 |
|---|---|---|---|---|---|---|
| getenv tree (tot) | 0.1 | 0.0 | 0.0 | 0.1 | 0.1 | 0.0 |
| u37_parse | 75.0 | 43.2 | 43.1 | 51.8 | 15.1 | — |
| i5_catchup | 1.7 | 30.1 | 34.1 | — | — | — |
| s2_mx_best | — | — | — | 29.0 | — | — |
| pack1_solve | 6.7 | 0.8 | 1.5 | 4.6 | 23.4 | 52.4 |
| h3_huf_block | 2.8 | 1.2 | 0.0 | 2.8 | 10.6 | — |
| g1_build | 2.7 | 0.3 | 0.2 | 3.9 | 10.6 | — |
| u35_acc_put | 2.6 | 0.3 | 0.1 | 1.2 | 9.4 | 14.7 |
| u35_lengths | — | — | — | — | — | 24.3 |
| u37_slot_best | 2.5 | 3.0 | 1.1 | — | 7.8 | — |
| u27_layout | 0.9 | 0.8 | 1.4 | 2.4 | 6.9 | — |
| k2_drain | — | — | — | — | 6.7 | — |
| u35_emit_inner | — | — | — | — | — | 2.0 |

dec:
| func | e09 s21 | e09 g4 | e09 g1 | e01 s22 | e00 s24 | e05 s21 |
|---|---|---|---|---|---|---|
| substream(+sym) | 94.8 | 13.7 | 11.1 | 85.9 | 94.3 | 95.4 |
| replay | 1.2 | 43.4 | 32.4 | 3.4 | 0.8 | 1.0 |
| match_copy | 0.0 | 33.1 | 40.3 | 0.3 | 0.0 | 0.0 |
| match_len | 0.0 | 4.5 | 3.0 | 0.3 | 0.0 | 0.0 |
| decode_len | 0.0 | 2.4 | 5.6 | 0.3 | 0.0 | 0.0 |
| u6h_build | 2.2 | 2.3 | 4.2 | 8.0 | 4.4 | 2.4 |
| dist_resolve frame | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |

## 7. delta-vs-P1 (P1 medians -> P7 medians; P1 base 136a3b2b, P7 base 4d107cc0)

| what | P1 | P7 | cause |
|---|---|---|---|
| enc e09/e01 shape | getenv 86-93 | parse 43-75 + catchup 0-34 + s2 29 | P2 cache + P5 hoist exposed real work |
| enc e05 shape | huf_block 32.5 + pack1 21.6 + owned 15.1 | pack1 23.4 + parse 15.1 + huf/g1 10.6 + acc 9.4 | P4 owned->0, P6 bit-RMW->acc |
| enc e00 shape | pack1 48.2 + emit 40.0 | pack1 52.4 + lengths 24.3 + acc 14.7 | P6 acc hollowed emit_inner (40->2) |
| dec alphabet | decode_sym 85-88 + replay 6-7 | substream 86-95 + build 2-8 | sym inlined (P6), 5-7x faster |
| dec match-rich | sym 32-36 + replay 35-46 + dist 8-20 | replay 32-43 + mcopy 33-40 + sym 11-14 | dist inlined into replay, mcopy outlined+NEON |
| owned/u19 scans | 15.1 (H8) | 0.0 | P4 N3 fail-fast |
| s2_mx_best | tot 50.6 / self 2.0 | self == tot 29.0 | getenv stripped from q-loop |
| u6h_build | <=3 | 8.0 e01dec | relatively exposed as sym shrank (abs faster) |

- what dominates NOW: enc = parse-matchfinder complex (parse+flood+span+s2 = 60-80% on e09/e01) + huffman-solve/emit (pack1+lengths+acc = 75-90% on e00, 45% on e05). dec = sym loop (86-95% alphabet) + copy/replay (70-75% match-rich).
- absolute: every cell faster (1.3-94x, sec3). no hotspot got SLOWER in absolute terms; risers (parse, s2self, lengths-self, build) are relative exposures, not regressions.

## 8. P8 targets (ranked by peak% x breadth; explicit)

- T1 sym loop (dec:1470-1483, H1): 86-95% of 4/6 decodes. u32 load, cold-guard hoist, x2 unroll. exp: L0/L1/L5 dec +15-30%.
- T2 parse table-inits (enc:12544-12552, H2): 9-19% of 5/6 encodes. memset-class; elide via touched-list or call-once. exp: enc +5-15% all levels.
- T3 flood/span/verify (enc:12887/12094/12589, H2/H6): 20-41% e09. batch verdicts, h2+h3 fuse, skipback windows. exp: e09 enc +10-25%.
- T4 pack1 msort (enc:6912, H3): 23-52% e05/e00. counting-sort or fewer solves (tryq/qfloor retry). exp: e00 enc +20-40%, e05 +10-20%.
- T5 s2 chain walk (enc:10819, H7): 29% e01. cap study + word head-eq. exp: e01 enc +10-20%.
- T6 mcopy scalar tail (dec:585->dec:473-564, H5): 21-28% match-rich dec. d<8 unroll, short-n fast path, memmove threshold. exp: match-rich dec +10-20%.
- T7 hist/gather loops (enc:8450/13669/13732/16386, H8/H10): 4-19% e00/e05. fuse into parse, x8 lane unroll. exp: e00/e05 enc +5-10%.
- T8 replay lit-copy + suffix (dec:2012/2027, H4): 3-15% match-rich dec. memcpy-route, word suffix reader. exp: +3-8%.

## 9. repro (fresh clone; macOS for sample(1), anything for regen+timing)

```
git clone <repo> && cd <repo> && git checkout lanes/p7-reprofile
make -C port liblzmesh.a port_cli          # ship flags (codec read-only)
cd tmp/p1-profile && python3 mkenc.py --check   # pins must hold (encode frozen)
cd ../p7-reprofile
cc -O2 -std=c11 -Wall -Wextra -I../../port/include -o prof_harness ../p1-profile/prof_harness.c ../../port/liblzmesh.a
cc -g -O2 -std=c11 -Wall -Wextra -I../../port/include -o prof_harness_g ../p1-profile/prof_harness.c ../../port/liblzmesh.a
SAMPLE_OUT=samples/ship python3 run_p7.py   # ship matrix
PROF_BIN=./prof_harness_g SAMPLE_OUT=samples/runN python3 run_p7.py   # one twin pass
mkdir -p dbg && for s in lzmesh_dec lzmesh_enc; do cc -g -O2 -std=c11 -Wall -Wextra -I../../port/include -c -o dbg/$s.o ../../port/src/$s.c; done && ar rcs dbg/liblzmesh_g.a dbg/lzmesh_dec.o dbg/lzmesh_enc.o && cc -g -O2 -std=c11 -Wall -Wextra -I../../port/include -o dbg/prof_harness_g2 ../p1-profile/prof_harness.c dbg/liblzmesh_g.a   # DWARF twin (scratch only)
PROF_BIN=./dbg/prof_harness_g2 SAMPLE_OUT=samples/lines python3 run_p7.py   # lines pass
(cd ../p1-profile && SAMPLE_OUT=../p7-reprofile/samples/ship python3 parse_sample.py)   # tables
python3 summarize_p7.py samples/run1 ...    # variance.tsv + headline medians
python3 line_hotspots.py samples/lines      # DWARF (func,line) table (see dbg note, sec1)
```

- files: run_p7.py (P7 iters, corpus/enc via ../p1-profile), summarize_p7.py (P7 metrics), line_hotspots.py (DWARF lines); harness prof_harness.c reused from tmp/p1-profile/ (identical bytes).
- committed evidence: samples/run{1..5}/ + samples/ship/ + samples/lines/ (12 configs x 7 passes = 84 .sample + 84 .log) + samples/variance.tsv. binaries (prof_harness*, prof_harness_g.dSYM, dbg/, *.o, *.a) NOT committed (rebuilt by steps above; git-ignored).
- iters target ~22-30s runs (sample takes middle 14s); loaded boxes run longer, percentages unaffected.

## 10. provenance — repro run

- date: 2026-09-28 (5 twin passes + 1 ship pass + 1 lines pass, back-to-back, 12 configs each).
- host: Apple M1 Max, 10 cores; macOS 27.0. loadavg 30-50 (runs 1-3) then 400-900 (runs 4-5, lines; parallel lanes; see sec1 noise note).
- toolchain: Apple clang 21.0.0; CFLAGS `-O2 -std=c11 -Wall -Wextra -Iinclude` (+ `-g` twins).
- lane commit: lanes/p7-reprofile (base 4d107cc0; codec untouched — `git diff HEAD -- port/` clean).
- corpus sha256: P1 sec2 pins (regen `--check` green 7/7 at this base).
- raw: samples/run{1..5}/*.sample (60) + samples/ship/ (12) + samples/lines/ (12) + logs; parsed: samples/variance.tsv.

## 11. APPLIED-HINTS

- none (black-box profile; no memo/hint consumed).
