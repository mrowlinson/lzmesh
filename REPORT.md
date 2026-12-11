# CCTESTS lane report — test-suite consolidation (ccE §2 plan)

Branch `lanes/cctests` off `95f2faf53` (readj11 tip). Tests only:
`git diff 95f2faf53..HEAD --stat -- port/src` is empty (no codec
change), battery harness untouched.

## Headline numbers

| metric | value |
|---|---:|
| Unit files | 59 → 60 (api_contract moved in) |
| Files including `test_harness.h` | 58/60 (2 documented exceptions) |
| Test-C lines, gross scaffold removed at T2 | 862 (18,168 → 17,306 over the original 59) |
| Test-C lines, net final | 693 saved (18,390 incl. root tests → 17,697 incl. 145-line harness) |
| Byte-pin check sites migrated | 21 sites in 14 files |
| Port unit gate | 60/60 files, PASS 1354, FAIL 0, XFAIL 4, XPASS 6, warnings 0 |
| Root `make test` | `ROOT-TEST-GREEN` (port unit + CLI smoke 10/10) |

Commits: `1b3c9f95c` T1 zrun fix · `0760aa454`+`c3f1ea14c` T2 harness
(+gitignore) · `d065f3089`+`ccb058fd3` T3 root consolidation ·
`d69d73c71` T4 pin migration · this report.

## T1 — `test_zrun_edge_table.c` (was the only compile-dead file)

RAM2 redesign removed `lzmesh_zedge_t.hit`; struct is now
`src/size/runs/nruns/runcap/built/failed` (`port/src/lzmesh_enc.c`
~1639). The 3 `ze.hit == NULL` uses port to OOM/lazy semantics —
`runs==NULL` alone is a *valid* empty table (no ≥64K run), so:

- one_case: `size>0 && ze.hit==NULL` → `size>0 && (!ze.built || ze.failed)`
- run_case: `ze.hit==NULL` → `!ze.built || ze.failed`
- empty-null: `ze.hit==NULL` → `ze.built && !ze.failed && ze.runs==NULL && ze.nruns==0`

Differential intent unchanged (table vs `lzmesh_zrun_edge` over
every crafted shape + fallback pins). Result: 31 pass / 0 fail.

## T2 — `port/tests/unit/test_harness.h` (145 lines)

Codec-free by construction (includes only stdint/stdio/stdlib/
string; no `lzmesh.h`, no codec calls), so white-box files include
it *after* `#include "../../src/lzmesh_enc.c"` (or `lzmesh_dec.c`)
and black-box files after `"lzmesh.h"`. Provides:

- counters `g_pass/g_fail/g_xfail/g_xpass` (unused-marked: a TU
  using only `t_pass` stays warning-free — the old per-file copies
  declared only the counters they used);
- `t_pass/t_fail/t_xfail/t_xpass` with the exact old output dialect
  (`PASS  %s`, `FAIL  %s :: %s`, …) plus `t_ok/t_bad` aliases;
- pure rnd helpers (state by pointer, seeds stay in each file):
  `th_xs32` (13/17/5), `th_rnd64shr11` / `th_rs64shr16` (13/7/17),
  `th_lcg64shr33` (MMIX), `th_lcg32byte` (1103515245). File-local
  wrappers keep old names/signatures, so every pinned random
  stream is bit-identical (verified by the unchanged green runs).
  Directly migrated: `xs32` in roundtrip/m16_shapep_eb4 (calls
  renamed); wrappers in fix3/wa103/wa104x2/wa_e05/wa_residual/
  zrun (xs_next), p2/q2 (xnext), p12/p13/parse_bound (rnd shr11),
  r105 + p5-g3 (shr16), p4/p5-w3/p6_mcopy/p6_u35acc (lcg64 shr33),
  wa_b64/wa_regress/wa_residual (lcg32). Left local as
  stream-unique: pm_diff `xnext` (xorshift64*), p11 `rng_next`
  (1664525 LCG, in the exception file);
- `th_alloc(n)` = `malloc(max(n,1))`. The per-file
  `malloc(n+1024)`/`malloc(n+64)` + oom stanzas were *not*
  mass-rewritten: sizes, labels and goto-outs differ per file and
  the stanza is one line each; the helper is available and used
  where the pin migration added new allocations.

Migration categories (mechanical, diff-reviewed per file):
A) standard `g_*`+`t_pass/t_fail[/xfail/xpass]` (50 files): defs
deleted, include inserted. B) `t_ok/t_bad` + `t_pass/t_fail`
*variables* (p12, p13, p6_u35acc, zrun): calls renamed to
`t_pass/t_fail`, variables to `g_pass/g_fail`. C) prefixed
helpers (p5 `w3_ok/w3_bad`, p6_mcopy `mc_ok/mc_bad`): renamed to
harness names. D) `test_pm_diff.c`: aggregate-counter design kept
(100k cases, MM diagnostics); only the 3 final verdict printfs
became `t_fail/t_pass` (exit codes unchanged).

Documented exceptions (local scaffold kept, still inventoried):
`test_concurrency.c` — its `t_fail` is mutex-protected (threaded
reporters); the harness `t_fail` is not thread-safe, and the file
has no `t_pass`. `test_p11_sb_clz.c` — custom 4-arg
`t_fail(name, dist, got, want)` signature reporting numeric
dist-split triples; harness `t_fail` has a different signature.

`.gitignore` gained `!port/tests/unit/test_harness.h` (the stock
`test_*` ignore pattern swallowed the header on first commit).

## T3 — root `tests/` consolidation

Coverage diff, root `tests/test_roundtrip.c` (131L, CHECK-macro,
5 corpora × 4 levels) vs port `test_roundtrip.c` (529L, 21 shapes
× 4 levels + det/scratch/undersize/refusal/comp-emit/invalid):

| root case/operation | port before T3 | disposition |
|---|---|---|
| hello38 text corpus | absent (shapes differ) | shape ported (`root-text38`) |
| ABCD period 256 / 4096 | absent (`uni-4` is bytes 0..3) | shapes ported |
| fox-sentence 32768 | text-like 2048 only | shape ported (`root-fox32768`) |
| xorshift1024 seed 0x12345678 | xorshift-3000 seed 0xC0FFEE | shape ported |
| exact-capacity decode (cap==n) | decode slack n+64 | `exactcap_one` added, all 5 root shapes ×4 |
| scratch-encode byte-identity vs NULL (corpus 0) | roundtrip-only | `scratch_enc_ident_one` added ×4 |
| determinism on short corpora | det on skew/fib/rnd3000 only | det list extended (+rtext, +rabcd256) |
| truncation (half dst) on all corpora | text2048 only | `undersize_one` loop over root shapes ×4 |
| scratch-decode, decoded_size, NULL decode | covered | already in port |

Port was *not* a superset, so the root-unique cases were ported
first (+72 runtime checks; port roundtrip 131→203 PASS), then the
root copy deleted. `tests/test_api_contract.c` moved to
`port/tests/unit/` and converted to the harness dialect
(`CHECK(cond, fmt, …)` → `t_pass/t_fail(__func__, …)` macro;
15 CHECK sites → 15, 41 runtime checks). Root `Makefile` is now a
thin wrapper: build lib+CLI, `make -C port unit`, then
`tests/smoke_cli.sh`. Root `tests/` retains only `smoke_cli.sh`
and its README (updated).

## T4 — byte-pin → size-gate migration (14 files, 21 check sites)

Formula per ccE §2.5 / `test_s3_padsim.c` `one_case_le` precedent:
`0 < outlen ≤ Apple_pin_len` + determinism + roundtrip/extraction.
Most shaper helpers already had det+roundtrip after the pin check;
only the pin condition changed (check-site count ±0). Golden
arrays are retained only as pin lengths (`sizeof` at call sites);
`EXP_F5_TERM32` (m27) and `EXP_L0E` (m30) were sizeof-only after
migration and are replaced by `*_LEN` constants (clang
`-Wunneeded-internal-declaration`). Canonical-RAW constructor pins
(`raw_exact_one` in m22/m27/m29) are not Apple goldens — the
expected bytes are built in-test — so they became RAW-emission
pins (`tag==0x00 && len==n+6`, det+roundtrip kept, constructor
deleted), preserving their veto-cell intent.

| file | pin site(s) | now |
|---|---|---|
| test_m22_shaper.c | comp_exact_one, raw_exact_one | len≤pin; tag+len RAW |
| test_m25_shaper12.c | comp_exact_one | len≤pin |
| test_m25_shaper12_veto.c | comp_exact_one | len≤pin |
| test_m26_shaper12b.c | comp_exact_one | len≤pin |
| test_m26_shaper12b_veto.c | comp_exact_one | len≤pin |
| test_m27_e2c_veto.c | comp_exact_one, raw_exact_one, f5_one | len≤pin; tag+len RAW; len≤32 |
| test_m27_tokrepeat.c | comp_exact_one | len≤pin |
| test_m29_e2b_term.c | comp_exact_one, raw_exact_one, cap_one | len≤pin; tag+len RAW; need-cap len≤32+tag01 |
| test_m30_shaper12cd.c | comp_exact_one, E-L0 block | len≤pin; E-L0: len≤87∧roundtrip (XFAIL→PASS) |
| test_m32_slots_fixa.c | comp_pin_one | len≤pin |
| test_p3n1_extend.c | run_one fixture check | len≤pin (len via `fx_*_len`) |
| test_r105_fable.c | t_vectors enc-ident, t_h6 FNV | len≤orc_len∧det; FNV retired, len≤pin∧det (+1 site) |
| test_s3_padsim.c | one_case_sel (+file wrappers) | len≤pin∧det∧extraction (+1 site) |
| test_boundary.c | edge_vectors enc1 WANT[7] | len≤7∧roundtrip (array deleted) |

Kept untouched, by design: white-box differential pins (all
enc.c/dec.c includers incl. m29/m27 internal checks beyond the
sites above), decode-side pins (`memcmp(dec, want)` plaintext,
e00 oracle-stream decode vectors), determinism memcmps
(`enc` vs `enc2`), and concurrency's self-reference compare.
One intentional flip: m30 `shaper12cd-L0 E n=315` XFAIL→PASS —
bytes differ from oracle (pack1 tie-break R4-A4) at equal length
87, which the size gate accepts; roundtrip leg added.
`test_e00_vectors.c` reads `*-want.bin` only as *decode* fixtures
(oracle streams decoded to plaintext) — not an encode pin.

## Assert-count table (check sites, before → after)

Sites = `t_pass/t_fail/t_ok/t_bad/t_xfail/t_xpass` call sites
(definitions excluded; api_contract counted by CHECK sites).
Baseline = `95f2faf53`. Every file ±0 except the documented
additions below the table.

| file | before | after | | file | before | after |
|---|---:|---:|---|---|---:|
| test_api_contract.c (new in port) | 15 CHECK | 15 CHECK | | test_p3n1_extend.c | 5 | 5 |
| test_boundary.c | 26 | 26 | | test_p4n3_gate.c | 18 | 18 |
| test_comp_roundtrip.c | 20 | 20 | | test_p5_wordload.c | 21 | 21 |
| test_concurrency.c (exception) | 11 | 11 | | test_p6_mcopy.c | 7 | 7 |
| test_e00_vectors.c | 9 | 9 | | test_p6_u35acc.c | 17 | 17 |
| test_fix3_cut.c | 26 | 26 | | test_parse_bound.c | 20 | 20 |
| test_framing.c | 14 | 14 | | test_pm_diff.c | 0 | 3 |
| test_huff_suffix.c | 9 | 9 | | test_q2_splitemit.c | 12 | 12 |
| test_m16_db7.c | 7 | 7 | | test_r105_fable.c | 17 | 18 |
| test_m16_mtf_za.c | 7 | 7 | | test_roundtrip.c | 32 | 39 |
| test_m16_shapep_eb4.c | 27 | 27 | | test_s3_padsim.c | 12 | 13 |
| test_m19_c21.c | 6 | 6 | | test_wa103_desert.c | 37 | 37 |
| test_m19_cli_cap.c | 31 | 31 | | test_wa104_fix4.c | 10 | 10 |
| test_m19_m12.c | 20 | 20 | | test_wa104_xqual.c | 9 | 9 |
| test_m19_shapep_long.c | 16 | 16 | | test_wa_b64_e01.c | 8 | 8 |
| test_m21_shapep_suf.c | 23 | 23 | | test_wa_e05.c | 7 | 7 |
| test_m21_wrap_split.c | 8 | 8 | | test_wa_regress.c | 7 | 7 |
| test_m22_e2a.c | 18 | 18 | | test_wa_residual.c | 7 | 7 |
| test_m22_shaper.c | 20 | 20 | | test_zrun_edge_table.c | 13 | 13 |
| test_m23_match_wrap.c | 5 | 5 | | test_m25_shaper12.c | 15 | 15 |
| test_m24_e2a_tail.c | 7 | 7 | | test_m25_shaper12_veto.c | 10 | 10 |
| test_m24_u6q_dec.c | 5 | 5 | | test_m26_shaper12b.c | 15 | 15 |
| test_m27_e2c_veto.c | 22 | 22 | | test_m26_shaper12b_veto.c | 10 | 10 |
| test_m27_tokrepeat.c | 9 | 9 | | test_m29_e2b_term.c | 17 | 17 |
| test_m30_shaper12cd.c | 17 | 17 | | test_m30_shaper12cd_veto.c | 5 | 5 |
| test_m31_b1_len.c | 8 | 8 | | test_m31_b3_index.c | 5 | 5 |
| test_m31_q1_gate.c | 2 | 2 | | test_m31_q1_skip.c | 11 | 11 |
| test_m32_slots_fixa.c | 9 | 9 | | test_mtf.c | 10 | 10 |
| test_p11_sb_clz.c (exception) | 12 | 12 | | test_p12_w8_skip.c | 4 | 4 |
| test_p13_rank_msort.c | 2 | 2 | | test_p2_tailsplit.c | 17 | 17 |

Documented deltas (additions only, nothing dropped):
`test_pm_diff.c` +3 (implicit FAIL/PASS printfs → harness
reporters, T2); `test_roundtrip.c` +7 (`exactcap_one` 4 sites +
`scratch_enc_ident_one` 3 sites, T3 root-case ports);
`test_r105_fable.c` +1 and `test_s3_padsim.c` +1 (determinism /
extraction asserts added by the T4 formula). Root
`test_roundtrip.c`'s 11 CHECK sites are subsumed by the ported
cases above (its runtime checks are the +72).

## Gates (all run in this WT, foreground)

- `make -C port clean && make -C port unit` → exit 0; 63 `cc`
  lines (3 lib + 60 tests), **0 warnings**; PASS 1354, FAIL 0,
  XFAIL 4, XPASS 6. (59-file stage after T2 was PASS 1240;
  +41 api_contract +72 ported root checks +1 m30 flip = 1354.)
- `make test` (root) → exit 0, `ROOT-TEST-GREEN`; CLI smoke
  10/10 PASS (e00/e01/e05/e09 roundtrip, determinism, garbage
  refusal ×4, empty-enc). 0 warnings.
- Port battery `make smoke`: **not run** — needs the prebuilt
  Apple oracle at `port/../tmp/portrepo/oracle_probe`, absent in
  this worktree (verified by `ls`; pre-existing scratch artifact,
  not produced by this lane). The root CLI smoke above is the
  smoke gate that runs without it; battery behavior unchanged
  (no harness/src changes).
- Per-file runtime spot evidence: zrun 31/0, api_contract 41/0,
  port roundtrip 203/0, all 14 pin-migrated files green
  individually before the full-suite runs.
