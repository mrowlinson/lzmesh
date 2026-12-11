# CCIMPLDEAD — proven-dead code removal (enc.c + dec.c + port_cli.c)

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ccimpldead/wt/r`, branch `lanes/ccimpldead` off tip `95f2faf53`. Scratch: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ccimpldead/tmp-api-tmp/` (TMPDIR there; no `/tmp`, no repo `tmp/` writes, no home writes).
- Commits: B1 `abbae85d2`, B2 `40e8f5563`, B3 `06fbf7788`, B4 `98a0c26de`, B5 `c879370bd` (+ this report).
- Total: **76 functions removed, net −1435 lines** (1498 deleted, 63 inserted). `port/src/lzmesh_enc.c` 34508→33131 (−1377), `lzmesh_dec.c` 5697→5641 (−56), `port_cli.c` 227→225 (−2). No dedup refactors, no safety fixes, no renames, no behavior changes (gates below).
- Method: every item re-verified before deletion with a comment/string-stripped word+call counter over `lzmesh_enc.c`+`lzmesh_dec.c`+`port_cli.c`+`lzmesh.h`+59 `port/tests/unit/*.c`+root `tests/*.c` (function-pointer refs count as live; transitive reachability from `lzmesh_encode`/`lzmesh_encode_scratch_size` + test/cli refs). Items failing re-verification kept + reported below. Deletions are brace-matched function spans (verified against ccA/ccB/ccC/ccD line spans at each removal).
- Baseline at tip (measured before any edit): root `make test` GREEN; port unit **58/59 build+pass** — `test_p13_rank_msort` ALIVE and passing, `test_zrun_edge_table` DEAD-compile pre-existing (`no member named 'hit' in 'lzmesh_zedge_t'`, lines 63/98/137). Identical state at HEAD (no new failures).

## Gates (run per batch B1–B4, and final on HEAD)

| Gate | Result |
|---|---|
| (a) build warning-free `-Wall -Wextra` (root + port, fresh `rm -rf` build) | PASS, zero warnings printed (also `-DLZMESH_ENABLE_RESEARCH` syntax-clean for enc+dec) |
| (b) `make test` root + port unit | root ROOT-TEST-GREEN every batch; unit 58/58 built binaries pass every batch (only pre-existing `test_zrun_edge_table` dead-compile, unchanged) |
| (c) byte-identical vs tip binary, census subset | 1542 cells, 0 diffs, 1542 nonempty (full-tier seeds 0–1 × e00/e01/e05/e09 = 1504 enc cells + dec of base output each + MT-boundary cells (8MiB±1, 9MiB zeros/mixed, 16MiB words/dense-templated) + p27-force cells (`LZMESH_P27_FORCE=1`, e05+e01)) |
| (d) perf ABBA spot (dense16/words16 e05 ST + words16 MT) | see §3 — no regression demonstrated; machine load 12–17 during runs, ±2% adjudication not possible (details in §3) |

## 1. Removed (per item, fn lines = function span lines deleted)

### ccA (enc.c 1–12000) — D01–D18, 68 functions

| ID | Removed | Lines |
|---|---|---|
| D01 | `lzmesh_u2_table_bytes`, `lzmesh_u2_init`, `lzmesh_u2_insert`, `lzmesh_u2_query`, `lzmesh_u2_l1_step` (5 fns, clean callsites=0, tests=0) | 107 |
| D02 | `lzmesh_u2_extend`, `lzmesh_u2_maxd_ok`, `lzmesh_u2_f5_skip` (3 fns, callers only in dead query/f5_delay) + dead types: `lzmesh_u2_maxd[7]` table, `lzmesh_u2_cand`, `lzmesh_u2_finder` typedefs + orphan doc comments | 19 fn + 18 types + 33 comments |
| D03 | `u3_stop_after`, `u3_loop_live`, `u3_lenbytes`, `u3_spend`, `u3_test2_absorb`, `u3_test2_x1`, `u3_tail_absorb`, `u3_tok_interior_ok`, `u3_len_end`, `u3_precheck_fail` (10 fns) | 44 |
| D04 | `u3_term_token`, `u3_term_class`, `u3_term_lc`, `u3_nrep`, `u3_nhash` (5 fns; interleaved live `u3_lazy_on` kept) | 31 |
| D05 | `u3_l1_vis_take`, `u3_l1_anchor_init` (2 fns) | 11 |
| D06 | `u3_l5_skip`, `u3_l9_skip`, `u3_p1_hash_wins`, `u3_rep_tie_pick`, `u3_f5_delay` (5 fns; live `u3_backext` kept) | 18 |
| D07 | `lzmesh_u3_lazy_decide` (1 fn) | 53 |
| D08 | `u4_mode_ok`, `u4_empty_mode_ok`, `u4_sel`, `u4_rep_emittable`, `u4_len_is_long`, `u4_len_nbytes`, `u4_lit_run`, `u4_dist_has_suffix` (8 fns; live `u4_token` kept) | 26 |
| D09 | `u4_recents_init`, `u4_recents_update`, `u4_recents_save`, `u4_term_is_escape`, `u4_term_clamp` (5 fns) | 38 |
| D10 | `u4_kraft_ok`, `u4_rbit`, `u4_canon`, `u4_huff_bits` (4 fns) | 51 |
| D11 | `lzmesh_u4_want_comp` (1 fn, 95L dispatch chain, 0 callsites) | 95 |
| D12 | `u7_new_sel`, `u7_comp_block_len`, `u7_block_modes` (3 fns) | 18 |
| D13 | `pack1_put`, `pack1_header`, `pack1_lane_of`, `pack1_residue`, `pack1_suf_residue`, `pack1_lane_counts`, `pack1_suf_counts` (7 fns) | 93 |
| D14 | `pack1_mode`, `pack1_tokmode`, `pack1_rollback`, `pack1_padhi`, `pack1_padk`, `pack1_final`, `pack1_selftest_s55`, `pack1_selftest_s56`, `pack1_selftest_pack1` (9 fns; live `pack1_btab` kept) | 172 |
| D15 | enum arms `P11_U36M0`, `P11_U36_0`, `P11_U18G1` + 3 switch cases (p11_arm never returns them; verified by `return P11_` grep) + **transitive**: `lzmesh_u18_g1_emit` (177L + fwd decl) whose sole caller was the dead `P11_U18G1` case — caught by warning-free gate, callees (`u18_g1_take` etc.) stay live via `u18_g1_short_emit`/bridge | 12 + 179 |
| D16 | tautologies `if (nb != kk) return 0;` ×3 in u29/u30/u32 layouts (`kk = nb` immediately above; want-path copies with `nb<kk` loop kept) | 6 |
| D17 | no-op loops `for (u=1; u<lenB; u++) (void)u;` ×4 in u29/u30/u32/u25 emits + now-unused `u` decls ×4 | 8 + 4 tokens |
| D18 | unreachable inner `#else return LZMESH_MXDEEP_N` arm in `lzmesh_mxdeep_cap` (nested `#if LZMESH_RESEARCH` inside `#if LZMESH_RESEARCH`; RESEARCH body kept, RESEARCH syntax re-verified) | 4 |

B1 subtotal (D01–D14 fns+types+comments): −876 lines, 0 insertions.

### ccB (enc.c 12000–23000) — dead arms/vars/params

| ID | Removed | Lines |
|---|---|---|
| D01 | `l0` param dropped from `lzmesh_u35_layout_inner` (fwd+def, `(void)l0` line) and `lzmesh_u35_layout` wrapper; all 7 call sites passed literal `1` (incl. site at former 11223 that ccB missed — same literal) | ~8 equiv (B4 combined diff) |
| D04 | `if (0 && ...)` blob-end arm in tiled parse (25L) + `blobFired` var; `tBlobPend` clearing kept, `if (!blobFired && ...)`/`if (!blobFired) {...}` made unconditional; WA6-NOBLOB comment trimmed to 2 lines | ~27 |
| D07 | `p23_jundo_to` tbl==2 (l5v_set) and tbl==3 (vbits) arms — all journal pushes are `p23_jw32w` tbl 0/1, `p23_jw8d` never pushes (grep-verified) | 4 |
| D08 | dead vars `lg4_prime9` (u37_parse: decl/set/void), `lg4_prime`+`lg4_firsttake` in **both** L5 clones (`u37_parse_L5` and `p23_parse_L5_online` — p23 clone not listed by ccB, same 0-read proof) decls/sets/voids/clears + dead `snap_lg4_*` ctx fields. Live twin `lg4_firsttake9` (read at gate) kept | ~19 |
| D09 | 7 unreachable `>0xFFFFFFFFu` checks: u35m_prepare (`ln`, `li`, `nlc`), h6_plan_block (`p-off`, `ln`), h6_block (`li`, `nlc` — `(uint32_t)nlc != lenc_ex` clause kept). Entry caps re-verified in-function (`n<=LZMESH_U35_NCAP` 16393, h6 NMAX/bs gates, lenbuf caps) | ~12 |
| D10 | redundant `extern malloc/free` redeclarations ×2 (stdlib.h already included) + duplicate fwd decl `lzmesh_o3_tmtlo_on` after its definition | 5 |
| D06 (partial) | bogus `(void)i5v;` in `lzmesh_i5_span` (i5v is read below in trace arm) | 1 |

### ccC (enc.c 23000–34508)

| ID | Removed | Lines |
|---|---|---|
| D2 | `if (0 && wa103 && ...)` conv-improve block in `lzmesh_u37_build` (51L) + preceding 13-line comment trimmed to 2-line tombstone | 51 + 11 |
| D3 | `lzmesh_xqual_thrash` (100L; reachable only via `xqb==0`, sole caller `lzmesh_u37_build_xq` always passed `xqb=1`) + `LZMESH_XQUAL_*` defines (9) + fwd decl + `lzmesh_xqual_g` typedef + doc comments + `xqb==0`/`xqb==2` hb21 arm in `lzmesh_u37_build` + dropped `xqb` param (fwd decl/def/sole call). Wrapper kept (live, 4 callers) | 100 + ~35 |
| D4 | dead `term` computation + `(void)term;` in u37_build single-block stream loop | 4 |
| D5 | dead `v1_mask_h3` decl + `(void)` in H3 padsim fill | 2 |

### ccD (dec.c / port_cli.c) — DEAD-1..10

| ID | Removed | Lines |
|---|---|---|
| DEAD-1 | `lz_u2_kraft16_ok` fn + doc comment (def-only occurrence) | 4 |
| DEAD-2 | `lz_u2_lit_room_ok` fn + doc comment | 6 |
| DEAD-3 | `lz_u2_c14_ok` fn + doc comment | 5 |
| DEAD-4 | `lz_u2_match_take` fn + doc comment (clamp inlined at 13 sites) | 12 |
| DEAD-5 | constant-true `lz_u2_kraft1024_ok(1024)` check in degenerate leg (`lz_u2_kraft1024_ok` fn itself kept — live at sum check) | 3 |
| DEAD-6 | `LZ_U6H_V10FAIL` macro define (6L) + `#undef` (0 invocations) | 7 |
| DEAD-7 | `lz_u2_meta_val_ok` wrapper + its check (read_bits with nbits=3 masks v≤7; maxlen gate kept) | ~7 |
| DEAD-8 | `lz_c19_len_overlong_accept` stub (always `return 1`) + FAIL branch in `lz_u3_decode_len`; fail-open policy kept as 2-line comment at site + trimmed 5-line header (was 11) | ~15 |
| DEAD-9 | `port_cli.c`: `src_len==0 && src==NULL` check (read_all success always malloc'd 8192 buf) | 2 |
| DEAD-10 | `lz_u2_end_checks` return codes 17..21 → `LZ_U2_REJECT` (both callers test `!= LZ_U2_OK` only, grep-verified; census comment updated) | 0 lines (5 returns changed) |

## 2. Kept (re-verification failed or test-only-live — nothing removed)

| Item | Why kept (evidence) | Test update needed if parent removes later |
|---|---|---|
| ccC D1 `lzmesh_zedge_build` (6L + decl 1652→now) | **Test-only-live — ccC missed tests.** 5 refs in TU-include `port/tests/unit/test_zrun_edge_table.c` (lines 62,97,136,178,313). That test already DEAD-compiles at tip for unrelated `ze.hit` field (pre-existing, §Gates). Per brief prefer-keep for white-box TU-include tests (9 files include enc.c) | Replace/remove the 5 call sites in test_zrun_edge_table.c (test must first be fixed for `.hit` or retired) |
| ccB D3 `lzmesh_u35_acc_put_slow` (6L) | **Test-live.** `test_p6_u35acc.c` `t_failsafe_n` calls `lzmesh_u35_acc_put` with n=33,40,64,33 (ns[] line 131) — exercises the n>32 slow arm via TU-include | Change test's failsafe-n cases to n≤32 (contract narrowing) |
| ccB D2 `lzmesh_u35_put_slow` + `lzmesh_u35_put` wrapper + n>32 arm in `lzmesh_u35_put_fast` (~10L) | Prod-unreachable (sole caller passes sb≤31 suffix bits) BUT documented generic contract ("preserve the generic contract" in fast-half comment; acc twin is test-pinned generic API). Narrowing = contract/behavior change on a hot `always_inline` suffix-emit path. ccB rated MED risk | Narrow-contract decision + assert; no test currently exercises u35_put n>32 |
| ccB D5 i5m/i5ts passthrough vars/params (~18L) | ccB rated **HIGH**: vars threaded through `u37_parse`/`parse_L5` signatures + dummy `calloc(1)` kept for layout-perf (comment 18992-18995 orig). Hot-parse signature churn | Full param threading removal + layout-perf re-bed |
| ccB D6 vestigial params (~45L) | Zero-read params voided in bodies (`i5_direct le/i5m/i5ts`, `i5_span i5m/tdist/tm/tlo`, `i5_flood i5m/i5ts/hb/big`, `i4_windows head/prev` both twins, `slot_best ywin`, `rep_best level`, `padsim_v1 sufbits`). Each removal touches def + all callers in hot parse paths — signature refactor with perf-layout risk ≫ 45L value; not in same hunks as other removals. Only the bogus `(void)i5v` (var actually used) removed | Per-function param removal batches with perf gates |
| ccB D11 `lzmesh_p3_scalar_on` non-NEON guard (0L) | Non-NEON arm keeps fn alive via `(void)` cast; guarding def risks breaking non-NEON build for 0 saved lines | NEON/non-NEON build matrix check |
| ccB D12 RESEARCH getter arms (~395L in range) | RESEARCH-live runtime knobs (prod stubs are 1-line already). Deleting loses research toggles; ccB HIGH risk, "do not delete outright" | Move to research-only file (separate lane) |
| ccC D6 `lzmesh_wa103_probe` body (~45L prod-dead) | RESEARCH-live F1DBG diagnostic: prod path early-returns via `#if !LZMESH_RESEARCH` stub and both callers gated on `lzmesh_f1_dbg_on()` which is `return 0` in prod (body already DCE'd in prod binary). `#if`-guarding body saves 0 source lines | None needed; cosmetic only |
| ccD DEAD-11 research `lz_u3_neon_ok` gate (16L) | RESEARCH runtime scalar toggle | Loses toggle; RESEARCH-only |
| ccA P09 `lzmesh_u4_dist_split` (13L) | Test-only-live: 2 refs in TU-include `test_p11_sb_clz.c` (lines 148,164); prod uses `_nc` twin (18 sites). Per brief prefer-keep for TU-include tests | Point test at `u4_dist_split_nc` (1-line test change, med risk per ccA) |

Verified-live interleaved neighbours explicitly kept (grep): `lzmesh_u3_lazy_on` (callsite 18971 orig), `lzmesh_u3_backext`, `lzmesh_u4_token`, `lzmesh_pack1_btab`, `lg4_firsttake9`, `lzmesh_u18_g1_take`/`u18_g1_short_emit`, `lzmesh_u36_emit`/`u36m_emit` (other callers in u37_build), `lz_u2_kraft1024_ok` fn.

Deviations found vs reports during re-verification: (1) ccC D1 missed test refs (above). (2) ccB D01 missed layout_inner call site at former 11223 (all literal 1 — removal unaffected). (3) ccB D08 p23-clone lg4 vars not listed (removed under same proof). (4) ccA D15 transitive `lzmesh_u18_g1_emit` not listed (caught by warning-free gate).

## 3. Perf (gate d) — honest numbers

Harness: `port/bench/bench.c` vs tip lib (`lib_base.a` from tip build) and HEAD lib, e05 encode only, interleaved ABBA, corpus generated in scratch (`words16` = text-256k.bin ×64 = 16MiB; `dense16` = words16 with 4KiB random bursts per 64KiB ≈16MiB). ST = `LZMESH_MT_DISABLE=1`, MT = default env. **Machine load during runs: loadavg 12–17 on 18 cores (24 users, other lanes active)** — ±2% adjudication not achievable; medians swung ±9% between repeats while per-run bests stayed stable.

Run 1 (median-of-30 per side): dense16 ST −5.73% (new faster), words16 ST −2.04%, words16 MT −9.35%; best-min deltas: −3.70% / −0.58% / −0.01%.
Run 2 (median-of-30): dense16 ST +3.26%, words16 ST −8.00%, words16 MT −9.65%; best-min: −0.67% / −3.83% / −0.44%.
Run 3 (min-of-15 per invocation, 4 invocations ABBA×2, best-min): dense16 ST +0.30% (per-run mins base 42/40/40/40 vs new 41/40/45/41), words16 ST −5.27% (new mins ≤ base mins in all 4 pairs), words16 MT +15.60% (per-run mins base 33/39/46/35 vs new 41/40/44/38 — spread within each side exceeds the delta; MT workers contend with external load).

Verdict: **no regression demonstrated** — ST cells at parity-or-faster (best-mins overlap, dense +0.3%); MT cell inconclusive under external load (both sides 33–46ms spread). No consistent >2% slowdown in any cell; the >2% median swings are improvements or load noise, not regressions, so no bisect was run (bisecting under load 12+ would bisect noise). Recommend parent re-run the MT cell on a quiet machine only if a ±2% MT verdict is required before merge — removals are all in code not executed on these paths (dead fns/arms), so any MT delta would be pure code-layout luck either way.

## 4. Files changed

- `port/src/lzmesh_enc.c`: −1377 net (B1 −876; B2 −342 net; B3 enc −141 net; B4 −11 net; B5 −1)
- `port/src/lzmesh_dec.c`: −56 net (B3)
- `port/src/port_cli.c`: −2 (B3)
- This `REPORT.md` (WT root, replaces tip's readj11 report per lane convention)

Build artifacts (`build/`, `port/src/*.o`, `port/liblzmesh.a`, `port/port_cli`, unit test binaries) are gitignored and left uncommitted; working tree clean except this report commit.

CCDEADDONE removed=76funcs/1498L kept=10items(zedge_build-testlive,acc_put_slow-testlive,put_slow-contract,i5-passthrough-HIGH,D06-params,D11-guard,D12-research,wa103_probe-research,DEAD11-research,u4_dist_split-testlive) byteident=1542cells perf=no-regression-demonstrated(load12-17,ST-parity-or-faster,MT-inconclusive)
