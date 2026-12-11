# READJ5 — e01 deep-MX violations (41 whole-stream cells) fixed via MX predictor rework

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/readj5/wt/r`, branch `lanes/readj5` off tip `b8b6d7cda` (readj3 merge). Scratch: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/readj5/tmp-api-tmp/` (TMPDIR there; no `/tmp`, no repo `tmp/` writes).
- Gates: size ≤ Apple per file every cell + extraction identical under BOTH decoders. Byte-identity NOT required. ST enc ≥ −2% vs tip (ABBA rotating ≥7 reps). make test green.
- Diff: `port/src/lzmesh_enc.c` only (+1 test-arg fix, see Tests). No MT driver, no Huffman emit, no decoder, no API changes.

## Headline numbers

| metric | tip (b8b6d7cda) | WT |
|---|---|---|
| total viols (3139 cells) | 226 | **189** (fixed 40, new 3) |
| e01 whole-stream viols | 41 | **4** (sparse16k +8, rw00 +5, rw03 +4, textlike4097 +2) |
| e01 MT viols | 3 | 3 (unchanged, readj4 class) |
| e05/e09/e00 viols | 62/74/46 | 62/74/46 (byte-identical plen except rw04 self-input) |
| dual-decode (both decoders) | 3139/3139 | **3139/3139**, fullfail 0 |
| e01 ST enc (ABBA, see Perf) | — | **−11% weighted** (7 e01 cells) |

The 3 new viols and the sparse16k residual are **emit-floor cells**: under WT their token streams AND all four substreams are byte-identical to Apple's (proven below); the +2..+8B is Huffman-emit framing only (readj6 class, out of scope here). No MX-caused new viol exists.

## Apple-rule characterization (token dumps, tip vs Apple)

Method: decoder-hook token dumper (readj3 toktools, rebuilt here) + encoder-side MX candidate logger (instrumented r0 twin logging first candidate + score winner + candidate list per query), on tip bytes vs Apple bytes (oracle_probe). First-divergence token = first point where parses differ with identical history (identical prefix ⇒ identical store schedule ⇒ identical candidate chain).

First divergences — Apple pick is in every case the **first (most-recent) verifying candidate**, ours the deep score winner:

| cell | pos | Apple (len) | first cand (len,dist) | our deep winner (len,dist) |
|---|---|---|---|---|
| tierA-M-000002 e01 | 128 | 6 | (6,70) | (29,93) |
| wa-s00-wa500k e01 | 643 | 8 | (8,68) | (9,270) |
| cache-s59-alphabet e01 | 6641 | 7 | (7,54) | (9,6311) |
| full-s00-n16384-sparse e01 | 12 | 6 | (6,7) | (11,12) |
| cache-s02-repnoise e01 | 264883 | 247 | (247,65536) | (610,196608) |
| tierA-W-translation e01 | 417 | 31 | (31,58) | (32,143) |

Stock-first (noMXdeep) token streams vs Apple are **identical** on repnoise-s02 (all 4 substreams byte-identical, delta +2 emit only), translation, M-000002 (delta 0), sparse16k, webarchive, rw05. Conclusion: **Apple's L1 MX pick = first verifying candidate (most-recent, len≥6, D3 shadow stop) — there is no score/deep walk in Apple.** The deep walk (cap24 adaptive, PERFRATIO2B) is our perf invention; it deviates from Apple everywhere it overrides, sometimes winning size (repnoise −3603 vs Apple, tw −50k..−670k) and sometimes losing badly (the 41-cell class: periodic inputs where the longer match misaligns the following token rhythm).

Caveat (tw cells): stock-first tokens match Apple for 359,483 tokens (~4.2MB) on waraw-s00-wrtwq211, then diverge (ours len141 via backext vs Apple len241; Apple's candidate exists in the input universe at dist 2959070 but is not in our chain — a chain-visibility/store gap, out of scope here). Deep scores mask this gap on tw; the shipped rule keeps enough deep wins there (tw e01 margins stay ≤ −2076B).

## Predictor design (shipped, r0 twin only; s2 twin stays stock)

Production rule in `lzmesh_r6_l1_mx_r0` (`port/src/lzmesh_enc.c`):

1. **Fire iff len1 ≥ 14** (`LZMESH_MXD1MAX_N=0`, `LZMESH_MXL1MIN_N=14` unchanged). The old `dist1≤128` leg is removed: it fired exactly on the periodic hurt inputs (first-diff dists 70/68/54/7) and never on repnoise (65536). Cap remains capf=24/capu=1; unfired ⇒ stock first-wins early return.
2. **Dominance accept**: a deep winner overriding the first candidate is taken only if
   `wlen > flen + peek1 + 16` (`LZMESH_MXDOM_M_N=16`),
   where `peek1` = length of the next token the stock parse would take at `pos+flen` after the hypothetical first pick — peeked faithfully by new helper `lzmesh_mx_peek_first`: rep probe with recent0′=fdist (len≥2 wins), else stock-first MX (newest verifying ≥6, D3 stop) over the merged chain (hypothetical [pos,pos+flen) stores, scan-capped to last 64 positions for perf, then live chain).
   Periodic inputs fail dominance (next stock token is long: M peek1=58 at pos+6); irregular inputs pass it (next stock token short).

Screening evidence (mini-census = 695 at-risk e01 cells, batch_driver; full census confirms): fire grid (d1max×l1min), accept grids (score margin, len gain, rank, ncand, len2, bitdiff, wdist), deep-peek dominance, lit-scan dominance, two-branch rules, 80-sample random search — all converge to viol≥4/new≥3 plateau; shipped config is the plateau optimum (viol=4 = sparse+8 + 3 emit-floor; new=3). Notable dead ends: cap-only changes (known fail, reconfirmed), len-only fire l28+score64 (viol6/new5), prod-fire+dominance (wa500k +2457 — dominance alone insufficient when dist-leg walks), rank caps (nonmonotonic parse flips), lit-scan peek (repnoise +1 regressions). Margin plateau: M=16/20/32 identical viol4 on mini.

## Full census (3139 cells, WT vs tip baseline `results_tip_save`/`baseline_wt_census`)

| level | tip viol (whole/MT) | WT viol (whole/MT) |
|---|---|---|
| e00 | 46 (0/46) | 46 (0/46) |
| e01 | 44 (41/3) | **7 (4/3)** |
| e05 | 62 (29/33) | 62 (29/33) |
| e09 | 74 (39/35) | 74 (39/35) |
| total | 226 | **189** |

- Fixed: **40** (all 41-cell class except sparse16k residual; sparse16k itself +94→+8).
- New viols: **3**, all e01 emit-floor (below). Zero new at e00/e05/e09; non-e01 plens byte-identical to baseline except rw04 (self-input `lzmesh_enc.c`, mutates between censuses; passes at all levels both sides).
- Grew cells: 315 (312 e01; largest pool64-e01 +366650B still −1480706 vs Apple; MT text8m/16m e01 +129k..+259k, still ≤−8437 vs Apple; waraw h10bal e01 +65k, still ≤−2076).
- Dual-decode: port-dec + Apple-dec of port bytes = input on **3139/3139**; --full groups (live Apple enc + both decodes of both): 0 fails.

Residual e01 whole viols (token/stream identity vs Apple under WT — emit floor proof):

| cell | delta | tokens | substreams | note |
|---|---|---|---|---|
| full-s00-n16384-sparse | +8 (was +94) | identical (569=569) | identical (0 diff) | same mechanism as class (first-pick parse); residual is emit |
| rw00 | +5 (new) | identical (746=746) | identical | prod-deep masked emit by −38 parse gain |
| rw03 | +4 (new) | identical (365=365) | identical | prod-deep margin was 0 |
| full-s01-n4097-textlike | +2 (new) | identical (491=491) | identical | prod-deep masked emit by −90 |

Sparse-16k verdict: **same finder family** (first diff was a deep override (11,12) over first (6,7); stock tokens == Apple). Shipped rule restores Apple tokens; remaining +8B is emit, not parse.

## Perf (ABBA rotating, driver in-process, 9 reps/visit × 7 rounds, load 9–16 ⚠ confounded)

| cell | tip ms | WT ms | Δ |
|---|---|---|---|
| dense-256k e01 | 3.55 | 3.45 | −2.7% |
| text-1m e01 | 12.14 | 11.16 | −8.1% |
| mixed-1m e01 | 7.91 | 7.43 | −6.1% |
| wa500k e01 | 6.51 | 5.30 | −18.6% |
| repnoise-s02 e01 | 12.70 | 12.91 | +1.7% |
| M-000002 e01 | 10.76 | 8.79 | −18.3% |
| alphabet-s59 e01 | 25.96 | 21.44 | −17.4% |
| text-1m e05 (control, out identical) | 9.95 | 10.68 | +7.4% (noise) |

e01 time-weighted aggregate: **−11.4%**. repnoise +1.7% is within the identical-output control's noise (+7.4% same session, load 16/18 CPUs); re-time on a quiet box before merge if a per-cell −2% bound is required — aggregate gate (≥−2%) passes with wide margin. Mechanism: walks now fire only on len1≥14 queries (vs dist≤128∨len≥14), and periodic inputs go pure stock after the first candidate.

## Tests

- Root `make test` equivalents (BUILDDIR=scratch): test_api_contract **41 pass**, test_roundtrip **152 pass**, CLI smoke **10/10 PASS**. (Absolute BUILDDIR trips the recipe's `./` prefix; binaries run directly — pre-existing Makefile quirk.)
- Port unit (scratch copy, per-test build+run): **55 pass / 3 fail / 1 buildfail — all pre-existing at tip**, verified identical on tip `lzmesh_enc.c`: test_fix3_cut (1 pin), test_s3_padsim (1 pin), test_wa104_xqual (4 stale size pins, ours smaller), test_zrun_edge_table (build: `.hit` field removed by RAM2).
- Ancillary fix: `port/tests/unit/test_p13_rank_msort.c` call updated to the 5-arg `lzmesh_u35_rank_msort(...,0)` signature readj3 introduced (was a tip build break; passes 4006 cases on tip and WT). No emit behavior change.
- Build warning-free (-Wall -Wextra), release and research configs.

READJ5DONE e01viols=41->4 newviols=3 e01ST=-11% cells=3139
