# READJ6 — MICRO Huffman-tie violations: extended keep-best emit (qfloor candidates + per-stream exact-fo search)

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/readj6/wt/r`, branch `lanes/readj6` off tip `b8b6d7cda` (readj3 merge). Scratch: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/readj6/tmp-api-tmp/` (TMPDIR there; no `/tmp`, no repo `tmp/` writes).
- Gates: size ≤ Apple per file every cell + extraction identical under BOTH decoders. Byte-identity NOT required.
- Scope honored: emit twins only (`p16_huf_measure` + `lzmesh_g1_emit` in `port/src/lzmesh_enc.c`). No parse/token, MT driver, MX, decoder, or API changes.

## Result (numbers first)

- MICRO whole-stream e05/e09 violations: **68 → 3** (65 fixed, listed below).
- Full census viols: **226 → 161** (3139 cells; fixed 65, new viols **0**).
- Cells grew vs tip: **0** (excl. rw04, whose input file changed since the tip census — see Notes). 925 cells shrink.
- Dual-decode (port-dec + Apple-dec of port bytes == input): **3139/3139**. `--full` groups Apple-bytes dual: 0 fails.
- Perf ABBA (rotating, 7 rounds × reps=7 medians, load ~24/18cpu): worst cell **+1.58%**, all cells within the −2%…+2% guardrail. Table below.
- `make test` green: api_contract 41 pass, roundtrip 152 pass, CLI smoke 10/10 (`ROOT-TEST-GREEN`). ASan+UBSan clean on micro68.
- Remaining 3 MICRO cells are parse-divergent (token streams differ from Apple), not Huffman — diagnosed below, not fixed here per brief.
- Byte-diff record: 68/68 micro cells byte-differ vs tip (all shrink-or-equal; grew=0). Census-wide byte-diff not sampled (not required).

## Mechanism found (table-decode study)

Readj3 left 68 whole-stream e05/e09 cells where block cuts/counts/modes and decoded symbol streams match Apple but `fo` differs by lane padding / code-length assignment. Decoded-table comparison (patched decoder dump of Apple vs port bytes, 14 stubborn cells, 76 HUF streams with identical symbol streams) split the remainder into two sub-mechanisms:

1. **Length-multiset mismatch (31/76 streams).** For streams with ≤64 live symbols our `lzmesh_g1_solve` takes the PERFRATIO3 shortcut (`lzmesh_pr3_exact10`: unconstrained two-queue Huffman / PM@10 on raw freqs, unsym≤64 gate), producing e.g. tok-stream multisets `{1,2,5,6×12,7×3,8×2}`. Apple's multiset is the balanced `{1,2,6×14,7×4}`. Systematic solver test against Apple multisets (python, exact freqs): q-floor loop (`qq=(n>>w23)+1`, lift freqs, two-queue leaf-first Huffman `lzmesh_s3_huff`, double `qq` while max depth > `w23(unsym,10)`) matches Apple on **76/76** streams; PM@10+poolidx-tie q-floor also 76/76; raw PM@10 without q-floor only 29/76. I.e. Apple runs the stock q-floor arm that our pr3 shortcut bypasses for unsym≤64 (for unsym>64 we already matched).
2. **Assignment mismatch (multiset equal).** Readj3's twin pick is block-global (all streams DESC or all ASC). Apple deals per stream; several streams want the opposite tie order from their block-mates (e.g. s33 len stream: ours ASC-chosen, Apple DESC, equal-freq swaps only).

Both are covered by adding candidates and scoring exact `fo` (below) — no need to clone Apple's solver exactly, since stock candidates are always in the pool.

## Fix shipped (WT diff: `port/src/lzmesh_enc.c` only)

Per HUF substream in both emit twins, candidate tables scored by exact `fo`, smallest kept:

- `lzmesh_g1_finish` extracted verbatim from `lzmesh_g1_solve` tail (canon/meta/bits from dealt lens).
- `lzmesh_g1_qfloor_lens`: stock-arm q-floor multiset (s3 two-queue on qq-lifted freqs, `w23` bound, qq-doubling) — the oracle-matched multiset generator.
- `lzmesh_g1_mkcand`: fresh table from a multiset (rank deal asc/desc + finish).
- `lzmesh_g1_freq8`: per-lane mod-8 class histogram; candidate lane bits = `Σ cnt8[k][sym]·lens[sym]` in O(8·256) (identical sums to the old fused pass; verified fo recompute 0 mismatches on 192 dumped blocks).
- `lzmesh_r6_lanevec` / `lzmesh_r6_fo_part`: exact per-lane contribution (65b header + meta vals + data) and exact payload+index size.
- Candidate pool per stream (deduped by lens): stock-desc (cand0), stock-asc flip, qfloor-desc, qfloor-asc (qfloor pair only when unsym≤64, i.e. where pr3 could have served cand0; dedupe makes it a no-op when stock arm already ran).
- Selection: start from min(all-desc, all-asc) exact fo; exhaustive combo search when ≤2 HUF streams, else 3-pass coordinate descent over streams. Only strictly smaller fo replaces. **Block fo never grows vs stock-desc, and never vs the readj3 tip pick (global desc/asc), by construction.** Fail-closed (`return 0` → caller RAW path) if selection accounting disagrees.
- Determinism: selection is a pure function of block stream contents (no RNG, no globals) — identical across runs and MT workers. (Random-restart family screened but not shipped; see below.)

Stack frames: `lzmesh_g1_emit` 70432B, `p16_huf_measure` 69776B (`-fstack-usage`) — well under the documented 2MiB worker stacks.

## Fixed cells (65)

- `cache-s02-n2097152-repnoise-0xe05` e05: tip +4B -> WT -2B (ours 84201 -> 84195)
- `cache-s02-n2097152-repnoise-0xe09` e09: tip +2B -> WT -1B (ours 84195 -> 84192)
- `cache-s05-n1048576-repnoise-0xe05` e05: tip +2B -> WT +0B (ours 25917 -> 25915)
- `cache-s05-n1048576-repnoise-0xe09` e09: tip +2B -> WT +0B (ours 25917 -> 25915)
- `cache-s06-n786432-repnoise-0xe05` e05: tip +3B -> WT +0B (ours 11261 -> 11258)
- `cache-s06-n786432-repnoise-0xe09` e09: tip +3B -> WT +0B (ours 11261 -> 11258)
- `cache-s09-n524288-repnoise-0xe05` e05: tip +1B -> WT +0B (ours 69833 -> 69832)
- `cache-s09-n524288-repnoise-0xe09` e09: tip +1B -> WT +0B (ours 69833 -> 69832)
- `cache-s11-n262144-repnoise-0xe05` e05: tip +1B -> WT +0B (ours 67541 -> 67540)
- `cache-s15-n2097152-repnoise-0xe09` e09: tip +2B -> WT -1B (ours 35563 -> 35560)
- `cache-s18-n1048576-repnoise-0xe05` e05: tip +2B -> WT +0B (ours 10707 -> 10705)
- `cache-s18-n1048576-repnoise-0xe09` e09: tip +2B -> WT +0B (ours 10707 -> 10705)
- `cache-s19-n786432-repnoise-0xe05` e05: tip +2B -> WT -1B (ours 23509 -> 23506)
- `cache-s19-n786432-repnoise-0xe09` e09: tip +2B -> WT -1B (ours 23509 -> 23506)
- `cache-s24-n262144-repnoise-0xe05` e05: tip +3B -> WT +0B (ours 67574 -> 67571)
- `cache-s24-n262144-repnoise-0xe09` e09: tip +3B -> WT +0B (ours 67574 -> 67571)
- `cache-s28-n2097152-repnoise-0xe05` e05: tip +2B -> WT +0B (ours 20193 -> 20191)
- `cache-s28-n2097152-repnoise-0xe09` e09: tip +2B -> WT +0B (ours 20193 -> 20191)
- `cache-s31-n1048576-repnoise-0xe05` e05: tip +3B -> WT +0B (ours 13753 -> 13750)
- `cache-s31-n1048576-repnoise-0xe09` e09: tip +3B -> WT +0B (ours 13753 -> 13750)
- `cache-s32-n786432-repnoise-0xe05` e05: tip +2B -> WT +0B (ours 72339 -> 72337)
- `cache-s32-n786432-repnoise-0xe09` e09: tip +2B -> WT +0B (ours 72339 -> 72337)
- `cache-s33-n786432-repnoise-0xe09` e09: tip +1B -> WT +0B (ours 23503 -> 23502)
- `cache-s36-n262144-repnoise-0xe05` e05: tip +1B -> WT +0B (ours 6539 -> 6538)
- `cache-s36-n262144-repnoise-0xe09` e09: tip +1B -> WT +0B (ours 6539 -> 6538)
- `cache-s43-n1048576-repnoise-0xe05` e05: tip +1B -> WT -1B (ours 25782 -> 25780)
- `cache-s43-n1048576-repnoise-0xe09` e09: tip +1B -> WT -1B (ours 25782 -> 25780)
- `cache-s47-n524288-repnoise-0xe05` e05: tip +1B -> WT +0B (ours 69854 -> 69853)
- `cache-s47-n524288-repnoise-0xe09` e09: tip +1B -> WT +0B (ours 69854 -> 69853)
- `cache-s48-n524288-repnoise-0xe05` e05: tip +1B -> WT +0B (ours 8927 -> 8926)
- `cache-s48-n524288-repnoise-0xe09` e09: tip +1B -> WT +0B (ours 8927 -> 8926)
- `cache-s54-n2097152-repnoise-0xe09` e09: tip +2B -> WT +0B (ours 35479 -> 35477)
- `cache-s56-n1048576-repnoise-0xe05` e05: tip +1B -> WT +0B (ours 13696 -> 13695)
- `cache-s56-n1048576-repnoise-0xe09` e09: tip +1B -> WT +0B (ours 13696 -> 13695)
- `cache-s58-n786432-repnoise-0xe05` e05: tip +1B -> WT +0B (ours 11304 -> 11303)
- `cache-s58-n786432-repnoise-0xe09` e09: tip +1B -> WT +0B (ours 11304 -> 11303)
- `cache-s60-n524288-repnoise-0xe09` e09: tip +2B -> WT +0B (ours 8914 -> 8912)
- `cache-s68-n2097152-repnoise-0xe09` e09: tip +2B -> WT +0B (ours 35530 -> 35528)
- `cache-s72-n786432-repnoise-0xe05` e05: tip +2B -> WT +0B (ours 11335 -> 11333)
- `cache-s72-n786432-repnoise-0xe09` e09: tip +2B -> WT +0B (ours 11335 -> 11333)
- `cache-s73-n524288-repnoise-0xe05` e05: tip +2B -> WT +0B (ours 69883 -> 69881)
- `cache-s73-n524288-repnoise-0xe09` e09: tip +2B -> WT +0B (ours 69883 -> 69881)
- `full-s00-n9999-textlike` e05: tip +1B -> WT -1B (ours 1921 -> 1919)
- `full-s00-n9999-textlike` e09: tip +3B -> WT +0B (ours 1924 -> 1921)
- `full-s01-n4097-textlike` e09: tip +1B -> WT +0B (ours 880 -> 879)
- `full-s01-n9999-sparse` e05: tip +1B -> WT +0B (ours 568 -> 567)
- `full-s01-n9999-sparse` e09: tip +1B -> WT +0B (ours 568 -> 567)
- `large-s02-n2097152-repnoise` e05: tip +4B -> WT -2B (ours 84201 -> 84195)
- `large-s02-n2097152-repnoise` e09: tip +2B -> WT -1B (ours 84195 -> 84192)
- `r1-mixed-128k` e09: tip +2B -> WT +0B (ours 32709 -> 32707)
- `rw00` e09: tip +1B -> WT -2B (ours 26131 -> 26128)
- `rw01` e09: tip +1B -> WT +0B (ours 28652 -> 28651)
- `rw05` e09: tip +6B -> WT -1B (ours 16645 -> 16638)
- `tierA-W-rawhtml` e09: tip +4B -> WT -5B (ours 83060 -> 83051)
- `tierA-W-translation` e05: tip +1B -> WT -3B (ours 13630 -> 13626)
- `tierA-W-translation` e09: tip +3B -> WT +0B (ours 13587 -> 13584)
- `tierA-W-webarchive` e09: tip +1B -> WT +0B (ours 59984 -> 59983)
- `wa-s00-wa200k` e09: tip +2B -> WT -1B (ours 82267 -> 82264)
- `wa-s00-wa300k` e05: tip +1B -> WT -3B (ours 139807 -> 139803)
- `wa-s00-wa300k` e09: tip +1B -> WT -1B (ours 139587 -> 139585)
- `wa-s00-wa500k` e05: tip +5B -> WT -9B (ours 216973 -> 216959)
- `wa-s00-wa500k` e09: tip +1B -> WT -10B (ours 216951 -> 216940)
- `wa-s00-wa750k` e09: tip +3B -> WT -10B (ours 301186 -> 301173)
- `wa-s01-wa1m` e05: tip +3B -> WT -11B (ours 430787 -> 430773)
- `wa-s01-wa1m` e09: tip +2B -> WT -10B (ours 430362 -> 430350)

## Remaining MICRO violations (3) — parse-divergent, not Huffman

Symbol-stream comparison vs Apple bytes (decoder SS dump + token replay):

- `rw07` e05: **+182B** (tip +183). Block 0 identical; from block 1 block cuts diverge (`ds` 28771 vs Apple 33749, then differing every block), token counts differ per block (e.g. blk2 89 vs 102 tokens, first token `(litrun 5568, mlen 10)` vs `(570, 19)`). Parse/block-cut divergence, not Huffman.
- `cache-s33-n786432-repnoise-0xe05` e05: **+54B** (tip +55). Single HUF block; tok count equal (3054) but first token differs: ours `(litrun 67, mlen 548)` vs Apple `(13, 602)`; len stream differs from byte 0, lit stream 1650B vs 1596B. Block-start lit-boundary parse difference (its e09 twin, parse-identical, is fixed above).
- `tierA-W-webarchive` e05: **+31B** (tip +33). Blocks 0–1 symbol-identical; final block first token differs: ours `(litrun 12181, mlen 16)` vs Apple `(12149, 42)`; lit 36559B vs 36522B. Same block-start lit-boundary family.

All three share a first-token lit-run divergence at a block start. Per brief: diagnosed, not fixed here (parse lane).

## Candidate families screened (fixed / new-viols gating)

Offline exact-fo simulation on dumped tip blocks (192 blocks, fo recompute verified) + Apple multiset match counts:

| family | result | shipped |
|---|---|---|
| global rankAsc (readj3 screen) | fixed 19, new 58 | no (readj3) |
| per-stream DESC/ASC exact combos | 11 cells fixable alone | yes (in combo search) |
| qfloor multiset (stock arm, pr3 skipped) | multiset = Apple 76/76 streams | **yes** |
| PM@10 raw (poolidx/pkg ties) | multiset = Apple 29/76 | no (dominated by qfloor) |
| PM@L raw, L=w23±1 | ≤55/76 | no |
| eq-freq randomized anneal (8k trials/blk) | 46 cells fixable alone, all ⊆ shipped 65; on remaining parse cells saves ≤30 (rw07), 12 (webarchive), 1 (s33e05) vs deltas 183/33/55 | no (no viol benefit beyond shipped set; perf cost) |
| unrestricted-perm anneal | 9 cells (weaker search) | no |

Anneal confirmation at 15k–60k trials/blk on the 3 remaining cells: saves 29 (eq-freq) / 38 (any-perm) on rw07, 12/5 on webarchive, 1/0 on s33e05 — order-of-magnitude short of their deltas, confirming parse (not Huffman) causation. Seeded-restart determinism (brief item c) is therefore moot for the shipped design, which uses no RNG.

## Perf (ABBA rotating, driver in-process, 7 rounds × reps=7, load ~24/18cpu ⚠)

| cell | tip ms | WT ms | ratio |
|---|---|---|---|
| s02-repnoise-2m e05 | 18.78 | 18.73 | −0.31% |
| s02-repnoise-2m e09 | 21.88 | 22.16 | +1.30% |
| s18-repnoise-1m e05 | 3.43 | 3.36 | −2.01% |
| wa500k e05 | 9.83 | 9.74 | −0.89% |
| dense-256k e01 | 3.09 | 3.06 | −0.94% |
| text-1m e05 | 11.34 | 11.02 | −2.75% |
| mixed-1m e09 | 12.66 | 12.58 | −0.64% |
| text-1m e09 | 14.64 | 14.87 | +1.58% |
| s33-repnoise e05 | 2.72 | 2.70 | −0.77% |

All within ±2% guardrail (worst +1.58% at load ~24; round-to-round spread ≈ ±2% on several cells, so treat ≤2% cells as noise-level). Sizes deterministic and unaffected by load. Determinism asserted in-driver across reps (incl. 8MiB MT-size cells e01/e05/e09, rc=0).

## Notes

- Census method = readj3's (batch_driver dual; cached Apple sizes from readj3 `results_tip_save/apple.json`; `--full` live-Apple groups per readj3 FULLGROUPS). Tip baseline reproduced exactly before changes (micro68 subset: 68/68 plen+alen identical to readj3 WT census).
- rw04 grew-exclusion: its input is readj3-WT `lzmesh_enc.c`, since changed (1365300 → 1372243 bytes) after the tip census. On the current input WT passes vs live Apple at all levels (e00 0B, e01 −16337B, e05 −11B, e09 −11B); excluded from grew/fixed accounting only.
- Evidence in scratch `…/readj6/tmp-api-tmp/`: `work/screen1_results.json`, `work/pmtest2_out.txt`, `work/celldump_out3.txt`, `work/abba_stage1.txt`, `results_wt_full_census.json`, `dumps/` (192 tip blocks), `encdumps_stub/` (Apple/port bytes + table dumps for 14 stubborn cells).
- Out of scope untouched: MT driver (readj4), MX predictor (readj5), parse/tokenizer, decoder, API.

READJ6DONE microviols=68->3 newviols=0 grew=0 perf=PASS(worst+1.58% ABBA7 load24) cells=3139

