# READJ-perfRAM10 — S2b parse/frame decoupling + boundary stitch (MT periodic fix)

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/perfram10/wt/r`, branch `lanes/perfRAM10` off tip `7a3c7521b`. Scratch: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/perfram10/tmp-api-tmp/` (TMPDIR there; no `/tmp`, no repo `tmp/`).
- Diff: `port/src/lzmesh_enc.c` only. Commits: `cac849f70` (Stage A), `55084f30e` (Stage B1), `9596c1dc4` (extend/memo fixes), + census/perf follow-ups.
- Design source: Opus note §4-rank1/§5-S2 + perfRAM9 REPORT S2b section (read in full), RAM6 ring contract preserved (stitch declines fall through to the stock chunked driver; refuse-before-write via h3_multi need check).

## Mechanism recap (from perfRAM9 S0, confirmed)

Chunked MT loses on periodic/long inputs by (a) eviction-delayed discovery in non-first primed parses (e05 single-slot heads: predecessor survival λ≈20/leg at P=5MiB, λ≈2.6/leg at the p1MiB discovery point), (b) per-chunk framing H=27B/chunk (fatal alone at P=7: 440B vs Apple 35B at 64MiB), (c) matches truncated at chunk boundaries. Format probes V1–V4 (perfRAM9 S2a) clear the way: single blocks ≥267MiB, single-token matches ≥267M, dist ≥48MiB, rep recents carry across blocks/RAW, Huffman state per-block.

## Stage A — token-stream stitch (LANDED, env `LZMESH_MT_STITCH=1`)

Pipeline in `lzmesh_enc.c` (all behind the env flag; default routing/bytes unchanged):

1. **Parallel parse per chunk** (`lzmesh_r10_parse_chunk`): stock entries (`lzmesh_u37_parse_L5` / `lzmesh_u37_parse`) primed exactly as the chunked driver (`prime=min(off, prime_cap)`), own pthreads (8MiB stacks, atomic grab). Per-chunk token cap 8MiB (524288 toks of 16B); over-cap declines to stock chunked (seal mode not implemented — see missing-state inventory).
   - Chunk 0 at L5 uses `lzmesh_r10_parse_chunk0_L5`: online parse (whole-stream predicate) with **pristine-litruns recovery** (the fused online parse rewrites sea-cut tok litruns to block-local form; recovery re-derives globrun at online block starts, validating candidates by match extension with `need=0`), else stock pass-1 + up to 3 keep-best fixpoint reparses at split cuts (exact-measured via split+NULL-multi).
2. **Serial stitch** (`lzmesh_mt_encode_stitch`): absolute-position iterator over chunk toks (chunk coverage starts at `off+1`; first-tok litrun absorbs the prime-window gap). Extends the merged last match forward with `lzmesh_u37_extend` (need=0), swallowing toks (full swallow, literal trim, or keep-suffix ≥ MINREP; stop-at-match-start otherwise). Recents normalization pass simulates decoder recents over the merged stream and rewrites mismatched REP→NEW (V4 state rebuilt, not carried).
3. **Validation**: every merged match re-verified against src (extend need=0) and tiling `[1,n)` checked; failure declines the whole stitch.
4. **Emit**: keep-best over global split arms (computed f1, then f1=0) measured by exact NULL-dst `h3_multi` size, winner emitted with `bufcap=n+8` (single-block `bs==n` collapsed streams would otherwise hit the probe `bufcap<bs+8` RAW gate; whole-stream avoids it via P11 shape arms). Memo ownership reset mirrors `u37_build` entry. Ordered single-writer emit preserves refuse-before-write (need ≤ capacity checked before any dst write in `h3_multi`).

Missing-state inventory (measure-first clause): token streams carry litrun/mlen/dist/is_new/slot/provenance — sufficient for extension stitching. NOT carried and not needed: finder tables/head-prev/big/small/vis, skip phase, K2 pending, parse recents (recomputed), block spend state (recomputed by global split), p23 sea/journal (chunk>0 uses stock parses as today; chunk0 online toks recovered as above). Seal mode (entropy-code interior blocks when a chunk exceeds the token cap) is the one unimplemented piece: over-cap chunks decline the stitch for the whole file (stock chunked fallback).

## Stage B1 — period-adaptive chunk 0 (LANDED, same env gate)

`lzmesh_r10_period_est` (win32 screen + `lzmesh_mt_lag_match` verify, mirroring `lzmesh_mt_long_period`) sizes stitch `chunk0 = period + 1MiB` when period > chunk, so chunk 0's parse can take the period match the stitch extends to EOF. Geometry otherwise content-free (`lzm_geo_shape`); detectors bypassed only under the env flag.

## Results (ladder tiles generated in scratch; Apple = live libcompression, dual-decode ours+Apple both directions)

Forced 4MiB chunks + stitch, delta vs Apple (≤0 pass), dual all 1:

| tile | e01 | e05 | e09 |
|---|---|---|---|
| p7-8m / p7-64m | 0 / 0 | 0 / 0 | 0 / 0 |
| p64k-8m / p64k-64m | 0 / 0 | 0 / 0 | 0 / 0 |
| p1024k-8m / p1024k-64m | 0 / 0 | −1 / −1 | 0 / 0 |
| longrep5m-12m | 0 | +8 | −10 |
| pool393k (READJ11-style, 1.9% corrupt) 16m/64m | pass | pass | pass |
| text16m / rand8m | ≪0 / 0 | ≪0 / 0 | ≪0 / 0 |
| mutp1m-64m (0.1% flips) | −2370 | +7.0MB (old-chunked class) | −2068 |

Baseline (tip, forced chunked, no stitch) for reference: p1024k-64m e05 +7.5MB, p7-64m +405B, longrep e05 +7.3MB (RAW collapse).

Determinism: cli md5 identical across workers 1/2/4/8 on p1024k-8m/text16m/p64k-8m × e01/e05/e09 (stitch serial over canonical geometry).

## Gates

- Root `make test`: ROOT-TEST-GREEN (rc=0).
- ASan (`-fsanitize=address` batch_driver rebuild): mt manifest × {64KiB, 1MiB} chunks + stitch, e00/e01/e05/e09: 0 sanitizer errors, 0 breaks (40+30 cells). Earlier ASan bad-free in `h3_split` (memo ownership) fixed by `lzmesh_r10_memo_reset`. Two real stitch bugs found by ASan/dual-decode and fixed: `extend(need=mlen)` vacuous verification (now `need=0` in recovery + validation) and iterator litrun double-subtraction (now absolute positions).
- Census subset (batch_driver rebuilt from WT lib, parent manifests + apple.json cache, NULL scratch — see note): 2620 cells (mt 40 + pool64 4 + large 160 + tierA 240 + waraw 672 + full 1504), **default 0 viols / stitch 0 viols / 0 new viols** after the long-repeat gate. Full detector bypass initially produced 85 new waraw violations (all `wrtwq*` long-repeat class) — gated to stay routed whole, rerun clean.
  - Note: freshly built batch_driver at tip segfaults with the compat-size cached scratch under MT worker workspace borrow (`lzm_ws_alloc_locked` heap overflow, reproduces on unmodified tip lib; parent prebuilt binary unaffected). Census here used a scratch copy of batch_driver.c passing NULL encode scratch (bytes identical by S4 contract). Flagged for parent: tip-level issue, not stitch-related.
- Perf (Stage C): **FAIL** (below). Default flip therefore withheld; stitch stays env-gated.

## Stage C — perf (FAIL, measured under load 16–19 on 18 cores; direction is consistent across rounds)

- p1024k-64m e05: ST-routed whole 65–116ms vs stitch MT 93–172ms interleaved ABBA (6 rounds) — stitch ≈1.4× *slower*, target was ≥3× faster. Root causes: serial validation memcmp, keep-best double measure (split + NULL-multi probe ×2 arms + emit), chunk0 two-pass measures, period-estimate scan, and single-threaded global emit replacing parallel per-chunk emits. (Pre-S1 ST was 245–575ms; post-S1 ST tile is 54ms unloaded, so the ≥3× target's premise shrank — Opus W5.)
- Retained-MT text16m e05: stock chunked 21–25ms vs stitch 170–193ms (8× slower) — serial emit + repeated measures dominate general cells. Gate was ≥−3%.
- Serial fraction: extension memcmp itself is small (≤10ms/64MiB class); the serial cost is emit-side (validation + measures + single-thread multi), not the stitch walk. A perf lane would need design step 3 (parallel per-block entropy with precomputed incoming recents, memo reuse from measure probes, validate-touched-only) before any default flip.

## Stage B decision

Un-routing **withheld**: periodic/longrep-e01/e09 classes are proven size-correct under stitch (ladder + census subset), but Stage C perf fails and longrep e05 (+8B synthetic) / mutated-periodic e05 remain. Stitch stays behind `LZMESH_MT_STITCH=1` with `lzmesh_mt_long_repeat` gated routed-whole inside the bypass. Production routing and default bytes are unchanged from tip.

## Known residuals

- longrep e05 +8B on synthetic tile (chunk0 fixpoint cut-scheduling luck vs whole build's fuller fixpoint); e01/e09 pass.
- Mutated-periodic e05 (0.1% flips at P=1MiB): stitch neutral vs old chunked (8.4MB vs Apple 1.4MB) — non-first primed discovery still eviction-delayed; needs Opus #2 heads-only priming (Stage B+ candidate, low risk per design note).
- Synthetic pool-8m (invented tile): e01 +96 / e05 +29 (whole-stream also +71 on e01 for this tile); READJ11-style pool tiles pass all levels.
