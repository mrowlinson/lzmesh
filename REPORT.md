# READJ3 — tip size-violation census + keep-best-by-size emit fix

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/readj3/wt/r`, branch `lanes/readj3` off tip `af8e6bf96`. Scratch: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/readj3/tmp-api-tmp/` (TMPDIR there; no `/tmp`, no repo `tmp/` writes).
- New gates: size ≤ Apple per file every cell + extraction identical under BOTH decoders. Byte-identity vs tip NOT required (byte-diff rate reported below).
- Method: batch_driver (in-process port + libcompression, perfharness1) per group; `--full` (live Apple encode + both-decodes of both encodings) for large/full/wa/readj1/realworld/mt/pool64/cacheextra; cached Apple sizes for tierA (MANIFEST), cache383 (.apple files), waraw (census-final.json, hash-verified live on 6 cells). Every tip viol re-verified by spawn: oracle_probe + tip port_cli, selectors full hex, assert rc0 + nonempty + exact census lengths: 250/250 checked OK (2 rw04 cells excluded: input is `lzmesh_enc.c` itself, mutated by this lane's edits between censuses; rw04 tip deltas are historical for n=1365300).
- Battery: 3,139 cells = Tier-A 240 + cache383 383 + cacheextra 8 + waraw 672 (seeds 0–7) + large 160 (seeds 0–3) + full 1,504 (seeds 0–1) + WA 48 (seeds 0–1) + readj1-inputs 48 + pool64 4 + realworld 32 (8 files × 4) + MT-boundary generated 40 (10 inputs at 8MiB±1/±64K, 16MiB × 4 levels). Dual-decode (port-dec + Apple-dec of port bytes == input): 3,139/3,139 tip and WT. Full-group Apple-bytes dual: 0 fails.

## Census result (tip)

- Violations (ours > Apple): **252 / 3,139 cells**. Whole-stream (<8MiB): 133. MT-chunked (≥8MiB): 119.
- Readj1 P0 cells reproduce exactly: mixed-128k e09 +4B, dense-256k e01 +3B (spawn-verified).
- Weighted: see per-group tables in evidence JSONs (scratch `results_tip_save/census.json`).

## Fix shipped (WT diff: `port/src/lzmesh_enc.c` only)

Keep-best-by-size at Huffman emit (both emit twins: `p16_huf_measure` H3 path + `lzmesh_g1_emit` GEN path):
1. `lzmesh_u35_rank_assign`/`lzmesh_u35_rank_msort` take a `sym_asc` tie parameter (stock = 0/desc, unchanged behavior).
2. `lzmesh_g1_build` split into `lzmesh_g1_freq` (histogram) + `lzmesh_g1_solve` (table solve); wrapper preserves prior behavior for all other callers (asc=0).
3. `lzmesh_g1_flip`: sym-asc twin table from a solved table in O(256) (rank reassign + canon/bitmap/gather; length multiset identical ⇒ data_bits/pack_bits/meta invariant).
4. Emit builds DESC (stock) + ASC (flip) tables per HUFFMAN substream, accumulates exact per-lane bit counts for both in ONE fused pass (suffix bits candidate-invariant, added once), computes exact fo for both (incl index size), keeps the smaller fo. Per-block fo never grows vs stock by construction.

Evidence (full census re-run WT vs tip, excl. rw04 self-input cells):
- Fixed: **24 cells** (+2 rw04 cells on same-input screening evidence; WT census on current enc.c passes rw04 at all levels).
- New violations: **0**. Cells that grew: **0** (864/3,135 cells shrink).
- Dual-decode WT: 3,139/3,139 both decoders; fullfail 0. Repo tests: api_contract 41 pass, roundtrip 152 pass, CLI smoke PASS (10/10), build warning-free (-Wall -Wextra).
- Byte-diff rate (record): stratified sample 300 cells spawn-compared tip vs WT: 94/300 = **31.3%** byte-differ, all of them size-differ (shrink-or-equal).
- Perf (ABBA rotating, driver in-process, load 35–45 ⚠ confounded): repnoise-2MiB e05 −0.9%, e09 −4.3%; repnoise-1MiB e05 +3.4%; wa500k e05 +3.7%; dense-256k e01 +7.3% (3ms cell); text-1m e05 −1.8%; mixed-1m e09 +4.3%. Pre-fusion (double-build) version measured text-1m +7.4% / dense +9.8%; fused+flip version above. Load ≥35/18 CPUs: ≤2% guardrail cannot be certified from these runs — re-time on quiet box before merge. Size results are deterministic and unaffected.

Fixed cells (tip delta -> WT delta):
- `cache-s17-n1048576-repnoise-0xe05` e05: tip +1B -> WT +0B (ours 10671 -> 10670)
- `cache-s17-n1048576-repnoise-0xe09` e09: tip +1B -> WT +0B (ours 10671 -> 10670)
- `cache-s20-n786432-repnoise-0xe05` e05: tip +1B -> WT +0B (ours 11248 -> 11247)
- `cache-s20-n786432-repnoise-0xe09` e09: tip +1B -> WT +0B (ours 11248 -> 11247)
- `cache-s44-n1048576-repnoise-0xe05` e05: tip +2B -> WT +0B (ours 74687 -> 74685)
- `cache-s44-n1048576-repnoise-0xe09` e09: tip +2B -> WT +0B (ours 74687 -> 74685)
- `cache-s50-n262144-repnoise-0xe05` e05: tip +1B -> WT +0B (ours 67594 -> 67593)
- `cache-s50-n262144-repnoise-0xe09` e09: tip +1B -> WT +0B (ours 67594 -> 67593)
- `cache-s57-n1048576-repnoise-0xe05` e05: tip +2B -> WT +0B (ours 13562 -> 13560)
- `cache-s57-n1048576-repnoise-0xe09` e09: tip +2B -> WT +0B (ours 13562 -> 13560)
- `cache-s69-n1048576-repnoise-0xe05` e05: tip +1B -> WT +0B (ours 74624 -> 74623)
- `cache-s69-n1048576-repnoise-0xe09` e09: tip +1B -> WT +0B (ours 74624 -> 74623)
- `cache-s71-n786432-repnoise-0xe05` e05: tip +2B -> WT +0B (ours 23447 -> 23445)
- `cache-s71-n786432-repnoise-0xe09` e09: tip +2B -> WT +0B (ours 23447 -> 23445)
- `cache-s75-n262144-repnoise-0xe05` e05: tip +2B -> WT +0B (ours 3493 -> 3491)
- `cache-s75-n262144-repnoise-0xe09` e09: tip +2B -> WT +0B (ours 3493 -> 3491)
- `r1-dense-256k` e01: tip +3B -> WT -1B (ours 132349 -> 132345)
- `rw05` e05: tip +1B -> WT +0B (ours 16738 -> 16737)
- `wa-s00-wa1.5m` e09: tip +4B -> WT -3B (ours 598895 -> 598888)
- `wa-s00-wa1m` e09: tip +1B -> WT -3B (ours 431412 -> 431408)
- `wa-s01-wa300k` e05: tip +1B -> WT -1B (ours 140308 -> 140306)
- `wa-s01-wa500k` e09: tip +1B -> WT -2B (ours 217258 -> 217255)
- `waraw-s01-wrtwq212` e05: tip +32B -> WT -12B (ours 2534815 -> 2534771)
- `waraw-s04-wrtwq211b` e05: tip +22B -> WT -8B (ours 2329364 -> 2329334)
- `rw04` e05 +2 -> screen −2, e09 +1 -> screen −8 (same-input screening variant `keepbestEmit`; WT census rw04 deltas not comparable, input mutated).
- MT bonus: `waraw-s01-wrtwq212` e05 +32 -> −12, `waraw-s04-wrtwq211b` e05 +22 -> −8 (in fixed list above).

## Attempted fixes that did NOT ship (screening variants in scratch `variants/`, each full whole-stream census re-run)

- Class-A D-guard removals (readj1 item #2): noD16, noD17, noD20, noD31 (split absorbs), noD31emit (lane fill), noD38, noD43, noD45, noD47 — each: fixed=0 new=0 (guards fire on ~0 battery cells; D20/D47 changed 1 pass cell each). Guards are not the viol cause.
- duelTie (lazy score-tie -> recency always): fixed=0 new=0 changed=0.
- rankAsc (global Huffman rank tie sym DESC->ASC): fixed=19 newviol=58. rankAscSmall (msort path only): 9/39. rankAscLarge (radix path only): 12/31. Apple tie rule is neither pure order — keep-best over both is the shipped form.
- noRankG1 (skip rank_assign in g1_build): fixed=0 newviol=15.
- keepbestG1 (per-substream suffix-free scoring): fixed=9 newviol=18 (greedy per-stream pick ≠ global exact fo).
- noMXdeep (diagnostic only, MX area = readj2): fixed 40 e01 viols, created 23 whole-stream + 29 MT (tw e01) viols. Confirms e01 class mechanism; net-negative and out of scope — not shipped.
- `duelTie`: fixed=0 newviol=0 mt_fixed=0 mt_new=0 dualfail=0
- `keepbestEmit`: fixed=20 newviol=0 mt_fixed=2 mt_new=0 dualfail=0
- `keepbestG1`: fixed=9 newviol=18 mt_fixed=0 mt_new=0 dualfail=0
- `noD16`: fixed=0 newviol=0 mt_fixed=0 mt_new=0 dualfail=0
- `noD17`: fixed=0 newviol=0 mt_fixed=0 mt_new=0 dualfail=0
- `noD20`: fixed=0 newviol=0 mt_fixed=0 mt_new=0 dualfail=0
- `noD31`: fixed=0 newviol=0 mt_fixed=0 mt_new=0 dualfail=0
- `noD31emit`: fixed=0 newviol=0 mt_fixed=0 mt_new=0 dualfail=0
- `noD38`: fixed=0 newviol=0 mt_fixed=0 mt_new=0 dualfail=0
- `noD43`: fixed=0 newviol=0 mt_fixed=0 mt_new=0 dualfail=0
- `noD45`: fixed=0 newviol=0 mt_fixed=0 mt_new=0 dualfail=0
- `noD47`: fixed=0 newviol=0 mt_fixed=0 mt_new=0 dualfail=0
- `noMXdeep`: fixed=40 newviol=23 mt_fixed=0 mt_new=29 dualfail=0
- `noRankG1`: fixed=0 newviol=15 mt_fixed=0 mt_new=0 dualfail=0
- `rankAsc`: fixed=19 newviol=58 mt_fixed=0 mt_new=0 dualfail=0
- `rankAscLarge`: fixed=12 newviol=31 mt_fixed=0 mt_new=0 dualfail=0
- `rankAscSmall`: fixed=9 newviol=39 mt_fixed=0 mt_new=0 dualfail=0

## Mechanisms (token-level, via decoder-hook token dumper on tip vs Apple bytes)

- MICRO class (e05/e09, +1..+5B, 86 whole-stream cells ≤5B): block cuts/counts/modes AND decoded symbol streams (tok/len/lit/distsym) identical; fo differs by lane-padding/code-length assignment only. Shipped keep-best fixes the subset where sym-asc assignment wins (24 cells); remainder need Apple's exact PM/s3 tie rules (table-decode study) — no small fix found.
- e01 deep-MX class (41 remaining whole-stream e01 viols): L1 deep chain walk score-picks longer/farther matches where Apple takes most-recent ≥6 (e.g. M-000002: token pairs (29,35) ours vs (6,58) Apple, suffix bits 6300 vs 3780 blk0; waraw blk11: ours 3518 tok vs Apple 4119). Fix = MX predictor/depth retune = readj2 lane (queue rank 1). Numbers in screening variant above.
- Sparse e01 (s00-n16384-sparse +95B): parse differs (474 vs 569 tokens); same e01 finder family, remains under both noMXdeep (still +95) — needs finder-level work, not attempted beyond screens.
- MT class (117 remaining ≥8MiB viols, perfRAM6 area — NOT touched per brief): tip chunked path (≥8MiB) vs Apple whole-stream: period-7 8.4MiB e01/e05/e09 ours 6,303,856B vs Apple 35B (identical ≤8MiB−1: 35B both; e00 +250B); random 8MiB +15B / 8MiB+1 +20B all levels (chunk framing overhead); tw/h10/html8m (10–12MiB) e00/e05/e09 +126..+2,172B; mix8m+64k e00 +11,025B. Dictionary-priming/chunk-geometry fix belongs to MT driver lane.

## Remaining violations after WT fix: 226 (117 MT ≥8MiB + 109 whole-stream)

- By level (WT): e00 46, e01 44, e05 62, e09 74.
- Whole-stream remaining: e01 deep-MX 41 (incl. sparse-16k), e05/e09 MICRO+parse-micro 68 (repnoise +1..+56 incl. s33 +56 lit-boundary parse diff, wa +1..+10, textlike +1..+4, W-* +1..+33, rw07-pdf e05 +192).
- MT remaining: per7 catastrophe 3, rand8m/rand8m+1 8, mix8m+64k e00 1, text8m/text16m e00 5, waraw tw/h10/html8m ~100.

## Tip viol census (252 cells, delta desc; rw04 rows historical for tip-era enc.c n=1365300)

### Tip violations (252)

| cell | level | ours | Apple | delta | corpus class |
|---|---|---|---|---|---|
| mt-mt-per7-8m+ | e01 | 6303856 | 35 | +6303821 | MTgen-per7 |
| mt-mt-per7-8m+ | e05 | 6303856 | 35 | +6303821 | MTgen-per7 |
| mt-mt-per7-8m+ | e09 | 6303856 | 35 | +6303821 | MTgen-per7 |
| mt-mt-mix8m+64k | e00 | 7183515 | 7172490 | +11025 | MTgen-mix8m+64k |
| waraw-s04-wril128 | e01 | 288629 | 283549 | +5080 | waraw-il128 |
| tierA-M-000002 | e01 | 19017 | 14930 | +4087 | TierA-M |
| waraw-s07-wrtwq311 | e05 | 1656762 | 1654590 | +2172 | waraw-twq311 |
| waraw-s00-wrraw4 | e01 | 670980 | 668860 | +2120 | waraw-aw4 |
| wa-s00-wa500k | e01 | 221205 | 219240 | +1965 | wa-plist |
| waraw-s05-wrraw0 | e01 | 672247 | 670478 | +1769 | waraw-aw0 |
| waraw-s06-wrraw0 | e01 | 669427 | 667893 | +1534 | waraw-aw0 |
| waraw-s03-wrtwq211 | e05 | 1425111 | 1423618 | +1493 | waraw-twq211 |
| waraw-s03-wrtwq212 | e05 | 1465195 | 1463714 | +1481 | waraw-twq212 |
| waraw-s02-wril540 | e01 | 196328 | 194855 | +1473 | waraw-il540 |
| waraw-s01-wrtwq211b | e00 | 7997155 | 7995868 | +1287 | waraw-twq211b |
| waraw-s01-wrtwq311 | e00 | 6686155 | 6684874 | +1281 | waraw-twq311 |
| wa-s00-wa200k | e01 | 84698 | 83457 | +1241 | wa-plist |
| waraw-s06-wrtwq311 | e05 | 1969833 | 1968615 | +1218 | waraw-twq311 |
| waraw-s01-wrraw0 | e01 | 670661 | 669456 | +1205 | waraw-aw0 |
| waraw-s06-wrtwq311 | e00 | 6705639 | 6704470 | +1169 | waraw-twq311 |
| waraw-s05-wril60j | e01 | 213881 | 212725 | +1156 | waraw-il60j |
| waraw-s03-wrtwq211b | e05 | 1599650 | 1598495 | +1155 | waraw-twq211b |
| waraw-s02-wrraw0 | e01 | 668965 | 667819 | +1146 | waraw-aw0 |
| wa-s00-wa750k | e01 | 302915 | 301847 | +1068 | wa-plist |
| waraw-s07-wrtwq311 | e09 | 1041426 | 1040373 | +1053 | waraw-twq311 |
| waraw-s02-wrtwq211b | e05 | 2644686 | 2643745 | +941 | waraw-twq211b |
| waraw-s04-wril450 | e01 | 231346 | 230433 | +913 | waraw-il450 |
| waraw-s07-wril128 | e01 | 284932 | 284096 | +836 | waraw-il128 |
| waraw-s04-wrtwq211b | e09 | 1494660 | 1493860 | +800 | waraw-twq211b |
| waraw-s02-wril450 | e01 | 230914 | 230125 | +789 | waraw-il450 |
| waraw-s02-wrtwq211b | e09 | 1700821 | 1700069 | +752 | waraw-twq211b |
| waraw-s01-wril450 | e01 | 230979 | 230232 | +747 | waraw-il450 |
| waraw-s03-wrraw2 | e01 | 1330862 | 1330119 | +743 | waraw-aw2 |
| waraw-s04-wrtwq211b | e00 | 8026937 | 8026195 | +742 | waraw-twq211b |
| waraw-s02-wrtwq211 | e09 | 1497536 | 1496802 | +734 | waraw-twq211 |
| waraw-s02-wrtwq211 | e05 | 2246976 | 2246249 | +727 | waraw-twq211 |
| waraw-s04-wrtwq211 | e09 | 1329788 | 1329079 | +709 | waraw-twq211 |
| waraw-s02-wrtwq311 | e09 | 1166679 | 1165989 | +690 | waraw-twq311 |
| waraw-s04-wrtwq212 | e05 | 2274638 | 2273948 | +690 | waraw-twq212 |
| waraw-s03-wrtwq311 | e09 | 1332543 | 1331861 | +682 | waraw-twq311 |
| waraw-s03-wrtwq211 | e09 | 978052 | 977371 | +681 | waraw-twq211 |
| waraw-s03-wrh10bal | e00 | 7093496 | 7092820 | +676 | waraw-h10bal |
| waraw-s06-wrh10bal | e00 | 7096263 | 7095588 | +675 | waraw-h10bal |
| waraw-s04-wrtwq211 | e00 | 6688938 | 6688267 | +671 | waraw-twq211 |
| waraw-s03-wrtwq211b | e09 | 1048411 | 1047747 | +664 | waraw-twq211b |
| waraw-s02-wrhtml8m | e00 | 5589815 | 5589152 | +663 | waraw-html8m |
| waraw-s07-wrraw3 | e01 | 666628 | 665966 | +662 | waraw-aw3 |
| waraw-s06-wrtwq311 | e09 | 1392047 | 1391390 | +657 | waraw-twq311 |
| waraw-s07-wril450 | e01 | 230723 | 230066 | +657 | waraw-il450 |
| waraw-s06-wrtwq211b | e00 | 8030144 | 8029509 | +635 | waraw-twq211b |
| wa-s01-wa750k | e01 | 302624 | 301990 | +634 | wa-plist |
| waraw-s02-wrtwq212 | e05 | 2257911 | 2257295 | +616 | waraw-twq212 |
| waraw-s03-wrraw0 | e01 | 668222 | 667618 | +604 | waraw-aw0 |
| waraw-s00-wrtwq311 | e09 | 1600116 | 1599526 | +590 | waraw-twq311 |
| waraw-s02-wrtwq311 | e05 | 1676238 | 1675649 | +589 | waraw-twq311 |
| waraw-s04-wrtwq311 | e09 | 1376485 | 1375936 | +549 | waraw-twq311 |
| waraw-s06-wrraw3 | e01 | 666795 | 666246 | +549 | waraw-aw3 |
| waraw-s06-wrtwq211 | e09 | 1350041 | 1349508 | +533 | waraw-twq211 |
| waraw-s06-wrtwq211b | e05 | 2359020 | 2358509 | +511 | waraw-twq211b |
| waraw-s06-wrtwq211 | e05 | 2019883 | 2019383 | +500 | waraw-twq211 |
| waraw-s00-wrtwq311 | e05 | 2066662 | 2066170 | +492 | waraw-twq311 |
| waraw-s05-wrtwq211b | e05 | 2458747 | 2458267 | +480 | waraw-twq211b |
| waraw-s07-wril370 | e01 | 241563 | 241086 | +477 | waraw-il370 |
| waraw-s07-wrtwq211b | e09 | 1114225 | 1113748 | +477 | waraw-twq211b |
| cache-s59-n2097152-alphabet-0xe01 | e01 | 622701 | 622227 | +474 | alphabet |
| waraw-s05-wrtwq211 | e05 | 2104095 | 2103644 | +451 | waraw-twq211 |
| waraw-s01-wrtwq311 | e05 | 2089706 | 2089260 | +446 | waraw-twq311 |
| waraw-s04-wril370 | e01 | 240505 | 240070 | +435 | waraw-il370 |
| waraw-s07-wrtwq211 | e09 | 1028669 | 1028249 | +420 | waraw-twq211 |
| mt-mt-text16m | e00 | 9265252 | 9264835 | +417 | MTgen-text16m |
| waraw-s05-wrtwq311 | e09 | 1337607 | 1337199 | +408 | waraw-twq311 |
| waraw-s05-wril370 | e01 | 242035 | 241635 | +400 | waraw-il370 |
| waraw-s02-wrtwq212 | e09 | 1563976 | 1563584 | +392 | waraw-twq212 |
| waraw-s00-wrtwq211 | e09 | 1552054 | 1551666 | +388 | waraw-twq211 |
| waraw-s00-wril450 | e01 | 230694 | 230308 | +386 | waraw-il450 |
| waraw-s01-wrtwq211b | e05 | 2884199 | 2883828 | +371 | waraw-twq211b |
| waraw-s03-wril450 | e01 | 230457 | 230088 | +369 | waraw-il450 |
| waraw-s01-wrtwq211 | e05 | 2440394 | 2440027 | +367 | waraw-twq211 |
| waraw-s07-wrtwq212 | e05 | 1589667 | 1589306 | +361 | waraw-twq212 |
| waraw-s05-wrtwq212 | e05 | 2001783 | 2001434 | +349 | waraw-twq212 |
| waraw-s01-wrtwq311 | e09 | 1619102 | 1618758 | +344 | waraw-twq311 |
| waraw-s03-wrtwq211b | e00 | 8026403 | 8026071 | +332 | waraw-twq211b |
| waraw-s00-wril370 | e01 | 242250 | 241924 | +326 | waraw-il370 |
| waraw-s00-wrtwq211b | e00 | 7997397 | 7997087 | +310 | waraw-twq211b |
| waraw-s06-wrtwq211b | e09 | 1522516 | 1522206 | +310 | waraw-twq211b |
| waraw-s00-wrtwq211 | e05 | 2128085 | 2127777 | +308 | waraw-twq211 |
| waraw-s04-wrtwq311 | e05 | 1955208 | 1954900 | +308 | waraw-twq311 |
| waraw-s00-wrtwq212 | e05 | 2299746 | 2299445 | +301 | waraw-twq212 |
| waraw-s02-wrtwq211b | e00 | 8018219 | 8017918 | +301 | waraw-twq211b |
| waraw-s00-wrtwq212 | e00 | 6601831 | 6601542 | +289 | waraw-twq212 |
| wa-s01-wa500k | e01 | 221117 | 220829 | +288 | wa-plist |
| waraw-s04-wrtwq212 | e00 | 6628530 | 6628244 | +286 | waraw-twq212 |
| waraw-s02-wril370 | e01 | 241082 | 240799 | +283 | waraw-il370 |
| waraw-s05-wrtwq212 | e09 | 1417721 | 1417438 | +283 | waraw-twq212 |
| waraw-s05-wrtwq212 | e00 | 6574618 | 6574337 | +281 | waraw-twq212 |
| waraw-s01-wrtwq212 | e00 | 6597011 | 6596735 | +276 | waraw-twq212 |
| waraw-s06-wril450 | e01 | 230634 | 230359 | +275 | waraw-il450 |
| waraw-s00-wrtwq311 | e00 | 6680994 | 6680720 | +274 | waraw-twq311 |
| waraw-s01-wrtwq211 | e00 | 6663699 | 6663425 | +274 | waraw-twq211 |
| waraw-s03-wrtwq311 | e00 | 6705616 | 6705342 | +274 | waraw-twq311 |
| waraw-s07-wrtwq212 | e09 | 1065295 | 1065021 | +274 | waraw-twq212 |
| waraw-s05-wrtwq311 | e00 | 6650790 | 6650521 | +269 | waraw-twq311 |
| waraw-s01-wrtwq211b | e09 | 2175380 | 2175113 | +267 | waraw-twq211b |
| waraw-s01-wrtwq211 | e09 | 1874373 | 1874107 | +266 | waraw-twq211 |
| waraw-s07-wrtwq212 | e00 | 6569504 | 6569239 | +265 | waraw-twq212 |
| waraw-s02-wrtwq212 | e00 | 6627465 | 6627201 | +264 | waraw-twq212 |
| waraw-s03-wrtwq211 | e00 | 6688544 | 6688283 | +261 | waraw-twq211 |
| waraw-s05-wrtwq211b | e00 | 7962553 | 7962293 | +260 | waraw-twq211b |
| waraw-s00-wrtwq211b | e09 | 1775598 | 1775339 | +259 | waraw-twq211b |
| waraw-s06-wrtwq212 | e09 | 1736116 | 1735860 | +256 | waraw-twq212 |
| waraw-s05-wrtwq211 | e00 | 6635563 | 6635312 | +251 | waraw-twq211 |
| mt-mt-per7-8m+ | e00 | 3007948 | 3007698 | +250 | MTgen-per7 |
| waraw-s01-wril370 | e01 | 243815 | 243566 | +249 | waraw-il370 |
| waraw-s00-wrtwq211 | e00 | 6664687 | 6664440 | +247 | waraw-twq211 |
| waraw-s02-wrtwq211 | e00 | 6682168 | 6681926 | +242 | waraw-twq211 |
| waraw-s07-wrtwq211 | e00 | 6631352 | 6631123 | +229 | waraw-twq211 |
| waraw-s06-wrtwq212 | e05 | 2290845 | 2290617 | +228 | waraw-twq212 |
| waraw-s06-wrtwq212 | e00 | 6631049 | 6630828 | +221 | waraw-twq212 |
| waraw-s07-wrhtml8m | e00 | 5592968 | 5592751 | +217 | waraw-html8m |
| waraw-s07-wrtwq211b | e00 | 7958019 | 7957802 | +217 | waraw-twq211b |
| waraw-s04-wrtwq212 | e09 | 1721782 | 1721570 | +212 | waraw-twq212 |
| waraw-s01-wrtwq212 | e09 | 1940818 | 1940614 | +204 | waraw-twq212 |
| waraw-s04-wrtwq211 | e05 | 1986865 | 1986661 | +204 | waraw-twq211 |
| waraw-s04-wrtwq311 | e00 | 6704173 | 6703972 | +201 | waraw-twq311 |
| waraw-s06-wrtwq211 | e00 | 6691238 | 6691042 | +196 | waraw-twq211 |
| rw07 | e05 | 1060052 | 1059860 | +192 | rw-pdf |
| waraw-s02-wrtwq311 | e00 | 6693834 | 6693647 | +187 | waraw-twq311 |
| waraw-s00-wrtwq212 | e09 | 1732591 | 1732410 | +181 | waraw-twq212 |
| waraw-s04-wrh10bal | e00 | 7093678 | 7093506 | +172 | waraw-h10bal |
| waraw-s07-wril60j | e01 | 212951 | 212781 | +170 | waraw-il60j |
| mt-mt-text8m+1 | e00 | 4632935 | 4632768 | +167 | MTgen-text8m+1 |
| waraw-s05-wrtwq211 | e09 | 1497117 | 1496955 | +162 | waraw-twq211 |
| waraw-s07-wrtwq211b | e05 | 1962799 | 1962639 | +160 | waraw-twq211b |
| waraw-s07-wrtwq211 | e05 | 1701333 | 1701183 | +150 | waraw-twq211 |
| waraw-s03-wrtwq212 | e09 | 1025767 | 1025618 | +149 | waraw-twq212 |
| mt-mt-text8m | e00 | 4632225 | 4632083 | +142 | MTgen-text8m |
| waraw-s03-wrtwq212 | e00 | 6631048 | 6630913 | +135 | waraw-twq212 |
| waraw-s03-wrhtml8m | e00 | 5590309 | 5590183 | +126 | waraw-html8m |
| waraw-s00-wrtwq211b | e05 | 2499540 | 2499425 | +115 | waraw-twq211b |
| waraw-s03-wril370 | e01 | 242890 | 242781 | +109 | waraw-il370 |
| waraw-s01-wrh10bal | e00 | 7093774 | 7093667 | +107 | waraw-h10bal |
| waraw-s05-wrtwq211b | e09 | 1696375 | 1696274 | +101 | waraw-twq211b |
| waraw-s07-wrtwq311 | e00 | 6648731 | 6648632 | +99 | waraw-twq311 |
| full-s00-n16384-sparse | e01 | 1080 | 985 | +95 | full-sparse |
| waraw-s05-wrtwq311 | e05 | 1843190 | 1843097 | +93 | waraw-twq311 |
| waraw-s03-wrtwq311 | e05 | 1829537 | 1829474 | +63 | waraw-twq311 |
| full-s01-n9999-sparse | e01 | 667 | 610 | +57 | full-sparse |
| cache-s33-n786432-repnoise-0xe05 | e05 | 23558 | 23502 | +56 | repnoise |
| tierA-W-webarchive | e05 | 60066 | 60033 | +33 | TierA-W |
| waraw-s01-wrtwq212 | e05 | 2534815 | 2534783 | +32 | waraw-twq212 |
| waraw-s04-wrtwq211b | e05 | 2329364 | 2329342 | +22 | waraw-twq211b |
| full-s00-n1024-sparse | e01 | 124 | 104 | +20 | full-sparse |
| mt-mt-rand8m+1 | e00 | 8388635 | 8388615 | +20 | MTgen-rand8m+1 |
| mt-mt-rand8m+1 | e01 | 8388635 | 8388615 | +20 | MTgen-rand8m+1 |
| mt-mt-rand8m+1 | e05 | 8388635 | 8388615 | +20 | MTgen-rand8m+1 |
| mt-mt-rand8m+1 | e09 | 8388635 | 8388615 | +20 | MTgen-rand8m+1 |
| full-s01-n1000-sparse | e01 | 122 | 107 | +15 | full-sparse |
| mt-mt-rand8m | e00 | 8388629 | 8388614 | +15 | MTgen-rand8m |
| mt-mt-rand8m | e01 | 8388629 | 8388614 | +15 | MTgen-rand8m |
| mt-mt-rand8m | e05 | 8388629 | 8388614 | +15 | MTgen-rand8m |
| mt-mt-rand8m | e09 | 8388629 | 8388614 | +15 | MTgen-rand8m |
| wa-s00-wa750k | e09 | 301193 | 301183 | +10 | wa-plist |
| rw05 | e09 | 16646 | 16639 | +7 | rw-battery.py |
| tierA-W-rawhtml | e09 | 83062 | 83056 | +6 | TierA-W |
| wa-s00-wa500k | e05 | 216974 | 216968 | +6 | wa-plist |
| wa-s01-wa1m | e09 | 430366 | 430360 | +6 | wa-plist |
| cache-s02-n2097152-repnoise-0xe09 | e09 | 84198 | 84193 | +5 | repnoise |
| large-s02-n2097152-repnoise | e09 | 84198 | 84193 | +5 | large-repnoise |
| wa-s01-wa1m | e05 | 430789 | 430784 | +5 | wa-plist |
| cache-s02-n2097152-repnoise-0xe05 | e05 | 84201 | 84197 | +4 | repnoise |
| full-s00-n9999-textlike | e09 | 1925 | 1921 | +4 | full-textlike |
| large-s02-n2097152-repnoise | e05 | 84201 | 84197 | +4 | large-repnoise |
| r1-mixed-128k | e09 | 32711 | 32707 | +4 | readj1-mixed |
| wa-s00-wa1.5m | e09 | 598895 | 598891 | +4 | wa-plist |
| cache-s06-n786432-repnoise-0xe05 | e05 | 11261 | 11258 | +3 | repnoise |
| cache-s06-n786432-repnoise-0xe09 | e09 | 11261 | 11258 | +3 | repnoise |
| cache-s15-n2097152-repnoise-0xe09 | e09 | 35564 | 35561 | +3 | repnoise |
| cache-s24-n262144-repnoise-0xe05 | e05 | 67574 | 67571 | +3 | repnoise |
| cache-s24-n262144-repnoise-0xe09 | e09 | 67574 | 67571 | +3 | repnoise |
| cache-s31-n1048576-repnoise-0xe05 | e05 | 13753 | 13750 | +3 | repnoise |
| cache-s31-n1048576-repnoise-0xe09 | e09 | 13753 | 13750 | +3 | repnoise |
| cache-s54-n2097152-repnoise-0xe09 | e09 | 35480 | 35477 | +3 | repnoise |
| cache-s72-n786432-repnoise-0xe05 | e05 | 11336 | 11333 | +3 | repnoise |
| cache-s72-n786432-repnoise-0xe09 | e09 | 11336 | 11333 | +3 | repnoise |
| full-s00-n256-sparse | e01 | 55 | 52 | +3 | full-sparse |
| r1-dense-256k | e01 | 132349 | 132346 | +3 | readj1-dense |
| tierA-W-translation | e05 | 13632 | 13629 | +3 | TierA-W |
| tierA-W-translation | e09 | 13587 | 13584 | +3 | TierA-W |
| wa-s00-wa200k | e09 | 82268 | 82265 | +3 | wa-plist |
| wa-s00-wa300k | e09 | 139589 | 139586 | +3 | wa-plist |
| wa-s00-wa500k | e09 | 216953 | 216950 | +3 | wa-plist |
| cache-s05-n1048576-repnoise-0xe05 | e05 | 25917 | 25915 | +2 | repnoise |
| cache-s05-n1048576-repnoise-0xe09 | e09 | 25917 | 25915 | +2 | repnoise |
| cache-s18-n1048576-repnoise-0xe05 | e05 | 10707 | 10705 | +2 | repnoise |
| cache-s18-n1048576-repnoise-0xe09 | e09 | 10707 | 10705 | +2 | repnoise |
| cache-s19-n786432-repnoise-0xe05 | e05 | 23509 | 23507 | +2 | repnoise |
| cache-s19-n786432-repnoise-0xe09 | e09 | 23509 | 23507 | +2 | repnoise |
| cache-s28-n2097152-repnoise-0xe05 | e05 | 20193 | 20191 | +2 | repnoise |
| cache-s28-n2097152-repnoise-0xe09 | e09 | 20193 | 20191 | +2 | repnoise |
| cache-s32-n786432-repnoise-0xe05 | e05 | 72339 | 72337 | +2 | repnoise |
| cache-s32-n786432-repnoise-0xe09 | e09 | 72339 | 72337 | +2 | repnoise |
| cache-s33-n786432-repnoise-0xe09 | e09 | 23504 | 23502 | +2 | repnoise |
| cache-s43-n1048576-repnoise-0xe05 | e05 | 25783 | 25781 | +2 | repnoise |
| cache-s43-n1048576-repnoise-0xe09 | e09 | 25783 | 25781 | +2 | repnoise |
| cache-s44-n1048576-repnoise-0xe05 | e05 | 74687 | 74685 | +2 | repnoise |
| cache-s44-n1048576-repnoise-0xe09 | e09 | 74687 | 74685 | +2 | repnoise |
| cache-s48-n524288-repnoise-0xe05 | e05 | 8928 | 8926 | +2 | repnoise |
| cache-s48-n524288-repnoise-0xe09 | e09 | 8928 | 8926 | +2 | repnoise |
| cache-s56-n1048576-repnoise-0xe05 | e05 | 13697 | 13695 | +2 | repnoise |
| cache-s56-n1048576-repnoise-0xe09 | e09 | 13697 | 13695 | +2 | repnoise |
| cache-s57-n1048576-repnoise-0xe05 | e05 | 13562 | 13560 | +2 | repnoise |
| cache-s57-n1048576-repnoise-0xe09 | e09 | 13562 | 13560 | +2 | repnoise |
| cache-s58-n786432-repnoise-0xe05 | e05 | 11305 | 11303 | +2 | repnoise |
| cache-s58-n786432-repnoise-0xe09 | e09 | 11305 | 11303 | +2 | repnoise |
| cache-s60-n524288-repnoise-0xe09 | e09 | 8914 | 8912 | +2 | repnoise |
| cache-s68-n2097152-repnoise-0xe09 | e09 | 35530 | 35528 | +2 | repnoise |
| cache-s71-n786432-repnoise-0xe05 | e05 | 23447 | 23445 | +2 | repnoise |
| cache-s71-n786432-repnoise-0xe09 | e09 | 23447 | 23445 | +2 | repnoise |
| cache-s73-n524288-repnoise-0xe05 | e05 | 69883 | 69881 | +2 | repnoise |
| cache-s73-n524288-repnoise-0xe09 | e09 | 69883 | 69881 | +2 | repnoise |
| cache-s75-n262144-repnoise-0xe05 | e05 | 3493 | 3491 | +2 | repnoise |
| cache-s75-n262144-repnoise-0xe09 | e09 | 3493 | 3491 | +2 | repnoise |
| full-s01-n255-sparse | e01 | 50 | 48 | +2 | full-sparse |
| full-s01-n4097-textlike | e09 | 881 | 879 | +2 | full-textlike |
| full-s01-n9999-sparse | e05 | 569 | 567 | +2 | full-sparse |
| full-s01-n9999-sparse | e09 | 569 | 567 | +2 | full-sparse |
| rw00 | e09 | 26132 | 26130 | +2 | rw-webarchive |
| rw01 | e09 | 28653 | 28651 | +2 | rw-bin-ls |
| rw04 | e05 | 309403 | 309401 | +2 | rw-lzmesh_enc.c |
| wa-s00-wa300k | e05 | 139808 | 139806 | +2 | wa-plist |
| cache-s09-n524288-repnoise-0xe05 | e05 | 69833 | 69832 | +1 | repnoise |
| cache-s09-n524288-repnoise-0xe09 | e09 | 69833 | 69832 | +1 | repnoise |
| cache-s11-n262144-repnoise-0xe05 | e05 | 67541 | 67540 | +1 | repnoise |
| cache-s17-n1048576-repnoise-0xe05 | e05 | 10671 | 10670 | +1 | repnoise |
| cache-s17-n1048576-repnoise-0xe09 | e09 | 10671 | 10670 | +1 | repnoise |
| cache-s20-n786432-repnoise-0xe05 | e05 | 11248 | 11247 | +1 | repnoise |
| cache-s20-n786432-repnoise-0xe09 | e09 | 11248 | 11247 | +1 | repnoise |
| cache-s36-n262144-repnoise-0xe05 | e05 | 6539 | 6538 | +1 | repnoise |
| cache-s36-n262144-repnoise-0xe09 | e09 | 6539 | 6538 | +1 | repnoise |
| cache-s47-n524288-repnoise-0xe05 | e05 | 69854 | 69853 | +1 | repnoise |
| cache-s47-n524288-repnoise-0xe09 | e09 | 69854 | 69853 | +1 | repnoise |
| cache-s50-n262144-repnoise-0xe05 | e05 | 67594 | 67593 | +1 | repnoise |
| cache-s50-n262144-repnoise-0xe09 | e09 | 67594 | 67593 | +1 | repnoise |
| cache-s69-n1048576-repnoise-0xe05 | e05 | 74624 | 74623 | +1 | repnoise |
| cache-s69-n1048576-repnoise-0xe09 | e09 | 74624 | 74623 | +1 | repnoise |
| full-s00-n9999-textlike | e05 | 1921 | 1920 | +1 | full-textlike |
| rw04 | e09 | 304751 | 304750 | +1 | rw-lzmesh_enc.c |
| rw05 | e05 | 16738 | 16737 | +1 | rw-battery.py |
| tierA-W-webarchive | e09 | 59984 | 59983 | +1 | TierA-W |
| wa-s00-wa1m | e09 | 431412 | 431411 | +1 | wa-plist |
| wa-s01-wa300k | e05 | 140308 | 140307 | +1 | wa-plist |
| wa-s01-wa500k | e09 | 217258 | 217257 | +1 | wa-plist |

## WT remaining violations (226)

### WT remaining (226)

| cell | level | ours | Apple | delta | corpus class |
|---|---|---|---|---|---|
| mt-mt-per7-8m+ | e01 | 6303856 | 35 | +6303821 | MTgen-per7 |
| mt-mt-per7-8m+ | e05 | 6303856 | 35 | +6303821 | MTgen-per7 |
| mt-mt-per7-8m+ | e09 | 6303856 | 35 | +6303821 | MTgen-per7 |
| mt-mt-mix8m+64k | e00 | 7183515 | 7172490 | +11025 | MTgen-mix8m+64k |
| waraw-s04-wril128 | e01 | 288627 | 283549 | +5078 | waraw-il128 |
| tierA-M-000002 | e01 | 19016 | 14930 | +4086 | TierA-M |
| waraw-s07-wrtwq311 | e05 | 1656746 | 1654590 | +2156 | waraw-twq311 |
| waraw-s00-wrraw4 | e01 | 670977 | 668860 | +2117 | waraw-aw4 |
| wa-s00-wa500k | e01 | 221202 | 219240 | +1962 | wa-plist |
| waraw-s05-wrraw0 | e01 | 672247 | 670478 | +1769 | waraw-aw0 |
| waraw-s06-wrraw0 | e01 | 669426 | 667893 | +1533 | waraw-aw0 |
| waraw-s03-wrtwq211 | e05 | 1425098 | 1423618 | +1480 | waraw-twq211 |
| waraw-s02-wril540 | e01 | 196326 | 194855 | +1471 | waraw-il540 |
| waraw-s03-wrtwq212 | e05 | 1465171 | 1463714 | +1457 | waraw-twq212 |
| waraw-s01-wrtwq211b | e00 | 7997155 | 7995868 | +1287 | waraw-twq211b |
| waraw-s01-wrtwq311 | e00 | 6686155 | 6684874 | +1281 | waraw-twq311 |
| wa-s00-wa200k | e01 | 84697 | 83457 | +1240 | wa-plist |
| waraw-s01-wrraw0 | e01 | 670659 | 669456 | +1203 | waraw-aw0 |
| waraw-s06-wrtwq311 | e05 | 1969794 | 1968615 | +1179 | waraw-twq311 |
| waraw-s06-wrtwq311 | e00 | 6705639 | 6704470 | +1169 | waraw-twq311 |
| waraw-s05-wril60j | e01 | 213880 | 212725 | +1155 | waraw-il60j |
| waraw-s02-wrraw0 | e01 | 668964 | 667819 | +1145 | waraw-aw0 |
| waraw-s03-wrtwq211b | e05 | 1599633 | 1598495 | +1138 | waraw-twq211b |
| wa-s00-wa750k | e01 | 302912 | 301847 | +1065 | wa-plist |
| waraw-s07-wrtwq311 | e09 | 1041408 | 1040373 | +1035 | waraw-twq311 |
| waraw-s04-wril450 | e01 | 231346 | 230433 | +913 | waraw-il450 |
| waraw-s02-wrtwq211b | e05 | 2644644 | 2643745 | +899 | waraw-twq211b |
| waraw-s07-wril128 | e01 | 284931 | 284096 | +835 | waraw-il128 |
| waraw-s02-wril450 | e01 | 230913 | 230125 | +788 | waraw-il450 |
| waraw-s04-wrtwq211b | e09 | 1494634 | 1493860 | +774 | waraw-twq211b |
| waraw-s01-wril450 | e01 | 230977 | 230232 | +745 | waraw-il450 |
| waraw-s03-wrraw2 | e01 | 1330861 | 1330119 | +742 | waraw-aw2 |
| waraw-s04-wrtwq211b | e00 | 8026937 | 8026195 | +742 | waraw-twq211b |
| waraw-s02-wrtwq211b | e09 | 1700798 | 1700069 | +729 | waraw-twq211b |
| waraw-s02-wrtwq211 | e09 | 1497514 | 1496802 | +712 | waraw-twq211 |
| waraw-s02-wrtwq211 | e05 | 2246938 | 2246249 | +689 | waraw-twq211 |
| waraw-s04-wrtwq211 | e09 | 1329764 | 1329079 | +685 | waraw-twq211 |
| waraw-s03-wrh10bal | e00 | 7093496 | 7092820 | +676 | waraw-h10bal |
| waraw-s06-wrh10bal | e00 | 7096263 | 7095588 | +675 | waraw-h10bal |
| waraw-s04-wrtwq211 | e00 | 6688938 | 6688267 | +671 | waraw-twq211 |
| waraw-s02-wrtwq311 | e09 | 1166654 | 1165989 | +665 | waraw-twq311 |
| waraw-s03-wrtwq211 | e09 | 978035 | 977371 | +664 | waraw-twq211 |
| waraw-s02-wrhtml8m | e00 | 5589815 | 5589152 | +663 | waraw-html8m |
| waraw-s07-wrraw3 | e01 | 666627 | 665966 | +661 | waraw-aw3 |
| waraw-s03-wrtwq311 | e09 | 1332519 | 1331861 | +658 | waraw-twq311 |
| waraw-s07-wril450 | e01 | 230723 | 230066 | +657 | waraw-il450 |
| waraw-s04-wrtwq212 | e05 | 2274602 | 2273948 | +654 | waraw-twq212 |
| waraw-s03-wrtwq211b | e09 | 1048391 | 1047747 | +644 | waraw-twq211b |
| waraw-s06-wrtwq211b | e00 | 8030144 | 8029509 | +635 | waraw-twq211b |
| waraw-s06-wrtwq311 | e09 | 1392022 | 1391390 | +632 | waraw-twq311 |
| wa-s01-wa750k | e01 | 302620 | 301990 | +630 | wa-plist |
| waraw-s03-wrraw0 | e01 | 668219 | 667618 | +601 | waraw-aw0 |
| waraw-s02-wrtwq212 | e05 | 2257885 | 2257295 | +590 | waraw-twq212 |
| waraw-s02-wrtwq311 | e05 | 1676206 | 1675649 | +557 | waraw-twq311 |
| waraw-s00-wrtwq311 | e09 | 1600080 | 1599526 | +554 | waraw-twq311 |
| waraw-s06-wrraw3 | e01 | 666794 | 666246 | +548 | waraw-aw3 |
| waraw-s04-wrtwq311 | e09 | 1376461 | 1375936 | +525 | waraw-twq311 |
| waraw-s06-wrtwq211 | e09 | 1350027 | 1349508 | +519 | waraw-twq211 |
| waraw-s06-wrtwq211b | e05 | 2358992 | 2358509 | +483 | waraw-twq211b |
| waraw-s07-wril370 | e01 | 241561 | 241086 | +475 | waraw-il370 |
| waraw-s06-wrtwq211 | e05 | 2019857 | 2019383 | +474 | waraw-twq211 |
| cache-s59-n2097152-alphabet-0xe01 | e01 | 622697 | 622227 | +470 | alphabet |
| waraw-s00-wrtwq311 | e05 | 2066640 | 2066170 | +470 | waraw-twq311 |
| waraw-s07-wrtwq211b | e09 | 1114212 | 1113748 | +464 | waraw-twq211b |
| waraw-s05-wrtwq211b | e05 | 2458706 | 2458267 | +439 | waraw-twq211b |
| waraw-s04-wril370 | e01 | 240503 | 240070 | +433 | waraw-il370 |
| waraw-s01-wrtwq311 | e05 | 2089680 | 2089260 | +420 | waraw-twq311 |
| waraw-s05-wrtwq211 | e05 | 2104063 | 2103644 | +419 | waraw-twq211 |
| mt-mt-text16m | e00 | 9265252 | 9264835 | +417 | MTgen-text16m |
| waraw-s07-wrtwq211 | e09 | 1028655 | 1028249 | +406 | waraw-twq211 |
| waraw-s05-wril370 | e01 | 242035 | 241635 | +400 | waraw-il370 |
| waraw-s00-wril450 | e01 | 230691 | 230308 | +383 | waraw-il450 |
| waraw-s05-wrtwq311 | e09 | 1337582 | 1337199 | +383 | waraw-twq311 |
| waraw-s02-wrtwq212 | e09 | 1563953 | 1563584 | +369 | waraw-twq212 |
| waraw-s03-wril450 | e01 | 230457 | 230088 | +369 | waraw-il450 |
| waraw-s00-wrtwq211 | e09 | 1552028 | 1551666 | +362 | waraw-twq211 |
| waraw-s01-wrtwq211 | e05 | 2440367 | 2440027 | +340 | waraw-twq211 |
| waraw-s01-wrtwq211b | e05 | 2884167 | 2883828 | +339 | waraw-twq211b |
| waraw-s07-wrtwq212 | e05 | 1589645 | 1589306 | +339 | waraw-twq212 |
| waraw-s03-wrtwq211b | e00 | 8026403 | 8026071 | +332 | waraw-twq211b |
| waraw-s00-wril370 | e01 | 242248 | 241924 | +324 | waraw-il370 |
| waraw-s01-wrtwq311 | e09 | 1619076 | 1618758 | +318 | waraw-twq311 |
| waraw-s05-wrtwq212 | e05 | 2001751 | 2001434 | +317 | waraw-twq212 |
| waraw-s00-wrtwq211b | e00 | 7997397 | 7997087 | +310 | waraw-twq211b |
| waraw-s02-wrtwq211b | e00 | 8018219 | 8017918 | +301 | waraw-twq211b |
| waraw-s06-wrtwq211b | e09 | 1522499 | 1522206 | +293 | waraw-twq211b |
| waraw-s00-wrtwq212 | e00 | 6601831 | 6601542 | +289 | waraw-twq212 |
| wa-s01-wa500k | e01 | 221115 | 220829 | +286 | wa-plist |
| waraw-s04-wrtwq212 | e00 | 6628530 | 6628244 | +286 | waraw-twq212 |
| waraw-s02-wril370 | e01 | 241082 | 240799 | +283 | waraw-il370 |
| waraw-s05-wrtwq212 | e00 | 6574618 | 6574337 | +281 | waraw-twq212 |
| waraw-s04-wrtwq311 | e05 | 1955177 | 1954900 | +277 | waraw-twq311 |
| waraw-s01-wrtwq212 | e00 | 6597011 | 6596735 | +276 | waraw-twq212 |
| waraw-s06-wril450 | e01 | 230634 | 230359 | +275 | waraw-il450 |
| waraw-s00-wrtwq311 | e00 | 6680994 | 6680720 | +274 | waraw-twq311 |
| waraw-s01-wrtwq211 | e00 | 6663699 | 6663425 | +274 | waraw-twq211 |
| waraw-s03-wrtwq311 | e00 | 6705616 | 6705342 | +274 | waraw-twq311 |
| waraw-s05-wrtwq311 | e00 | 6650790 | 6650521 | +269 | waraw-twq311 |
| waraw-s00-wrtwq211 | e05 | 2128043 | 2127777 | +266 | waraw-twq211 |
| waraw-s07-wrtwq212 | e00 | 6569504 | 6569239 | +265 | waraw-twq212 |
| waraw-s02-wrtwq212 | e00 | 6627465 | 6627201 | +264 | waraw-twq212 |
| waraw-s07-wrtwq212 | e09 | 1065284 | 1065021 | +263 | waraw-twq212 |
| waraw-s00-wrtwq212 | e05 | 2299707 | 2299445 | +262 | waraw-twq212 |
| waraw-s03-wrtwq211 | e00 | 6688544 | 6688283 | +261 | waraw-twq211 |
| waraw-s05-wrtwq211b | e00 | 7962553 | 7962293 | +260 | waraw-twq211b |
| waraw-s05-wrtwq212 | e09 | 1417696 | 1417438 | +258 | waraw-twq212 |
| waraw-s05-wrtwq211 | e00 | 6635563 | 6635312 | +251 | waraw-twq211 |
| mt-mt-per7-8m+ | e00 | 3007948 | 3007698 | +250 | MTgen-per7 |
| waraw-s01-wril370 | e01 | 243814 | 243566 | +248 | waraw-il370 |
| waraw-s00-wrtwq211 | e00 | 6664687 | 6664440 | +247 | waraw-twq211 |
| waraw-s02-wrtwq211 | e00 | 6682168 | 6681926 | +242 | waraw-twq211 |
| waraw-s01-wrtwq211 | e09 | 1874340 | 1874107 | +233 | waraw-twq211 |
| waraw-s01-wrtwq211b | e09 | 2175342 | 2175113 | +229 | waraw-twq211b |
| waraw-s07-wrtwq211 | e00 | 6631352 | 6631123 | +229 | waraw-twq211 |
| waraw-s00-wrtwq211b | e09 | 1775565 | 1775339 | +226 | waraw-twq211b |
| waraw-s06-wrtwq212 | e00 | 6631049 | 6630828 | +221 | waraw-twq212 |
| waraw-s06-wrtwq212 | e09 | 1736081 | 1735860 | +221 | waraw-twq212 |
| waraw-s07-wrhtml8m | e00 | 5592968 | 5592751 | +217 | waraw-html8m |
| waraw-s07-wrtwq211b | e00 | 7958019 | 7957802 | +217 | waraw-twq211b |
| waraw-s04-wrtwq311 | e00 | 6704173 | 6703972 | +201 | waraw-twq311 |
| waraw-s06-wrtwq211 | e00 | 6691238 | 6691042 | +196 | waraw-twq211 |
| waraw-s04-wrtwq212 | e09 | 1721761 | 1721570 | +191 | waraw-twq212 |
| waraw-s02-wrtwq311 | e00 | 6693834 | 6693647 | +187 | waraw-twq311 |
| waraw-s06-wrtwq212 | e05 | 2290804 | 2290617 | +187 | waraw-twq212 |
| rw07 | e05 | 1060043 | 1059860 | +183 | rw-pdf |
| waraw-s04-wrtwq211 | e05 | 1986840 | 1986661 | +179 | waraw-twq211 |
| waraw-s04-wrh10bal | e00 | 7093678 | 7093506 | +172 | waraw-h10bal |
| waraw-s01-wrtwq212 | e09 | 1940785 | 1940614 | +171 | waraw-twq212 |
| waraw-s07-wril60j | e01 | 212950 | 212781 | +169 | waraw-il60j |
| mt-mt-text8m+1 | e00 | 4632935 | 4632768 | +167 | MTgen-text8m+1 |
| waraw-s00-wrtwq212 | e09 | 1732568 | 1732410 | +158 | waraw-twq212 |
| mt-mt-text8m | e00 | 4632225 | 4632083 | +142 | MTgen-text8m |
| waraw-s05-wrtwq211 | e09 | 1497094 | 1496955 | +139 | waraw-twq211 |
| waraw-s03-wrtwq212 | e00 | 6631048 | 6630913 | +135 | waraw-twq212 |
| waraw-s03-wrtwq212 | e09 | 1025753 | 1025618 | +135 | waraw-twq212 |
| waraw-s07-wrtwq211b | e05 | 1962766 | 1962639 | +127 | waraw-twq211b |
| waraw-s03-wrhtml8m | e00 | 5590309 | 5590183 | +126 | waraw-html8m |
| waraw-s07-wrtwq211 | e05 | 1701309 | 1701183 | +126 | waraw-twq211 |
| waraw-s01-wrh10bal | e00 | 7093774 | 7093667 | +107 | waraw-h10bal |
| waraw-s03-wril370 | e01 | 242887 | 242781 | +106 | waraw-il370 |
| waraw-s07-wrtwq311 | e00 | 6648731 | 6648632 | +99 | waraw-twq311 |
| full-s00-n16384-sparse | e01 | 1079 | 985 | +94 | full-sparse |
| waraw-s05-wrtwq211b | e09 | 1696349 | 1696274 | +75 | waraw-twq211b |
| waraw-s05-wrtwq311 | e05 | 1843163 | 1843097 | +66 | waraw-twq311 |
| waraw-s00-wrtwq211b | e05 | 2499490 | 2499425 | +65 | waraw-twq211b |
| full-s01-n9999-sparse | e01 | 667 | 610 | +57 | full-sparse |
| cache-s33-n786432-repnoise-0xe05 | e05 | 23557 | 23502 | +55 | repnoise |
| tierA-W-webarchive | e05 | 60066 | 60033 | +33 | TierA-W |
| waraw-s03-wrtwq311 | e05 | 1829506 | 1829474 | +32 | waraw-twq311 |
| full-s00-n1024-sparse | e01 | 124 | 104 | +20 | full-sparse |
| mt-mt-rand8m+1 | e00 | 8388635 | 8388615 | +20 | MTgen-rand8m+1 |
| mt-mt-rand8m+1 | e01 | 8388635 | 8388615 | +20 | MTgen-rand8m+1 |
| mt-mt-rand8m+1 | e05 | 8388635 | 8388615 | +20 | MTgen-rand8m+1 |
| mt-mt-rand8m+1 | e09 | 8388635 | 8388615 | +20 | MTgen-rand8m+1 |
| full-s01-n1000-sparse | e01 | 122 | 107 | +15 | full-sparse |
| mt-mt-rand8m | e00 | 8388629 | 8388614 | +15 | MTgen-rand8m |
| mt-mt-rand8m | e01 | 8388629 | 8388614 | +15 | MTgen-rand8m |
| mt-mt-rand8m | e05 | 8388629 | 8388614 | +15 | MTgen-rand8m |
| mt-mt-rand8m | e09 | 8388629 | 8388614 | +15 | MTgen-rand8m |
| rw05 | e09 | 16645 | 16639 | +6 | rw-battery.py |
| wa-s00-wa500k | e05 | 216973 | 216968 | +5 | wa-plist |
| cache-s02-n2097152-repnoise-0xe05 | e05 | 84201 | 84197 | +4 | repnoise |
| large-s02-n2097152-repnoise | e05 | 84201 | 84197 | +4 | large-repnoise |
| tierA-W-rawhtml | e09 | 83060 | 83056 | +4 | TierA-W |
| cache-s06-n786432-repnoise-0xe05 | e05 | 11261 | 11258 | +3 | repnoise |
| cache-s06-n786432-repnoise-0xe09 | e09 | 11261 | 11258 | +3 | repnoise |
| cache-s24-n262144-repnoise-0xe05 | e05 | 67574 | 67571 | +3 | repnoise |
| cache-s24-n262144-repnoise-0xe09 | e09 | 67574 | 67571 | +3 | repnoise |
| cache-s31-n1048576-repnoise-0xe05 | e05 | 13753 | 13750 | +3 | repnoise |
| cache-s31-n1048576-repnoise-0xe09 | e09 | 13753 | 13750 | +3 | repnoise |
| full-s00-n256-sparse | e01 | 55 | 52 | +3 | full-sparse |
| full-s00-n9999-textlike | e09 | 1924 | 1921 | +3 | full-textlike |
| tierA-W-translation | e09 | 13587 | 13584 | +3 | TierA-W |
| wa-s00-wa750k | e09 | 301186 | 301183 | +3 | wa-plist |
| wa-s01-wa1m | e05 | 430787 | 430784 | +3 | wa-plist |
| cache-s02-n2097152-repnoise-0xe09 | e09 | 84195 | 84193 | +2 | repnoise |
| cache-s05-n1048576-repnoise-0xe05 | e05 | 25917 | 25915 | +2 | repnoise |
| cache-s05-n1048576-repnoise-0xe09 | e09 | 25917 | 25915 | +2 | repnoise |
| cache-s15-n2097152-repnoise-0xe09 | e09 | 35563 | 35561 | +2 | repnoise |
| cache-s18-n1048576-repnoise-0xe05 | e05 | 10707 | 10705 | +2 | repnoise |
| cache-s18-n1048576-repnoise-0xe09 | e09 | 10707 | 10705 | +2 | repnoise |
| cache-s19-n786432-repnoise-0xe05 | e05 | 23509 | 23507 | +2 | repnoise |
| cache-s19-n786432-repnoise-0xe09 | e09 | 23509 | 23507 | +2 | repnoise |
| cache-s28-n2097152-repnoise-0xe05 | e05 | 20193 | 20191 | +2 | repnoise |
| cache-s28-n2097152-repnoise-0xe09 | e09 | 20193 | 20191 | +2 | repnoise |
| cache-s32-n786432-repnoise-0xe05 | e05 | 72339 | 72337 | +2 | repnoise |
| cache-s32-n786432-repnoise-0xe09 | e09 | 72339 | 72337 | +2 | repnoise |
| cache-s54-n2097152-repnoise-0xe09 | e09 | 35479 | 35477 | +2 | repnoise |
| cache-s60-n524288-repnoise-0xe09 | e09 | 8914 | 8912 | +2 | repnoise |
| cache-s68-n2097152-repnoise-0xe09 | e09 | 35530 | 35528 | +2 | repnoise |
| cache-s72-n786432-repnoise-0xe05 | e05 | 11335 | 11333 | +2 | repnoise |
| cache-s72-n786432-repnoise-0xe09 | e09 | 11335 | 11333 | +2 | repnoise |
| cache-s73-n524288-repnoise-0xe05 | e05 | 69883 | 69881 | +2 | repnoise |
| cache-s73-n524288-repnoise-0xe09 | e09 | 69883 | 69881 | +2 | repnoise |
| full-s01-n255-sparse | e01 | 50 | 48 | +2 | full-sparse |
| large-s02-n2097152-repnoise | e09 | 84195 | 84193 | +2 | large-repnoise |
| r1-mixed-128k | e09 | 32709 | 32707 | +2 | readj1-mixed |
| wa-s00-wa200k | e09 | 82267 | 82265 | +2 | wa-plist |
| wa-s01-wa1m | e09 | 430362 | 430360 | +2 | wa-plist |
| cache-s09-n524288-repnoise-0xe05 | e05 | 69833 | 69832 | +1 | repnoise |
| cache-s09-n524288-repnoise-0xe09 | e09 | 69833 | 69832 | +1 | repnoise |
| cache-s11-n262144-repnoise-0xe05 | e05 | 67541 | 67540 | +1 | repnoise |
| cache-s33-n786432-repnoise-0xe09 | e09 | 23503 | 23502 | +1 | repnoise |
| cache-s36-n262144-repnoise-0xe05 | e05 | 6539 | 6538 | +1 | repnoise |
| cache-s36-n262144-repnoise-0xe09 | e09 | 6539 | 6538 | +1 | repnoise |
| cache-s43-n1048576-repnoise-0xe05 | e05 | 25782 | 25781 | +1 | repnoise |
| cache-s43-n1048576-repnoise-0xe09 | e09 | 25782 | 25781 | +1 | repnoise |
| cache-s47-n524288-repnoise-0xe05 | e05 | 69854 | 69853 | +1 | repnoise |
| cache-s47-n524288-repnoise-0xe09 | e09 | 69854 | 69853 | +1 | repnoise |
| cache-s48-n524288-repnoise-0xe05 | e05 | 8927 | 8926 | +1 | repnoise |
| cache-s48-n524288-repnoise-0xe09 | e09 | 8927 | 8926 | +1 | repnoise |
| cache-s56-n1048576-repnoise-0xe05 | e05 | 13696 | 13695 | +1 | repnoise |
| cache-s56-n1048576-repnoise-0xe09 | e09 | 13696 | 13695 | +1 | repnoise |
| cache-s58-n786432-repnoise-0xe05 | e05 | 11304 | 11303 | +1 | repnoise |
| cache-s58-n786432-repnoise-0xe09 | e09 | 11304 | 11303 | +1 | repnoise |
| full-s00-n9999-textlike | e05 | 1921 | 1920 | +1 | full-textlike |
| full-s01-n4097-textlike | e09 | 880 | 879 | +1 | full-textlike |
| full-s01-n9999-sparse | e05 | 568 | 567 | +1 | full-sparse |
| full-s01-n9999-sparse | e09 | 568 | 567 | +1 | full-sparse |
| rw00 | e09 | 26131 | 26130 | +1 | rw-webarchive |
| rw01 | e09 | 28652 | 28651 | +1 | rw-bin-ls |
| tierA-W-translation | e05 | 13630 | 13629 | +1 | TierA-W |
| tierA-W-webarchive | e09 | 59984 | 59983 | +1 | TierA-W |
| wa-s00-wa300k | e05 | 139807 | 139806 | +1 | wa-plist |
| wa-s00-wa300k | e09 | 139587 | 139586 | +1 | wa-plist |
| wa-s00-wa500k | e09 | 216951 | 216950 | +1 | wa-plist |


READJ3DONE violsfound=252 violsfixed=26 remaining=226:[mt/mt-mt-per7-8m+/e01,mt/mt-mt-per7-8m+/e05,mt/mt-mt-per7-8m+/e09,mt/mt-mt-mix8m+64k/e00,waraw/waraw-s04-wril128/e01,tierA/tierA-M-000002/e01,waraw/waraw-s07-wrtwq311/e05,waraw/waraw-s00-wrraw4/e01,wa/wa-s00-wa500k/e01,waraw/waraw-s05-wrraw0/e01,waraw/waraw-s06-wrraw0/e01,waraw/waraw-s03-wrtwq211/e05,waraw/waraw-s02-wril540/e01,waraw/waraw-s03-wrtwq212/e05,waraw/waraw-s01-wrtwq211b/e00,waraw/waraw-s01-wrtwq311/e00,wa/wa-s00-wa200k/e01,waraw/waraw-s01-wrraw0/e01,waraw/waraw-s06-wrtwq311/e05,waraw/waraw-s06-wrtwq311/e00,waraw/waraw-s05-wril60j/e01,waraw/waraw-s02-wrraw0/e01,waraw/waraw-s03-wrtwq211b/e05,wa/wa-s00-wa750k/e01,waraw/waraw-s07-wrtwq311/e09,waraw/waraw-s04-wril450/e01,waraw/waraw-s02-wrtwq211b/e05,waraw/waraw-s07-wril128/e01,waraw/waraw-s02-wril450/e01,waraw/waraw-s04-wrtwq211b/e09,waraw/waraw-s01-wril450/e01,waraw/waraw-s03-wrraw2/e01,waraw/waraw-s04-wrtwq211b/e00,waraw/waraw-s02-wrtwq211b/e09,waraw/waraw-s02-wrtwq211/e09,waraw/waraw-s02-wrtwq211/e05,waraw/waraw-s04-wrtwq211/e09,waraw/waraw-s03-wrh10bal/e00,waraw/waraw-s06-wrh10bal/e00,waraw/waraw-s04-wrtwq211/e00,waraw/waraw-s02-wrtwq311/e09,waraw/waraw-s03-wrtwq211/e09,waraw/waraw-s02-wrhtml8m/e00,waraw/waraw-s07-wrraw3/e01,waraw/waraw-s03-wrtwq311/e09,waraw/waraw-s07-wril450/e01,waraw/waraw-s04-wrtwq212/e05,waraw/waraw-s03-wrtwq211b/e09,waraw/waraw-s06-wrtwq211b/e00,waraw/waraw-s06-wrtwq311/e09,wa/wa-s01-wa750k/e01,waraw/waraw-s03-wrraw0/e01,waraw/waraw-s02-wrtwq212/e05,waraw/waraw-s02-wrtwq311/e05,waraw/waraw-s00-wrtwq311/e09,waraw/waraw-s06-wrraw3/e01,waraw/waraw-s04-wrtwq311/e09,waraw/waraw-s06-wrtwq211/e09,waraw/waraw-s06-wrtwq211b/e05,waraw/waraw-s07-wril370/e01,waraw/waraw-s06-wrtwq211/e05,cache383/cache-s59-n2097152-alphabet-0xe01/e01,waraw/waraw-s00-wrtwq311/e05,waraw/waraw-s07-wrtwq211b/e09,waraw/waraw-s05-wrtwq211b/e05,waraw/waraw-s04-wril370/e01,waraw/waraw-s01-wrtwq311/e05,waraw/waraw-s05-wrtwq211/e05,mt/mt-mt-text16m/e00,waraw/waraw-s07-wrtwq211/e09,waraw/waraw-s05-wril370/e01,waraw/waraw-s00-wril450/e01,waraw/waraw-s05-wrtwq311/e09,waraw/waraw-s02-wrtwq212/e09,waraw/waraw-s03-wril450/e01,waraw/waraw-s00-wrtwq211/e09,waraw/waraw-s01-wrtwq211/e05,waraw/waraw-s01-wrtwq211b/e05,waraw/waraw-s07-wrtwq212/e05,waraw/waraw-s03-wrtwq211b/e00,waraw/waraw-s00-wril370/e01,waraw/waraw-s01-wrtwq311/e09,waraw/waraw-s05-wrtwq212/e05,waraw/waraw-s00-wrtwq211b/e00,waraw/waraw-s02-wrtwq211b/e00,waraw/waraw-s06-wrtwq211b/e09,waraw/waraw-s00-wrtwq212/e00,wa/wa-s01-wa500k/e01,waraw/waraw-s04-wrtwq212/e00,waraw/waraw-s02-wril370/e01,waraw/waraw-s05-wrtwq212/e00,waraw/waraw-s04-wrtwq311/e05,waraw/waraw-s01-wrtwq212/e00,waraw/waraw-s06-wril450/e01,waraw/waraw-s00-wrtwq311/e00,waraw/waraw-s01-wrtwq211/e00,waraw/waraw-s03-wrtwq311/e00,waraw/waraw-s05-wrtwq311/e00,waraw/waraw-s00-wrtwq211/e05,waraw/waraw-s07-wrtwq212/e00,waraw/waraw-s02-wrtwq212/e00,waraw/waraw-s07-wrtwq212/e09,waraw/waraw-s00-wrtwq212/e05,waraw/waraw-s03-wrtwq211/e00,waraw/waraw-s05-wrtwq211b/e00,waraw/waraw-s05-wrtwq212/e09,waraw/waraw-s05-wrtwq211/e00,mt/mt-mt-per7-8m+/e00,waraw/waraw-s01-wril370/e01,waraw/waraw-s00-wrtwq211/e00,waraw/waraw-s02-wrtwq211/e00,waraw/waraw-s01-wrtwq211/e09,waraw/waraw-s01-wrtwq211b/e09,waraw/waraw-s07-wrtwq211/e00,waraw/waraw-s00-wrtwq211b/e09,waraw/waraw-s06-wrtwq212/e00,waraw/waraw-s06-wrtwq212/e09,waraw/waraw-s07-wrhtml8m/e00,waraw/waraw-s07-wrtwq211b/e00,waraw/waraw-s04-wrtwq311/e00,waraw/waraw-s06-wrtwq211/e00,waraw/waraw-s04-wrtwq212/e09,waraw/waraw-s02-wrtwq311/e00,waraw/waraw-s06-wrtwq212/e05,realworld/rw07/e05,waraw/waraw-s04-wrtwq211/e05,waraw/waraw-s04-wrh10bal/e00,waraw/waraw-s01-wrtwq212/e09,waraw/waraw-s07-wril60j/e01,mt/mt-mt-text8m+1/e00,waraw/waraw-s00-wrtwq212/e09,mt/mt-mt-text8m/e00,waraw/waraw-s05-wrtwq211/e09,waraw/waraw-s03-wrtwq212/e00,waraw/waraw-s03-wrtwq212/e09,waraw/waraw-s07-wrtwq211b/e05,waraw/waraw-s03-wrhtml8m/e00,waraw/waraw-s07-wrtwq211/e05,waraw/waraw-s01-wrh10bal/e00,waraw/waraw-s03-wril370/e01,waraw/waraw-s07-wrtwq311/e00,full/full-s00-n16384-sparse/e01,waraw/waraw-s05-wrtwq211b/e09,waraw/waraw-s05-wrtwq311/e05,waraw/waraw-s00-wrtwq211b/e05,full/full-s01-n9999-sparse/e01,cache383/cache-s33-n786432-repnoise-0xe05/e05,tierA/tierA-W-webarchive/e05,waraw/waraw-s03-wrtwq311/e05,full/full-s00-n1024-sparse/e01,mt/mt-mt-rand8m+1/e00,mt/mt-mt-rand8m+1/e01,mt/mt-mt-rand8m+1/e05,mt/mt-mt-rand8m+1/e09,full/full-s01-n1000-sparse/e01,mt/mt-mt-rand8m/e00,mt/mt-mt-rand8m/e01,mt/mt-mt-rand8m/e05,mt/mt-mt-rand8m/e09,realworld/rw05/e09,wa/wa-s00-wa500k/e05,cache383/cache-s02-n2097152-repnoise-0xe05/e05,large/large-s02-n2097152-repnoise/e05,tierA/tierA-W-rawhtml/e09,cache383/cache-s06-n786432-repnoise-0xe05/e05,cache383/cache-s06-n786432-repnoise-0xe09/e09,cache383/cache-s24-n262144-repnoise-0xe05/e05,cache383/cache-s24-n262144-repnoise-0xe09/e09,cache383/cache-s31-n1048576-repnoise-0xe05/e05,cache383/cache-s31-n1048576-repnoise-0xe09/e09,full/full-s00-n256-sparse/e01,full/full-s00-n9999-textlike/e09,tierA/tierA-W-translation/e09,wa/wa-s00-wa750k/e09,wa/wa-s01-wa1m/e05,cache383/cache-s02-n2097152-repnoise-0xe09/e09,cache383/cache-s05-n1048576-repnoise-0xe05/e05,cache383/cache-s05-n1048576-repnoise-0xe09/e09,cache383/cache-s15-n2097152-repnoise-0xe09/e09,cache383/cache-s18-n1048576-repnoise-0xe05/e05,cache383/cache-s18-n1048576-repnoise-0xe09/e09,cache383/cache-s19-n786432-repnoise-0xe05/e05,cache383/cache-s19-n786432-repnoise-0xe09/e09,cache383/cache-s28-n2097152-repnoise-0xe05/e05,cache383/cache-s28-n2097152-repnoise-0xe09/e09,cache383/cache-s32-n786432-repnoise-0xe05/e05,cache383/cache-s32-n786432-repnoise-0xe09/e09,cache383/cache-s54-n2097152-repnoise-0xe09/e09,cache383/cache-s60-n524288-repnoise-0xe09/e09,cache383/cache-s68-n2097152-repnoise-0xe09/e09,cache383/cache-s72-n786432-repnoise-0xe05/e05,cache383/cache-s72-n786432-repnoise-0xe09/e09,cache383/cache-s73-n524288-repnoise-0xe05/e05,cache383/cache-s73-n524288-repnoise-0xe09/e09,full/full-s01-n255-sparse/e01,large/large-s02-n2097152-repnoise/e09,readj1/r1-mixed-128k/e09,wa/wa-s00-wa200k/e09,wa/wa-s01-wa1m/e09,cache383/cache-s09-n524288-repnoise-0xe05/e05,cache383/cache-s09-n524288-repnoise-0xe09/e09,cache383/cache-s11-n262144-repnoise-0xe05/e05,cache383/cache-s33-n786432-repnoise-0xe09/e09,cache383/cache-s36-n262144-repnoise-0xe05/e05,cache383/cache-s36-n262144-repnoise-0xe09/e09,cache383/cache-s43-n1048576-repnoise-0xe05/e05,cache383/cache-s43-n1048576-repnoise-0xe09/e09,cache383/cache-s47-n524288-repnoise-0xe05/e05,cache383/cache-s47-n524288-repnoise-0xe09/e09,cache383/cache-s48-n524288-repnoise-0xe05/e05,cache383/cache-s48-n524288-repnoise-0xe09/e09,cache383/cache-s56-n1048576-repnoise-0xe05/e05,cache383/cache-s56-n1048576-repnoise-0xe09/e09,cache383/cache-s58-n786432-repnoise-0xe05/e05,cache383/cache-s58-n786432-repnoise-0xe09/e09,full/full-s00-n9999-textlike/e05,full/full-s01-n4097-textlike/e09,full/full-s01-n9999-sparse/e05,full/full-s01-n9999-sparse/e09,realworld/rw00/e09,realworld/rw01/e09,tierA/tierA-W-translation/e05,tierA/tierA-W-webarchive/e09,wa/wa-s00-wa300k/e05,wa/wa-s00-wa300k/e09,wa/wa-s00-wa500k/e09] cells=3139
