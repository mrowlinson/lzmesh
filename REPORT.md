# ccimplineff — INEFF-category cleanup implementation

Base: tip `7a3c7521b` (branch `lanes/ccimplineff`). Scope per brief: behavior-preserving INEFF fixes only (builtins, memset/clear elimination, recomputation hoists, loop-form). No dedup unification, no parse-decision changes, no API/env semantics changes, no style churn. Baseline `-Wall -Wextra` = 0 warnings before and after every item (verified per rebuild).

Method: every INEFF row from ccA (10), ccB (11), ccC (7), ccD (4) re-verified live on current tip (line numbers shifted by ccimpldead/ccimplsafety merges; symbols all still present). ccTools clone/warning census reviewed: clones are dedup (out of scope), warnings are style classes (out of scope). Each landed item staged as its own commit with census-spot + ABBA micro-gate. Scratch builds under lane `tmp-api-tmp/` only; WT tree clean.

## Per-item verdicts — landed (10)

| Item | Change | Proof / byte gate | Perf micro (ABBA geomean improve%) |
|---|---|---|---|
| ccA I01 | `u2_log2_u64`, `u4_clz32`, `pack1_w23` + 2 hb=log2 loops → `__builtin_clz/clzll` (v==0 guards kept) | Equivalence harness 33,166,663 cases, 0 mismatch; census spot 224+224 | enc −1.78% (noise band ±1.6%; per-setup-call) |
| ccD INEFF-1 | dec RAW hand copy loop → libc `memmove` (local extern, file convention) | memmove ≡ old loop for all overlap cases; census 168+168 | dec −0.44% non-floor (noise; RAW share small on corpus) |
| ccB N01 | J4 `backext` captured once in gate arm at parse/parse_L5/p23 (pure; short-circuit preserved, recompute only when earlier arm passed) | Census 120+120 | enc +0.61% |
| ccB N09 | `g6_vreset(hb)`: clears 2^hb/8 prefix (32KiB @hb18) not full 256KiB; hb≤21 clamp | Slot bound: all vset/vget slots are `h1/h2(w,hb)<2^hb`; census 280+280 | enc −1.27% (noise; traffic cut by construction) |
| ccA I02 (pack1) | base sort insertion → existing `pm_msort` (nxt scratch); `pm_sort` deleted | Total order (weight,poolidx) ⇒ unique output; harness 209,841 cases 0 diff; census 280+280 | enc −2.24% (noise; dec control +1.13%) |
| ccD INEFF-3 | port_cli: scratch query 0 ⇒ invalid level ⇒ exit 10 before retry loop | Probed query: valid levels ≥4096, all else 0, all sizes; selector matrix 45 cells identical incl rc/stderr | error-path only, no claim |
| ccA I07 | u4_pm_pass 4 zero loops → `memset` (lens×2, nlc, nested sel clear L×bs contiguous) | Object text −16B (nested clear was not idiom-converted); census 336+336 | enc −2.53% (noise) |
| ccB N11 | `i5_on` snapshot once per parse (7 loop sites; level never mutated) | Object text −524B; census 224+224 | text-1m e09 enc +9.51%; geomean enc −0.50% |
| ccD INEFF-2 | `rd32le/rd16le` via `mc_ld32/16` on LE hosts; byte-assemble kept on BE | Asm −9B; census 192+192 | dec −2.37% (noise; per-block reads) |
| ccB N03 | H6 prefilter counts shadows to cap; full table resumes at jresume (insert-only prefix rebuild) | Query table-independence (same prefix, ≤½ load, first-pos-wins); census 384+384 incl 2048-boundary + near6 | e01 enc −1.91% (noise; win only on full-scan inputs) |

Commits: `06be86114` I01, `00fcabdf8` INEFF-1, `1658bb39d` N01, `c1d1f063f` N09, `bdce713f8` I02, `0873fcfda` INEFF-3, `80858ba16` I07, `66f7a6655` N11, `eb5c5c704` INEFF-2, `fb3e43d9e` N03. Total diff vs tip: 3 files, +109/−109.

## Skipped (22) — all re-verified still live on tip

- ccA I02 u4-half: insertion sort by (freq,sym) still at `lzmesh_u4_pm_pass`; no existing msort for that key — new sort code beyond the item's EstL-0 swap; pack1-half effect below resolution. Skipped.
- ccA I03/I04/I05/I06/I08: want/emit multi-pass rescans, double-emit arms, MT geometry pre-scans, discarded layout outputs. HIGH-risk P05/P06-class restructures of pinned parse/emit semantics. Skipped (outside small-fix scope).
- ccA I09: getenv caching skipped BY DESIGN per brief — per-call env reads (13 `lzmesh_mt_env_u64` sites incl public scratch query) are observable embedder semantics; caching is a behavior change.
- ccA I10 / ccB N02: O(n²) fresh6 scans (`u35_no_fresh6`, `u35m_has_fresh6`) still live. Hash-set rewrite changes cert-gate logic (soundness); corpus early-exit makes quadratic fast on gate cells; adversarial worst case not in gates. Skipped.
- ccB N04/N05/N06/N10: REP-hit re-probe, u36m block triple-walk, H6 plan×3, f2_est mallocs. HIGH-risk parse restructuring. Skipped.
- ccB N07: want-only lengths variant would change want-path computation (gate consumes exact lengths solve). Skipped.
- ccB N08: padsim_v1 acc snapshot copies; pointer-swap refactor of sim rollback state (MED). Skipped.
- ccC I1–I5: probe-memo threading, wa103 buffer reuse, G1 measure-only swap, fix3/fix4 cut caching, arena/lane reuse in/around 2111-line `u37_build`. MED/HIGH build-pipeline refactors. Skipped.
- ccC I6: keep-best combo-score dedup must preserve tie order through `r6_fo_part` scoring; unproven. Skipped.
- ccC I7: wa103 distinct+b64 merge is correct but unreachable on corpus (qualifiers early-return below 32–128KiB gaps; corpus gaps ≤542B) — no gate cell can show an effect. Skipped.
- ccD INEFF-4: Huffman buffer carve from caller scratch changes the scratch-layout contract (API semantics, MED). Skipped per brief.
- ccTools: 48 clone clusters = dedup question (explicit DO-NOT); 146 expanded warnings are style classes (decl-after-statement/shadow/sign-conversion). Skipped per brief.

## Final gates

(a) Byte-identity: **1856 enc cells + 1856 dec cells, 0 diffs, 0 roundtrip failures** (7 patterns × 33 sizes × 2 reps × {e00,e01,e05,e09}, plus 8MiB MT cells e05/e09 ×3 patterns). Spot gates per item above all clean. Any intentional semantic touch: none — nothing reverted, nothing needed reverting.

(b) Tests: `make test` green in scratch copy (`ROOT-TEST-GREEN`: port unit 60 files + root CLI smoke incl determinism/empty/garbage). Port unit subset under ASan below.

(c) Perf — ABBA rotating, medians, `taskpolicy` pin both sides, improve% = (base−new)/base:
- ST aggregate (31 reps, 18 enc / 12 dec non-floor cells; text/dense/periodic 256KiB–1MiB + corpus): enc **+1.01%** (gate ≥ −2% PASS), dec **+2.20%** (gate ≥ −1% PASS).
- MT aggregate (21 reps, 8MiB text/periodic, e01/e05/e09): enc **+0.58%** (gate ≥ −3% PASS), dec-of-MT **+1.69%**. (First 11-rep MT run read dec −4.83% — load noise at loadavg 12–17; 21-rep re-measure supersedes.)
- Best win cell: mixed-128k e05 dec **+7.58%** (ST final). Notable item cell: text-1m e09 enc +9.51% at N11 micro-gate.
- Dense MT spot (bench harness crashes on dense — see Findings; CLI-timed instead, 21 reps spawn-included): e01 +0.31%, e05 −2.90%, e09 −2.62%.
- Noise floor measured on identical-code ABBA: enc geomean −1.61% @21 reps (box load 11–17, 22–24 users). ST/dec aggregates exceed the noise band; per-item micros mostly inside it — reported as such, no per-item perf claims beyond N11's e09 cell and the dec aggregate.

(d) ASan spot (touched paths): bench 5 files × levels 0/1/5/9 enc+dec clean rc=0; ASan census 72+72 cells identical; unit under ASan: roundtrip 203/203, e00-vectors pass=4 xpass=6 fail=0, pm-diff 100134 cases 0 mismatch, huff-suffix 18/18.

## Findings (pre-existing at tip, out of INEFF scope)

- `port/bench/bench.c` harness segfaults deterministically on dense inputs at certain (size,level): baseline binary dense-1m e05 + dense-8m e09; new-layout binary dense-8m e01. The library itself is fine — CLI encodes/decodes those exact cells byte-identically (census). Harness-side UB (suspect dst-capacity handling in bench.c); layout-sensitive manifestation. Recommend a bench-harness fix lane.
- Box heavily loaded all wave (loadavg 11–17 on 18 cores): ABBA geomean noise ±~1.5% @21 reps despite pinning. Final ST gate used 31 reps.

CCINEFFDONE items=10/22 byteident=1856 perf=PASS-ST+1.01/MT+0.58/dec+2.20 best=mixed128k-e05-dec+7.58%
