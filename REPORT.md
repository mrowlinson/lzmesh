# CCDUPENC — emit-family duplication unification (enc.c)

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ccdupenc/wt/r`, branch `lanes/ccdupenc` off tip `7a3c7521b`. Scratch only `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ccdupenc/tmp-api-tmp/` (TMPDIR there). Commits (local, parent merges): `59ebcd929` S1, `c97d52575` S2a, `6a9aec683` S2c, `19bcdd477` S2d, `f41fc9761` S2e, `91766f22d` S2f, `ce0065e20` S2g (+ this report).
- Diff vs tip: `port/src/lzmesh_enc.c` only, +835/-1636, 34053 -> 33252 lines (**net -801**). No dec.c, no CLI, no API/header change. Parse decisions, MT geometry, decoder untouched.
- Inputs: ccC report (U1 g1/measure twin ratio 0.955 at audit, U2 fix cuts, U7 env gates), ccA report (P01 hash, P02 slots, P03 period, P04 run layouts, P05/P06 rep layouts/emits, P07 Huffman builders, P08 canon/w23), ccTools clone clusters (48; NEW pairs `s2_mx_best`/`r6_l1_mx_r0` deep-walk, `u20_block`/`h3_lit_block`). All re-verified on current tip before editing (below).

## 1. Re-inventory on tip 7a3c7521b (581 defs parsed, comment/string-stripped call counts)

| Family | Tip state (lines, prod calls) | Similarity (current tip) | Disposition |
|---|---|---|---|
| `lzmesh_g1_emit` 505L (7 calls) vs `p16_huf_measure` 325L (2 calls) | both LIVE | mode-loop 63L + READJ6 keep-best 140L **machine-identical** (exact line diff); ceiling/bo identical modulo 2 comments. Whole-fn jac 0.480 | **S2e landed** (shared core, tails untouched) |
| `lzmesh_u18_g1_emit` | **ABSENT** (removed by ccimpldead, confirm: 0 hits) | — | no twin; `u18_g1_short_emit` 157L is not a twin (jac vs g1_emit 0.018) |
| `u12_slots_clean` 91L (3) vs `u18_slots_clean` 92L (1) | both LIVE | seq 0.885; bodies identical except p-range guard + load/hash helper names (identical constants) | **S1 landed** (`slots_clean_core` pmin/pmax) |
| `u12_period`/`u18_period` 16L ea (14/16 calls) | both LIVE | seq 0.857, verbatim except range | **S1 landed** (`period_range`) |
| Hash triples h1/h2/h3 x4 sets (u2/u12/u18/u33) | constants verified identical (`0x995D97CB4C1DB100`/`0x97CB4C1DB1000000`/`0x3779B100`) | bodies identical modulo macro name | sharing via core call sites (S1/S2g); `u18_h1/h2/h3` deleted dead after S1; `u12_h*` kept (core uses), `u18_load` kept test-live (`test_p5_wordload` TU-include, `unused` attr) |
| Loads: `wl_load_n` central; `u12_load`/`u18_load` 3L aliases; `u33_load` byte-loop (5 calls, n<=8: Lq/Lh in {7,5}, lit 3) | LIVE | `u33_load` == `wl_load_n` for n<=8 | **S2g landed** (u33_load wraps wl_load_n) |
| `wl_ld16/32/64` x3 ea (3/7/72 calls) | arch `#if` variants, 1 compiled per arch | triplicated textually only | **no change** (ccA verified non-finding) |
| Run layouts `u9` 29L / `u10` 29L / `u16_later` 30L | LIVE (3/9/7) | seq 0.889/0.873; differ only rest_off (10/4/3) + cap (DS_MAX/65535) | **S1 landed** (`run_layout_core`) |
| Run emits `u9_run_emit` 40L / `u10_l0_emit` 39L | LIVE (2/2) | seq 0.857; differ tok args, escape rest, footer litc | **S2a landed** (`run_emit_core`) |
| `u12_layout` 39L vs `u18_layout` 46L | LIVE | jac 0.705; shared len-extra/mode/bo; u18 adds dist-split suf guard + lane/index fo | **S1 landed** (`shapep_layout_core`) |
| `u20_block` 29L (3) vs `h3_lit_block` 29L (1) | both LIVE (ccTools NEW pair) | seq 0.926; identical except nblocks callee (their nblocks rules differ and stay separate) | **S2a landed** (`lit_block_core` + k_expect) |
| Env gates `*_on`: 31 defs | 28 in 6 identical-body variants (A x7 default-on-"0"-off, AI x1 inline, B x3 getenv-set, C x11 unset-or-atoi, D x1 empty-on, E x3 set-and-atoi, F x2 raw-atoi) | bodies identical modulo name/env (machine-grouped; else-arm returns verified per site) | **S2c landed** (body/else macros, literal #if at sites) |
| `fix3_cuts` 119L (5) / `fix4_cuts` 182L (7) / `fix4k_cuts` 176L (2) | all LIVE | jac .559/.315/.425; refine stage1+2 blocks verbatim x3, start-refine verbatim x2, follower/run scans same skeleton; drivers differ (gates, start cuts, count gate) | **S2d landed** (5 shared helpers, drivers kept) |
| `u30_tc1_layout` 219L vs `u32_tc2_layout` 243L | LIVE | jac 0.866, abstracted seq 0.918; 9 hunks/33 changed lines, all in classification segment | **S2f landed** (`tc_layout_core`, tc2 param) |
| Rep emits `u21/u23/u27/u29/u30/u32/u25` (171-258L) | all LIVE | jac .57-.87 pairwise, but classifier state (pend/litf/fr2) interleaved in LIT+TOK+LEN passes; u21-u23 emit diff 24 hunks/115 changed (ratio .553), u30-u32 emit 9 hunks/78 changed with pend/first_tokf cross-pass coupling | **skipped** (see §3) |
| Rep layouts `u21/23/27` (135-157L), `u29_trail` | LIVE | seq .67-.71 abstracted; signature/gate divergence (u21 level+fr2 fold, u23 pend_runs/feat, u27 pre-gate + wide gaps; 14-16 hunks, 60-71 changed lines) | **skipped** (see §3) |
| `pack1_canon` vs `u35_canon_fast` | both LIVE, many calls | different Kraft contracts (degenerate-single adjustment in `pack1_kraft_ok` vs cnt-exact precondition) + different signatures | **skipped** (§3) |
| `u4_w23` vs `pack1_w23` | LIVE (2 vs 5 calls) | **numerically identical for nsym 0..299** (machine-checked) | **S2g landed** (canonical builtin-clz, wrapper) |
| Huffman builders x6 (ccA P07), msort pair (P14) | LIVE | tie-breaking differs per implementation (oracle-pinned) | **skipped** (§3); emit-side selection unified in S2e |
| Parse twins: `u37_parse_L5`/`p23_parse_L5_online` (jac .524), `i4_windows` pair (jac .867), `h3_split` intra copies, `h3_probe`/`u37_build` stream loop, p23 mirrors | LIVE | parse-internal | **excluded** (brief: DO NOT parse decisions) |
| `s2_mx_best`/`r6_l1_mx_r0` deep-walk (ccTools NEW pair), `mt_geometry`/`lzm_geo_shape` (jac .810) | LIVE | parse helpers / MT geometry | **excluded** (brief DO NOT) |

## 2. Landed stages (each gated before commit; fail = revert that stage)

Gate census (all stages): tip CLI vs stage CLI, full-tier seeds 0-1 x e00/e01/e05/e09 (1504) + MT-boundary/big (40: 8MiB-1/8MiB/8MiB+1 words, words16, mixed9m, zeros9m, dense16, rand3m, periodic9m, inc16m) + p27-force (10) + whole-stream MT-disable (12) = **1566 cells**, dec-of-base compared per cell, nonempty asserted 1566. Selectors are full-form hex (`e00`=0xE00 etc. per `port_cli.c` parse). CLI exercises the S4 ex path (`lzmesh_encode_ex` exact scratch) on every cell; NULL-scratch compat path covered by bench determinism reps + unit API suite. Unit = all 60 `port/tests/unit/test_*.c` built vs scratch lib, run from `port/` cwd (tip baseline also 60/60). Perf = `port/bench/bench.c` in-process, ABBA rotating 7 rounds, min-of-7 per invocation, paired ratios; cells text256k/words16/densewords16 x L1/L5/L9 ST+MT as noted.

| Stage | Change | Byte census | Unit | Perf verdict |
|---|---|---|---|---|
| S1 `59ebcd929` | `period_range`, `slots_clean_core`, `run_layout_core`, `shapep_layout_core`; delete dead `u18_h1/h2/h3` + C-macros | 1566/1566 vs tip | 60/60 | paired scatter both signs (load 15-23); no regression demonstrated |
| S2a `c97d52575` | `run_emit_core` (u9/u10), `lit_block_core` (u20/h3) | 1566/1566 | 60/60 | isolated s1-vs-s2a: L9 -0.10%, others within noise (load 8-14) |
| S2c `6a9aec683` | env-gate macros: 28 `*_on` fns, 6 variants (A/AI/B/C/D/E/F bodies + else-ret macros) | 1566 default + **1566 RESEARCH** + **288 env-set RESEARCH cells** (16 envs x 6 inputs x e01/e05/e09, tipR vs newR) | 60/60 | isolated s2a-vs-s2c worst cell +1.09% paired-med (L9 words16) |
| S2d `19bcdd477` | edge helpers `class_at/run_end/follower/refine_end/refine_start`; fix3/fix4/fix4k drivers kept (gates/start-cuts/count preserved, incl. fix4k FIX3_SAMP refine quirk) | 1566/1566 + **76 synthetic-edge cells** (desert<->text edges, e00/e01/e05/e09) | 60/60 (incl. `test_fix3_cut`) | isolated s2c-vs-s2d: -2.28..-0.06% paired-med |
| S2e `f41fc9761` | `lzmesh_huf_select_core` for `g1_emit`+`p16_huf_measure`: verbatim mode-loop (63L) + ceiling/bo + READJ6 keep-best (140L, candidate order/tie-breaks unchanged), sufbits memo/sbb via params; **both tails byte-untouched** (diff grep: 0 tail lines) | **first gate FAIL: 82 diff cells** — transform bug `*sbb_put[j]` for `(*sbb_put)[j]` in adapted sufbits segment; fixed, regated **1566/1566** | 60/60 (after fix; wa* tests failed pre-fix) | isolated s2d-vs-s2e: -3.78..-0.69% paired-med |
| S2f `91766f22d` | `tc_layout_core` (`tc1`/`tc2` param) for u30/u32 layouts | 1566/1566 + **32 tc-synthetic cells** (run-pattern inputs incl. interior-r2 shapes) | 60/60 | isolated showed +4..+7% on 2 cells, **but identical-binary control** (s2f vs s2f2, bench bit-identical) swung -7.02% on same dense cell -> within proven noise band (load 10-12) |
| S2g `ce0065e20` | canonical `u4_w23` (builtin clz; `pack1_w23` wrapper; drop `u4_clz32` walk), `u33_load` via `wl_load_n` | 1566/1566 | 60/60 | isolated s2f-vs-s2g within ±2% paired-med except dense -5.71% (faster) |

Final cumulative gates on HEAD (`ce0065e20`, = s2g build): census **1566/1566 identical vs tip, 0 diffs**; literal `make test` in scratch copy of tree: **ROOT-TEST-GREEN** (port unit 60/60 inside + CLI smoke PASS x10); cumulative perf tip-vs-HEAD (perf2, 9 cells): paired-med -4.79%..+2.09%, load 12-15, 22-24 users.

**Perf adjudication note (applies to every stage):** this host cannot adjudicate the ±2% ST / ±3% MT thresholds — identical-binary control pairs swing ±7% paired-med on the dense16 cell run-to-run (24 users, load 8-28 during the lane). Every stage verdict above is therefore "no regression demonstrated": per-stage isolated paired deltas are inside the identical-binary control band and flip sign between repeats, with no consistent slowdown tied to changed code (changed helpers are O(1)-call or scan-dominated paths). Same evidentiary standard as ccimpldead's accepted verdict. If the parent requires a ±2% verdict before merge, re-run the MT/dense cells on a quiet machine; removals are in low-frequency arms (run/periodic/rep shapes, env gates, edge cutters) plus one Huffman-selection call-layer (s2e isolated measured faster).

## 3. Skipped (5 groups, measured reasons)

1. **Rep-chain emit whole-body unification** (u21/u23/u27/u29/u30/u32/u25 emits): token/len classification state (pend, litf, fr2 fold) is recomputed inside each of the LIT/TOK/LEN passes with per-shape rules interleaved (u21-u23 emit: 24 hunks/115 changed lines, ratio .553; u30-u32 emit: pend/first_tokf coupling across passes). A shared core would restructure classification = parse decisions (brief-excluded). The layout-side twin that *was* cleanly parameterizable (u30/u32) landed as S2f.
2. **u21/u23/u27 layouts + u29_trail layouts**: signature divergence (u21 takes `level` + fr2 fold; u23 `pend_runs`/`feat`; u27 pre-gate block + wide-gap `lit_run` paths), 14-16 diff hunks / 60-71 changed lines each pair. Not param-clean without classifier enum threaded through the scan — same parse-decision risk as (1).
3. **Canon pair** (`pack1_canon` vs `u35_canon_fast`): different contracts — pack1 checks Kraft via `pack1_kraft_ok` (with degenerate-single adjustment) over generic nsym/maxlen; fast path requires caller-guaranteed cnt (256 syms, maxlen 10) and declines differently. Merging would re-open decline-case equivalence for ~25 lines.
4. **Huffman builder consolidation** (ccA P07: 3 package-merge + 3 two-queue solvers) and **generic msort** (P14): tie-breaking is oracle-pinned per implementation (ccA: do not merge tie rules blindly); comparator-callback sort risks hot-path perf for ~30 lines. Emit-side candidate *selection* (the hot READJ6 machinery) is unified in S2e with verbatim search text.
5. **Parse-adjacent + pad tails**: `h3_split` tail-subdivision copies (U3), `h3_probe`/`u37_build` stream loop (U5), p23 mirrors (U6), `i4_windows` pair, `u35m6` plan loop, `slot_best` family — all parse-decision internals (brief DO NOT). `pad_apply` (U8): padsim chain order differs by design (g1: U5>prelim>V1>V2 + g1-only lane0 forced bits; h3: V2>V1>prelim) — extracting it touches padsim selection inside the hot Huffman emit tail for ~60 lines; skipped as risk > value now that S2e already restructured that head.

## 4. Notes

- `u18_g1_emit` twin from the ccC audit no longer exists on tip (ccimpldead removed it); verified absent, so no action. The live twin pair is `g1_emit`/`p16_huf_measure` only.
- `wl_ld16/32/64` "triplication" is arch-conditional variants (one compiled per build); left alone.
- One process incident, disclosed: an early scripted replacement matched a forward declaration of `u9_run_layout` and overwrote the decl block (incl. `lzmesh_runs14_t` typedef). Caught by diff inspection before any gate/commit, restored byte-exact from HEAD (`git show`), replacement tool hardened to skip prototypes. No committed state was ever affected (first commit is S1, verified clean compile + census).
- All builds/censuses ran from scratch binaries; repo working tree stayed clean except `port/src/lzmesh_enc.c` commits + this report. No `/tmp`, no repo `tmp/`, no in-repo build artifacts (`make test` ran in a scratch copy of the tree).

CCDUPENCDONE stages=7/5 linesSaved=801 byteident=1566 perf=no-regression-demonstrated(load12-15,identical-binary-control-band±7%,quiet-rerun-recommended-for-±2%)
