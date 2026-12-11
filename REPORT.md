# CCDUPDEC — decoder token-body unification (dec.c x13 copies)

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ccdupdec/wt/r`, branch `lanes/ccdupdec` off tip `7a3c7521b`. Scratch: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ccdupdec/tmp-api-tmp/` (TMPDIR there; no `/tmp`, no repo `tmp/` writes).
- Scope honored: `port/src/lzmesh_dec.c` only (+560/-2285 vs tip). No format, encoder, or API changes. No guard lines changed: ccimplsafety guards and CCD proof-carried sites (CCD-U1/U1-tier2/U2/U4) keep their call-site budgets verbatim; only the 13 token bodies were macro-templated.

## Result (numbers first)

- Token-body copies: **13 -> 3** (`LZ_GRP_SLOT` macro, `LZ_SGL_SLOT` macro, generic loop kept specialized).
- `lzmesh_dec.c`: 5697 -> 3972 lines (**1725 lines saved**).
- Object code vs tip: stages S1-S3 byte-identical `lzmesh_dec.o` (sha256 `993392ca...` both sides); S4 differs in **15 bytes** (register rename w8/w9 + `nd++` reorder in relaxed new-dist leg, objdump-verified, same instruction count).
- Gates green at every stage (details below): valid decode **308/308 cells**, malformed parity **1904/1904 pairs** (952 cases x 2 cap modes), ASan+UBSan **180/180 clean**, perf ABBA path medians **+0.00%**, `make test` **ROOT-TEST-GREEN**.

## Copy inventory on tip 7a3c7521b (13 bodies, DUP-1)

Variation axes found: **level = none** (bodies are level-agnostic; level only shapes encoder streams). **RAW/COMP** = fetch-mode axis (ptr-direct vs REPEAT/NULL/ss_byte selects fast/eq vs generic). **Fast/slow path** = `room>ds` fast loop vs `room==ds` eq out-of-line vs generic (`room<ds` cap partials). **Advance mode** = common `w_tot+wblk` dst cursor, but dist/bitpos cursors differ (grouped `skK` snapshots, singles live `bitpos[lk]`, relaxed local `nd` committed after loop, generic struct `lanes->l[lk].bitpos`). Sub-axes: suffix proof regime, cap semantics, recents representation (`r0..r3` scalars vs `recent[]` array), match-copy tails (U16 leg present only in grouped+relaxed), TSPEC census counters (fast grouped slots only).

| # | Copy (tip lines) | Axis values | Verdict |
|---|---|---|---|
| 1-8 | Fast grouped slots x8 (3182, 3368, 3554, 3740, 3926, 4112, 4298, 4484; 186 lines each) | ptr-direct, room>ds, unchecked ld64 suffix (M72/K16), no cap leg, TSPEC on | **Mechanical**: token-diff identical modulo `KK`/`SKK`/`RT` (r3,r2,r1,r0 x2). S1 macro, S2 merged. |
| 9 | EQ grouped macro `LZ_EQG_SLOT` (2435-2571) + 8 invokes | ptr-direct, room==ds, unchecked ld64 (M72/K16), cap leg, no TSPEC | Same body as #1-8 modulo TSPEC sites + cap leg (token-diff). S2: merged into `LZ_GRP_SLOT(KK,SKK,RT,CAPLEG,TSPEC_ON)`, literal flags fold dead legs. |
| 10 | Relaxed group loop (4685-4931) | ptr-direct, room>ds, unchecked ld64 (M72/K16 or tier2 M16/K3), `nd` cursor, U16 leg, no dist check (entry reserves 8) | Singles-shaped with relaxed proof regime. S4: `LZ_SGL_SLOT` MODE=2. |
| 11 | Fast singles (4942-5191) | ptr-direct, room>ds, checked suffix window+fallback, dist check, clears margins on new-dist, no U16, no cap | S3: `LZ_SGL_SLOT` MODE=0. |
| 12 | EQ singles (in `lz_u3_replay_eq`, 2785-3054) | ptr-direct, room==ds, margin-refresh suffix (CCD-U2 budget) + checked fallback, cap leg, `mleft` decrement, `gleft=0`, no U16 | S3: `LZ_SGL_SLOT` MODE=1. |
| 13 | Generic loop (5211-5437) | all fetch modes (REPEAT fill/ptr/ss_byte), room<ds cap partials (lit+match), bounds-first suffix, `recent[]`+helper calls after copy, no lit_f==0 skip, extra `lit_used>lit_n`/`wblk>ds` guards, C13 via function, memcpy/match_copy only | **KEEP specialized.** Divergence is real: cold-path mode/cap semantics, not mechanical. Forcing it into the singles macro would duplicate both bodies inside the macro (no savings) and risk hot-path layout. |

`LZ_SGL_SLOT(TOKIDX, DISTIDX, SUFFIX_MODE, CAPLEG, U16LEG, MARGIN_DEC, GLEFT_CLEAR, GLEFT_VAR)`: MODE 0=checked (fast), 1=eq margin-refresh, 2=unchecked margin (relaxed). All flags literal at the 3 invocations, so non-taken legs fold away; suffix proof regimes stay per-mode (MODE=2 unchecked only under relaxed budgets, MODE=1 margin window only under eq refresh budget, MODE=0 checked). `GLEFT_VAR` is a dummy (`margin_ok`) at GLEFT_CLEAR=0 sites so dead branches name-check in scopes without `gleft`.

## Stages and gates (fail -> revert stage; none reverted)

| Stage | Change | dec.o vs tip | (a) valid | (b) malformed | (c) ASan | (d) perf ABBA | (e) make test |
|---|---|---|---|---|---|---|---|
| S1 `8be31bf3a` | 8 fast grouped slots -> `LZ_FASTG_SLOT` macro | identical | 308/308 | 1904/1904 | 180/180 | path medians +0.00% | GREEN |
| S2 `501e08450` | fast+EQ grouped -> one `LZ_GRP_SLOT` | identical | 308/308 | 1904/1904 | 180/180 | path medians +0.00% | GREEN |
| S3 `c63392d71` | fast+EQ singles -> `LZ_SGL_SLOT` MODE=0/1 | identical | 308/308 | 1904/1904 | 180/180 | path medians +0.00% | GREEN |
| S4 `7ace94da2` | relaxed loop -> `LZ_SGL_SLOT` MODE=2 | 15 bytes (regrename/reorder) | 308/308 | 1904/1904 | 180/180 | path medians +0.00% | GREEN |

Gate definitions (harness in scratch `gate.py`/`perf2.py`/`decbench2.c`, oracle = fresh `oracle_probe` build from `port/tests/battery/oracle_probe.c`):

- (a) 77 inputs (text/rand/zeros/patterns/mixed/records/sparse/sequences/alphas + 3 bench corpus; sizes 1B-256KiB incl. 64KiB block edges) x levels e00/e01/e05/e09 = **308 cells**. Per cell: candidate decodes own stream (exact walk cap and slack cap), candidate decodes Apple oracle stream (slack and exact cap), Apple decoder decodes candidate stream. Byte-equal to original required.
- (b) 952 mutated streams (truncations, byte flips, zero-runs, append-garbage, deletions; from candidate+oracle encodings of 18 inputs x 4 levels) x 2 cap modes (orig+1024, 37) = **1904 pairs**. Candidate rc+stdout compared to tip binary per pair.
- (c) ASan+UBSan (`-fsanitize=address,undefined -fno-sanitize-recover=all`) on 160 malformed runs + 20 valid decodes per stage; rc in {0,10} and empty sanitizer stderr required.
- (d) ABBA rotating `decbench2` (pre-encoded streams, dec-only reps, `taskpolicy` P-core pin; host load ~21/18cpu during runs): 15 invocations/side x 31 reps = 465 samples/cell/side, per-rep paired median ratios, levels 0/1/5/9 x cap modes slack64/exact. Per-path medians (text-256k/mixed-128k/zeros-64k): **+0.00% every stage**; worst cell +0.87% (within identical-binary control noise: base-vs-copy control showed path medians +0.00%, worst cell +2.07%). Zeros cells are timer-floor, recorded not gated.
- (e) root `make test` (port unit suite + CLI smoke): ROOT-TEST-GREEN every stage. Census config `-DTSPEC_CENSUS -DT9D5_D_COUNT` syntax-clean on final tree.

CCDUPECDONE copies=13->3 linesSaved=1725 decident=308 malformed=1904 perf=PASS
