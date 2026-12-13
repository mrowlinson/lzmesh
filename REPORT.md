# FRESHHOLD — fresh disjoint holdout ≥300, small-alphabet families, common-case ABBA

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/freshhold/wt/r`, branch
  `lanes/freshhold` off `2e243bed8`. Scratch/TMPDIR:
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/freshhold/tmp-api-tmp/`
  (corpus, drivers, results under `work/`).
- Harness: evidence `batch_driver` (perfharness1-src), `dual --full` vs live
  Apple libcompression. FAIL = any `plen>alen` cell or decode break.
  Token-diff: scratch `tokdump` = forced-generic copy of `lzmesh_dec.c`
  (fast/eq replay legs disabled; decode output verified byte-identical to
  source per stream), parsegap method.

## Frozen manifest (committed before any gate ran)

- Manifest file: `FRESHHOLD-MANIFEST.tsv` (WT root), freeze commit
  **`2a16707927da7cef2d99603938f174434292108f`**, sha256
  `14462a29f8cab0df3e10e4539a76ba8747caf0666f793c334cb2187f492a6d65`.
  Driver manifest (`work/manifest.tsv`, tag/path/size) is the mechanical
  3-column projection. No code change was made before this freeze.
- 369 rows: **315 fresh real files (1260 cells)** + 54 small-alpha (216 cells).

| set | class | files | sources |
|---|---|---|---|
| fresh | macho | 75 | Xcode toolchain usr/bin + usr/lib dylibs, brew Cellar bin/lib |
| fresh | doc | 100 | ~/Projects sources/docs, Xcode SDK headers, brew share/doc |
| fresh | image | 50 | Xcode.app resources, ~/Projects assets, brew share |
| fresh | archive | 35 | ~/Projects zip/tar/7z/dmg (1 dmg), ~/Downloads |
| fresh | sqlite | 20 | SafariTP/AppSupport/Codex DBs (SQLite-header verified) |
| fresh | font | 20 | /Library/Fonts, Xcode.app, ~/Projects (not /System/Library/Fonts) |
| fresh | ml | 15 | ggml-vocab *.gguf (llama.cpp vendor), *.onnx exports — class prior set lacked |
| smallalpha | dna | 12 | generated-realistic (0 FASTA found on machine; GC~41%, N~1%, wrap 60–100) |
| smallalpha | hex | 12 | hexdump-C of real binaries at documented offsets |
| smallalpha | b64 | 12 | 6 found .pem/.crt + 6 base64(wrap76) of real files |
| smallalpha | bitmap | 18 | 1bpp threshold packs of real PNG/JPG (tiled), nonzero-masks + bitplanes of real files |

- Disjointness: assembler asserted every fresh source (resolved path) is
  absent from the census2 manifest (141 census rows, exact paths) and from
  heldout trees/tags — heldout source trees (`/bin`, `/usr/bin`, `/usr/lib`,
  `/System/Library/Fonts`, `/System/Library/CoreServices`, brew python3.14,
  `conversation_summaries.db`) and the 22 parsegap-bed basenames excluded
  by construction. The heldout 152-file manifest itself does not survive
  (scratch gone; only its REPORT in evidence), so exclusion is by exact
  census paths + heldout trees/tags, not by the lost file list.
- Corpus copies are symlink-free snapshots under scratch `work/corpus/`
  (474MB). 7 duplicate-content groups exist inside the fresh set (same
  bytes at two paths: erb_dec×2, DeepFilterNet2×2, DeepFilterNet3×2,
  cluewebextractor×2, first_party_sets×2, 2 sqlite triplets) — cells are
  counted as manifested; duplicates noted wherever they affect counts.
- Absent on machine (searched): FASTA (0), sparse images (0; 1 dmg found
  and included), ML weights in prior search form (*.mlmodel — gguf/onnx
  found in Projects vendor/export dirs instead).

## Result (numbers first)

- Pre-fix (tip `2e243bed8`, before any fix in this lane): fresh
  **49/1260 = 3.89%** viols, breaks 0 — between heldout pre-fix
  27/608 (4.44%) and post-round-1 15/608 (2.47%). Small-alpha pre-fix:
  7/216 (hex 5, bitmap 2, dna/b64 0).
- Fixes shipped (2 commits below): freshhold bed **56 → 48 viols, 0 new**
  (fresh-only 49 → 44 = 3.49%; small-alpha 7 → 4). Census2-subset gate:
  **564 cells viols 0**, plen diffs vs tip = 1 grew cell (vec-aae01big
  e05 33090→37876, still ≤ Apple by 287B). Heldout-bed6 spot (Braille×2,
  part1, part3, trimforce, Archive1): viols 0 retained.
  `make test` **ROOT-TEST-GREEN**; ASan+UBSan full fresh bed clean,
  plen identical to O2 build.
- Small-alpha regression hunt found a real FAIL: 3 hex e09 cells grew
  +35K..+66K vs base `1e1860c19` (fixfib probe aliasing, §Fixes) —
  restored byte-exact by the de-alias fix; final vs base has **0 new
  viols in every family** and hex Δplen max = 0.
- ABBA (tip vs base `1e1860c19`, interleaved): small bucket median
  **1.544×** (>1.3× must-decide triggered), mid 1.059×, large 1.579×.
  Resolution: small-kb gate made cheaper (single candidate, paired
  ship/tip 0.88–0.92) → derived ship/base small ≈1.42× (range
  1.36–1.42 across segments) with evidenced acceptance note (§ABBA).

## Fixes shipped (port/src/lzmesh_enc.c only)

1. `7638abef2` **De-alias fixfib small-alphabet probe** (`step |= 1u`).
   Root cause (bisected): fixfib commit `f0f23b4f5` regressed exactly 3
   hex e09 cells ≥2MiB (04 git-shell +34264, 05 gofmt +66028, 09
   libcrypto +47728 vs Apple; base all passed). The ≤8-distinct gate
   probes with stride `size/4096`; hexdump-C lines are 78B and
   624 = 78×8, 1248 = 78×16, 936 = 78×12 for those sizes — probes land
   on one column (1 distinct byte) and the oldest-same-head span keep
   misfires. Odd stride walks columns and sees the true alphabet
   (96 distinct). Dense small-alphabet classes probe ≤8 under any
   stride: fib16/tm16 spot byte-identical to tip (0 plen diffs).
2. `0f0ef803d` **Keep-best set** (wrapper `lzmesh_encode_whole`):
   - kbzip cap 2MiB → 16MiB (e05, plen>85%n, e09 candidate): fixes
     rules-shot1 e05 (+975) and DeepFilterNet2 e05 ×2-dup (+11).
     Census2 byte-identical. ≥16MiB chunked cells stay NO-GO (§Residual).
   - e01 near-raw candidate (bare==1, plen>85%n, <16MiB, placed last,
     `!lzmesh_mt_in_chunked`): fixes erb_dec e01 ×2-dup (+353).
     Ungated/earlier placements created DeepFilterNet2 e01 new viols
     (+11, candidate-run state into chunk legs — measured, rejected);
     last+non-chunked placement: census2 byte-identical, 0 grew.
   - small-kb single candidate {1→9, 5→9, 9→1} (was both other levels):
     part1/part3 e05 need e09, Braille e09 needs e01 (e05 candidate
     15009 > alen 14976, measured — the {9→5} variant reopens both
     Braille cells, rejected). Bed6 viols retained; fresh viols
     unchanged vs two-candidate (51-class cells identical); cost cut
     is the ABBA must-decide fix (§ABBA).

Rejected variants (scratch, measured): small-kb off (fresh viols
56→59, bed6 0→5 — the gate earns 8 cells across beds; kept, cheapened
instead); {9→5} map (Braille reopens); e01 block ungated/early
(2 new viols); kbzip uncapped (same viols as <16MiB cap, large-bucket
ABBA 1.202× vs tip vs 1.102× capped — cap kept).

## Residual cells (48) — token-diff classes, NO-GO per cluster

Method: `encdump` streams per viol cell → `tokdump` both sides
(decode verified == source) → first flattened-token divergence.
Pre-fix class counts: TIE 13, LAZY-defer 12, EARLY-take 9,
MISSED-shorter 8, EXTRA-longer 7, SCHED 5, LEN2 2 (56 total).
Fixed 8 cells removed: SCHED×2 (DeepFilterNet2 e05), LEN2×1
(rules-shot1 e05), EXTRA×2 (erb_dec e01), EARLY×2 + TIE×1 (hex fix).

- **Parse family (45 cells: TIE 12, LAZY 12, EARLY 7, MISSED 8,
  EXTRA 5, LEN2 1) — NO-GO.** Same residual family as parsegap
  C-LAZY/C-EXTRA/C-TIE/C-OCC: first divergences are single-token
  lazy/early/extra/tie choices at blk0-era positions (+1..+255B,
  two ML-weights cells larger, below), all min-at-level by cross-level
  table except jsoup e05. Parsegap already measured the bounded
  variants NO-GO (sb-duel margins 0-fixed/every-cell-worse; h1
  diff-key guard 0-fixed/9-worse; P23-MIRROR gate recovery scoped
  to a FULL-bed lane). jsoup-custom e05 (+15, LEN2 at idx439 with blk
  already diverged 6-vs-5): e09 candidate passes by 533B but plen/n
  0.6534 is under the kbzip 85% ratio gate; lowering the ratio gate
  toward 65% fires on a large fraction of compressible census cells
  (parsegap blanket <2MiB keep-best measured +2.9% census ABBA FAIL;
  85% gate was the parity fix) — NO-GO on perf evidence.
  Larger parse cells in this family: ggml-vocab-command-r e09 +15571
  (EARLY idx44), macho-ctest e09 +10112 (EARLY idx25 pos232 — same
  Mach-O-header signature as exr_to_pq +11), ggml-vocab-qwen2 e09
  +1439 (TIE idx36). Early-token divergence cascades through finder
  state; no bounded gated constant is evidenced. NO-GO.
- **SCHED chunked near-raw (2: dragnet tar e05 +8864, claude-logs e05
  +5113) — NO-GO.** Token-diff: dragnet port RAW 2MiB chunks (79 blk)
  vs Apple COMP (351 blk); claude-logs port single RAW vs Apple 533
  RAW/COMP blocks. Whole e09 candidates pass size-wise (−10132/−924)
  but both files route MT-chunked ≥16MiB and bypass `encode_whole`;
  a dispatch-level whole candidate changes MT geometry/bounds.
  Scoped follow-up, not shipped. Cap <16MiB in Fix 2 is this evidence.
- **SCHED e00 (1: xerces e00 +17, token-identical prefix, blk20 cut
  differs) — NO-GO.** e00 keep-best measured NO-GO in parsegap
  (breaks comp-roundtrip pin; rewrites 45 census e00 cells).
- **Boundary-only cells** (§Boundary): e00 256KiB+1 framing flips ×5
  triples and df_dec e09 crossing 2MiB (−10 → +82) — same e00/parse
  families, NO-GO per above.

Per-cell table (post-fix residual, delta = plen−alen, first-diff short
form; full token records in scratch `work/classify.tsv`):

| cell | lvl | delta | class | first divergence (port vs Apple) |
|---|---|---|---|---|
| fresh-ml-ggml-vocab-command-r-006 | e09 | +15571 | EARLY-take | idx44 pos580 port(lit0,len4,d2) apple(lit1,len3,d80) |
| fresh-macho-ctest-019 | e09 | +10112 | EARLY-take | idx25 pos232 port(lit0,len9,d1) apple(lit1,len8,d1) |
| fresh-archive-dragnet_HTML.tar-013 | e05 | +8864 | SCHED | port RAW 2MiB chunks vs Apple COMP 351blk |
| fresh-archive-claude-logs-lzma-032 | e05 | +5113 | SCHED | port 1 RAW blk vs Apple 533 blk |
| fresh-archive-BetterDisplay-v5.1.1-000 | e05 | +2137 | LAZY-defer | idx28 pos2733 port(lit8,len6,d1) apple(lit7,len5,d961) |
| fresh-ml-ggml-vocab-qwen2-013 | e09 | +1439 | TIE | idx36 pos501 port(len3,d2) apple(len3,d4) |
| sa-bitmap-nz-01-mask-go-00 | e09 | +255 | EXTRA-longer | idx4528 pos28705 port(len5,d12313) apple(len3,d7) |
| fresh-ml-ggml-vocab-baichuan-005 | e09 | +225 | LAZY-defer | idx49 pos623 port(lit1,len11,d58) apple(lit0,len3,d6) |
| fresh-ml-df_dec-001 | e09 | +151 | TIE | idx139 pos3209 port(len4,d4) apple(len4,d49) |
| fresh-font-Vollkorn-VF-008 | e09 | +142 | EARLY-take | idx3796 pos25605 port(lit0,len5) apple(lit1,len4,d1) |
| fresh-ml-ggml-vocab-llama-bpe-010 | e09 | +136 | EARLY-take | idx56 pos678 port(lit0,len6,d6) apple(lit1,len5,d6) |
| fresh-ml-ggml-vocab-deepseek-llm-007 | e09 | +128 | EXTRA-longer | idx37 pos474 port(len10,d87) apple(len4,d254) |
| fresh-archive-DeepFilterNet3-006 | e09 | +64 | TIE | idx26 pos6589 port(len3,d9) apple(len3,d29) |
| fresh-archive-DeepFilterNet3-010 | e09 | +64 | TIE | idx26 pos6589 port(len3,d9) apple(len3,d29) |
| fresh-font-Bitter-VF-005 | e09 | +25 | MISSED-shorter | idx4228 pos44479 port(len6,d1432) apple(len8,d2991) |
| fresh-archive-DeepFilterNet3_torchDF-011 | e09 | +20 | TIE | idx41 pos10923 port(len4,d9) apple(len4,d39) |
| fresh-sqlite-LPLinkMetadata-016 | e09 | +20 | MISSED-shorter | idx3881 pos108998 port(len5,d709) apple(len7,d13590) |
| fresh-archive-xerces-2.9.1-018 | e00 | +17 | SCHED | tok-identical prefix; blk20 cut 46367 vs 55908 |
| fresh-archive-knowitall-cluewebextractor-014 | e05 | +15 | LAZY-defer | idx38 pos16777 port(lit1353,len12) apple(lit1335,len4) |
| fresh-archive-jsoup-custom-016 | e05 | +15 | LEN2 | idx439 pos447990 port(lit5520,len10) apple(lit2645,len2 REP) |
| fresh-archive-knowitall-cluewebextractor-017 | e05 | +15 | LAZY-defer | idx38 pos16777 port(lit1353,len12) apple(lit1335,len4) |
| fresh-macho-exr_to_pq-036 | e09 | +11 | EARLY-take | idx26 pos232 port(lit0,len9,d1) apple(lit1,len8,d1) |
| fresh-doc-dns_sd-028 | e09 | +9 | EXTRA-longer | idx1991 pos16239 port(len8,d4798) apple(len6,d868) |
| fresh-doc-079-064 | e09 | +8 | EARLY-take | idx1254 pos13205 port(lit0,len12) apple(lit1,len11) |
| fresh-doc-132-077 | e09 | +8 | LAZY-defer | idx1329 pos13804 port(lit4,len20) apple(lit0,len3) |
| fresh-doc-013-079 | e09 | +6 | MISSED-shorter | idx113 pos1193 port(len8,d11) apple(len15,d379) |
| sa-hex-01-hexdump-ibtoold-00 | e09 | +6 | LAZY-defer | idx2627 pos21394 port(lit1,len23) apple(lit0,len24) |
| fresh-doc-044-059 | e09 | +5 | MISSED-shorter | idx148 pos1715 port(len8,d11) apple(len31,d440) |
| fresh-doc-042-072 | e09 | +5 | MISSED-shorter | idx1542 pos16734 port(len8,d11) apple(len16,d386) |
| fresh-doc-225-082 | e09 | +5 | TIE | idx2115 pos23533 port(len3,d17) apple(len3,d377) |
| sa-hex-06-hexdump-generate_lut_template-00 | e09 | +5 | LAZY-defer | idx1016 pos7034 port(lit1,len7) apple(lit0,len5) |
| sa-bitmap-05-1bpp-vng-minimal-after.png-00 | e01 | +4 | EXTRA-longer | idx145 pos7231 port(len378,d780) apple(len183,d585) |
| fresh-macho-libabsl_demangle_internal-010 | e09 | +3 | LAZY-defer | idx54 pos540 port(lit1,len19) apple(lit0,len5) |
| fresh-macho-libabsl_status_builder-015 | e09 | +3 | LAZY-defer | idx203 pos2771 port(lit1,len43) apple(lit0,len5) |
| fresh-doc-115-060 | e09 | +3 | EARLY-take | idx1575 pos16834 port(lit0,len14) apple(lit1,len11) |
| fresh-doc-185-061 | e09 | +3 | TIE | idx418 pos4615 port(len3,d13) apple(len3,d44) |
| fresh-doc-062-076 | e09 | +3 | TIE | idx246 pos2477 port(len3,d7) apple(len3,d35) |
| fresh-doc-203-078 | e09 | +3 | MISSED-shorter | idx356 pos3487 port(len8,d11) apple(len15,d397) |
| fresh-image-completion_token_transform-044 | e09 | +3 | MISSED-shorter | idx1917 pos83825 port(len5,d23) apple(len7,d9877) |
| fresh-doc-sqlite3-039 | e09 | +2 | LAZY-defer | idx3783 pos36779 port(lit1,len11) apple(lit0,len12) |
| fresh-doc-112-073 | e09 | +2 | TIE | idx242 pos2419 port(len3,d10) apple(len3,d44) |
| fresh-macho-msgexec-025 | e09 | +1 | LAZY-defer | idx864 pos18392 port(lit1,len7) apple(lit0,len3) |
| fresh-macho-ksba-config-041 | e09 | +1 | MISSED-shorter | idx169 pos1775 port(len5,d18) apple(len7,d19) |
| fresh-doc-SPRotation3DFloat-001 | e09 | +1 | TIE | idx9 pos190 port(len6,d8) apple(len6,d42) |
| fresh-doc-ap_config_auto-003 | e09 | +1 | LAZY-defer | idx830 pos11644 port(lit1,len48) apple(lit0,len49) |
| fresh-doc-host_security-031 | e09 | +1 | TIE | idx247 pos3067 port(len25,d1) apple(len25,d7) |
| fresh-doc-fileport-041 | e09 | +1 | EXTRA-longer | idx121 pos1240 port(len7,d1088) apple(len5,d644) |
| fresh-doc-main-049 | e09 | +1 | TIE | idx43 pos567 port(len6,d11) apple(len6,d45) |

Caveat: block modes (footer mode words) were not dumped by this
lane's tokdump (parsegap's Python framing checked them); schedules
were compared via tokdump BLK ds lines. No residual cell's first
divergence sits inside a mode-only difference on token evidence.

## Boundary probes (20 files × {256KiB, 2MiB} ±1B, all levels, 480 cells)

20 fresh files >2MiB+1 truncated to 262143/262144/262145 and
2097151/2097152/2097153 (pre-fix and final drivers).

- Pre-fix: 22/160 (file×level×threshold) triples change sign across
  ±1B; 11 are true pass↔viol flips, rest pass↔equal (margin 0 on
  near-raw stored streams). Post-fix: 20/160 sign changes, 9 true
  pass↔viol. No flip is a keep-best regression: every post-fix flip
  is a pre-existing parse/framing cell at an exact size.
- Post-fix true flips (delta at −1/0/+1):
  BetterDisplay e00 256k (−2/−2/+3); rules-shot1 e00 256k (−1/−1/+7);
  df_dec e00 256k (−4/−4/+16); erb_dec e00 256k ×2-dup (−2/−2/+23) —
  e00 near-raw framing at 256KiB+1, NO-GO per parsegap e00 precedent.
  df_dec e09 2m (−10/+82/+82): crosses 2MiB into viol (TIE parse
  family at full size). DeepFilterNet2 e05 2m ×2-dup (+3/−33/−33) and
  rules-shot1 e05 2m (+49/−529/−529): viol only at 2MiB−1 truncation,
  pass at/above threshold post-fix (kbzip extension effect); full-size
  cells pass. Documented, no fix evidenced for the −1B truncations.
- 85% plen-ratio edge (approx): 8 fresh e05 cells (tip) sit in
  plen/n ∈ [0.80, 0.90] (0.808 krb5-029 +0, 0.828 completion_token
  −36, 0.869 boilerpipe −20, 0.877 welcome-guide −35, 0.881
  Archive-031 −1, 0.887 xerces −3230, 0.888 gradle-wrapper −4,
  0.889 perf4 −10): all pass on both sides of 0.85 — sign stable
  across the kbzip ratio edge at full-file sizes. Boundary-truncated
  e05 cells land at plen/n ≈1.0 (near-raw sources) or ≈0.25, none in
  [0.80, 0.90], so the edge is probed at full sizes only (approx).

## Small-alpha BEFORE (1e1860c19) vs AFTER (final), all levels

Sizes: Δplen = final − base; margins vs Apple. Times: `port_enc` leg
totals, interleaved (tip-vs-base 3 rounds/family; hex final-vs-base
3 rounds — see ABBA).

| family | cells | Δplen med (min..max) | margin AFTER med/max | margin BEFORE max | new viols vs base | time ratio med |
|---|---|---|---|---|---|---|
| dna | 48 | 0 (−2675..0) | −390 / −8 | −8 | 0 | 1.040 (tip/base) |
| hex | 48 | 0 (−6514..0) | −118 / +6 | +6 | 0 (3 restored) | 1.025 (final/base) |
| b64 | 48 | 0 (−991..0) | 0 / 0 | +17 | 0 | 1.223 (tip/base) |
| bitmap | 72 | 0 (−3345..0) | −1 / +255 | +255 | 0 | 1.101 (tip/base) |

Pre-fix (tip) hex margins were max +66028 with 3 cells >Apple that
passed at base — the regression FAIL — traced to fixfib probe aliasing
(Fix 1) and restored to exact base sizes (04: 645059, 05: 1110504,
09: 872971). Residual SA viols at final: hex-01 e09 +6 and hex-06
e09 +5 (pre-existing at base, LAZY family), bitmap-nz-01 e09 +255
(EXTRA), bitmap 1bpp e01 +4 (EXTRA; e09 candidate would pass at
1255 but plen/n ≈0.0009 gives no evidenced gate — single cell NO-GO).
DNA and b64: 0 viols before and after. No family grew vs base at
final (Δplen max ≤ 0 everywhere).

## ABBA common-case (census + freshhold, `port_enc` leg totals)

Buckets by n over census2 (141 rows) + freshhold (369 rows):
small <256KiB (347 rows, 1388 cells), mid 256KiB–2MiB (74 rows),
large >2MiB (89 rows, 902MB incl. census 64MiB rows). Interleaved
ABBA order per round; medians+p95 of leg totals.

Tip vs base `1e1860c19` (5 rounds/bucket, 3/family):

| bucket | tip med | base med | median ratio | p95 ratio |
|---|---|---|---|---|
| <256KiB | 2738.0ms | 1773.6ms | **1.544** | 1.506 |
| 256KiB–2MiB | 2087.5ms | 1971.1ms | 1.059 | 1.075 |
| >2MiB | 18045.0ms | 11425.5ms | 1.579 | 1.351 |

Families (tip/base medians): dna 1.040, hex 1.075, b64 1.223,
bitmap 1.101.

Final vs tip (paired, 5 rounds/bucket; two segments run — clean
segment and a load-noisy segment, both reported):

| bucket | final/tip seg-uncapped | final/tip seg-capped16 | derived final/base* |
|---|---|---|---|
| <256KiB | 0.879 | 0.921 | ≈1.36–1.42 |
| 256KiB–2MiB | 1.052 | 1.020 | ≈1.08–1.11 |
| >2MiB | 1.202 | 1.102 | ≈1.74 |

*Derived = paired final/tip median × tip/base median from the first
ABBA segment; segments ran minutes apart under varying machine load,
so treat the product as an estimate (±0.05 on small). Hex family
final/base measured directly: 1.025 median (3 rounds interleaved).

**Must-decide (<256KiB median >1.3×): decided — fix applied, residual
accepted with evidence.** The small-kb gate was made cheaper
(single candidate per stock level; paired −8..−12% vs tip) rather
than kept at both-candidates. Residual derived ≈1.42× median vs base
remains above 1.3×. Acceptance evidence: absolute cost ≈+0.5ms/cell
average over the bucket (base 1.77s → final ≈2.5s per 1388 cells),
paid only by the 151/347 bucket rows in [20KiB, 256KiB) at bare
1/5/9 — the 196 rows ≤20KiB are untouched by the gate (floor).
Measured benefit of keeping the gate at all (off-variant):
heldout-bed6 viols 0→5 and fresh-bed viols 56→59 (3 cells:
gradle-wrapper e05, welcome-guide e05, sa-b64-gen e01) — removing it
to hit 1.0× would reopen 8 cells across beds; raising the floor past
21.5KiB reopens part1/part3 (bed6 e05 +2/+22). The owner-visible
trade is stated, not hidden: common-case small inputs in
[20KiB, 256KiB) encode ~1.4× the base time for a measured
8-cell viol reduction across the two real beds. Large-bucket
derived ≈1.74× vs base is pre-existing tip cost (1.579× from
heldout/fixfib routing) plus +10% paired for the capped keep-best
extensions (fires only on near-raw plen>85% cells); no brief
threshold binds >2MiB, recorded here for the owner.

## Gates (final tree `0f0ef803d` + `7638abef2`)

- Freshhold bed (369 files, `--full`): **viols 56 → 48, new viols 0,
  breaks 0** (fixed: DeepFilterNet2 e05 ×2-dup, rules-shot1 e05,
  erb_dec e01 ×2-dup, hex04/05/09 e09). Strictly decreases ✓.
- Census2-subset (full census2 manifest, 564 cells, `--full`):
  **viols 0**; plen diffs vs tip `2e243bed8`: 1 cell
  (vec-aae01big-s18n65536 e05 33090→37876, ≤ Apple by 287B; grew-only
  diff, still passing — the single-candidate cost on that unit
  vector, whose winning e01 candidate at e05 stock is no longer
  tried under the {5→9} map).
- Heldout-bed6 spot: viols 0 (all 6 files × e01/e05/e09 pass).
- `make test BUILDDIR=<scratch>`: **ROOT-TEST-GREEN**.
- ASan+UBSan (`batch_driver` full fresh bed, `--full`):
  rc=0, 0 sanitizer reports, plen identical to O2 build.
- Fib/tm spot (16MiB Fibonacci word, Thue–Morse): final plen
  identical to tip at e01/e05/e09 (fixfib gate preserved).

## Files changed

- `FRESHHOLD-MANIFEST.tsv` (new, freeze commit `2a1670792`).
- `port/src/lzmesh_enc.c` only:
  `7638abef2` probe de-alias; `0f0ef803d` kbzip 16MiB cap + e01
  near-raw candidate + small-kb single-candidate map.
- `REPORT.md` (this file; parsegap report preserved at `2e243bed8`).
- No decoder/API/test/pin/query changes. Scratch harness, corpus,
  tokdump, variants, and all results under
  `.../freshhold/tmp-api-tmp/work/` (`results-*.tsv`, `classify.tsv`,
  `abba*.json`, `enc-viols/`, `tokdump*`, `variants*.py`).
  Base sources for BEFORE legs: git worktree of `1e1860c19` in
  scratch `work/base-1e1860c19/`.

## Reproduction (scratch)

```
S=/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/freshhold/tmp-api-tmp/work
python3 $S/assemble.py            # corpus + manifests (pre-freeze)
cc -O2 -std=c11 -Iport/include -o $S/batch_tip $S/batch_driver.c \
   port/src/lzmesh_enc.c port/src/lzmesh_dec.c -ldl -lpthread
$S/batch_tip dual $S/manifest.tsv --levels e00,e01,e05,e09 --full
python3 $S/setup_manifests.py     # boundary + ABBA buckets + viol manifest
python3 $S/run_abba.py            # tip vs base ABBA (abba.json)
python3 $S/make_tokdump.py && cc ... -o $S/tokdump $S/tokdump.c port/src/lzmesh_enc.c
python3 $S/classify.py            # classify.tsv (56 cells)
make test BUILDDIR=$S/build-final # ROOT-TEST-GREEN
```

FRESHHOLDONE viols=56->48 (fresh 49->44) hexregress=fixed census2viols=0 maketest=GREEN asan=clean abba-small-tip/base=1.544 mustdecide=fixed+accepted


