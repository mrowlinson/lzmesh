# poison2 — B6 poison positive-control + alignment builds, B7 odd-W exhaustive sweep, B9 class-A traps

Base tip `ccf08c78d` (lanes/poison2). Scratch/TMPDIR (only):
`/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/poison2/tmp-api-tmp/`
(harnesses `work/src/`, binaries `work/bin/`, evidence `work/ev/`).
WT codec change: one gated macro only (poison gutter width,
default 64B stock, default-off; see B6). All mutation/trap
instrumentation lives in scratch copies with provenance scripts
(`work/src/make_mut.py`, `work/src/make_traps.py`; diffs in
`work/ev/mut_src.diff` / `work/ev/trap_src.diff`) — nothing
instrumented ships in release code.

B10 already closed by evidence (recorded TSAN_OPTIONS exitcode=99 lane legs;
parent leg default exitcode=66 rc=0) — not rerun, cited here per brief.

## B6 positive control — FIRED 23/23 (per carver + streaming sessions)

Mutation build: scratch copy of `lzmesh_enc.c`
(`-DLZMESH_DEBUG_POISON -DLZMESH_DEBUG_MUTATE`, ASan) with a pure
write/read of `payload[req]` — the first poisoned gutter byte
(carve_end+1) — at each carver site, gated by `LZM_MUT=<id>` and
`LZM_MUT_SESS=<n>` (0=any; workspace session counts successful
`ws_activate` calls, stream-init counts inits, stream-update counts
copy steps, seg-reset session = 1-based segment number). Driver:
`work/src/mut_driver.c` (direct workspace-allocator cases via the
exported `lzmesh_internal_ws_*` symbols + public-API cases).
Negative control (mutation off): ws1–ws4, streaminit/upd/seg, enc,
dec all SURVIVED rc=0.

| carver / surface | mut | mode | sess | ASan result |
|---|---|---|---|---|
| ws alloc_locked carve (write) | 1 | ws1 (direct) | any | use-after-poison WRITE rc=-6 |
| ws alloc_locked carve (read) | 11 | ws1 | any | use-after-poison READ rc=-6 |
| ws realloc shrink-keep | 2 | ws2 | any | fired rc=-6 |
| ws realloc grow-inplace | 3 | ws3 | any | fired rc=-6 |
| ws realloc grow-alloccopy | 4 | ws4 | any | fired rc=-6 |
| ws alloc via encode_ex scratch | 1 | enc (public) | any | fired rc=-6 |
| ws alloc via decode scratch (Huffman) | 1 | dec (public) | any | fired rc=-6 |
| prev-overlay keys gutter | 6 | overlay (12MiB e01) | any | fired rc=-6 (probe armed) |
| prev-overlay poss gutter | 7 | overlay | any | fired rc=-6 (probe armed) |
| stream hist poison (init) | 8 | streaminit | 1 / 2 / 5 | fired all three |
| stream seg poison (init) | 12 | streaminit | 1 | fired rc=-6 |
| stream seg slack (update copy) | 9 | streamupd | 1 / 2 / 5 | fired all three |
| stream seg slack (read) | 14 | streamupd | 2 | fired rc=-6 |
| stream seg re-poison (segment reset) | 10 | streamseg | 1 / 2 / 5 | fired all three |
| ws session reuse (same scratch) | 1 | wssess | 1 / 2 / 5 | fired all three |

**23/23 fired once** (each subprocess aborts at the first touch;
full table + per-case logs in `work/ev/mut/mut_summary.tsv`).
Re-poison at reset is verified on every surface: workspace
re-activate (deactivate unpoisons the block; activate re-poisons
pad/reserve/wilderness and each carve re-poisons its gutter),
stream init (hist+seg), segment reset (`encode_segment` re-poisons
the whole seg), and update copy steps 2..N (only the copied prefix
is unpoisoned). No instrumentation fix was needed; no scratch-reuse
gap found in real code paths (the untouched poison build passes
the alignment suite below at 0 faults).

## B6 alignment — gutter {8,24,64} × randomized base offset: 636/636 identical

Suite (`work/src/psn_harness.c`, pattern from the invariance lane:
scratch-entry `encode_ex` at query+2MiB slack vs malloc-entry at
the same cap, roundtrip on success): 37 census-subset files × 4
levels = 148 cells (592 cap-rows at {plen−1, plen, plen+1, bound})
+ 11 family cells (h3_multi, cls8 true/fake/mut4096, gcd
4096/2048/4097 tiles, hex300k; 44 cap-rows) = **159 cells / 636
cap-rows**. Scratch base offset randomized per scratch encode
(`PSN_OFFSET_RAND`): 231 distinct offsets 0..254, all 16 residues
mod 16 covered, per gutter.

| gutter | rows | scratch==malloc | roundtrip fail | vs gutter64 |
|---|---|---|---|---|
| 8 | 636 | 636/636 | 0 | 0 diffs (ret+sha all rows) |
| 24 | 636 | 636/636 | 0 | 0 diffs |
| 64 | 636 | 636/636 | 0 | — |

ASan poison build, 0 faults, stderr empty all runs
(`work/ev/align/g{8,24,64}-{suite,fam}.tsv`). Gutter width is now
configurable in WT via `-DLZMESH_DEBUG_POISON_GUTTER=8|24|64`
(default 64; overlay poss offset derived from gutter width) —
gated, default-off, release bytes untouched (Gates).

## B7 odd-W exhaustive sweep — CLEAN (roundtrip + chunk invariance); one documented buffer-parity diff

API fact first: streaming window W is bounded to
[256KiB, 32MiB] (`LZMESH_STREAM_WINDOW_MIN/MAX`), so literal
W ∈ 1..64 (and 262143, 33554433, 3·2²⁴) correctly refuse
(`ctx_size==0`, 64+3 checks, `rejects bad=0`). The effective
exhaustive sweep therefore enumerates, deduped/sorted:
{256KiB+d, d=1..64} ∪ {2^k−1, 2^k, 2^k+1, k=18..25} ∪ {3·2^k,
k=17..24} ∩ [MIN,MAX] = **92 accepted W values** (covers every
residue mod 16 at the smallest magnitude, where the R3-3
align16 anchor bug lived, plus ±1 around every power of two and
3·2^k steps up to the 32MiB history max).

Files (4MiB each): rep251 (pure period-251), rep4096flip
(period-4096 tile, seeded flips), rand4m (random). Feed chunk
patterns: {W, period−1, period, period+1, seeded-random 1..8192}
(period per file; rand4m uses 251). Levels: **all four**
{e00,e01,e05,e09} × 92 W × 3 files × 5 patterns = **5520 stream
encodes** (`work/src/b7_harness.c`, evidence `work/ev/b7/*.tsv`).

| level | encodes | roundtrip==source | chunk-invariant (5 patterns/W/file) | single-seg == buffer |
|---|---|---|---|---|
| e00 | 1380 | 1380/1380 | 0 divergent groups | 10 W × 3 files all equal |
| e01 | 1380 | 1380/1380 | 0 | all equal |
| e05 | 1380 | 1380/1380 | 0 | all equal |
| e09 | 1380 | 1380/1380 | 0 | except below |

Buffer comparison: single-segment configs (seg ≥ 4MiB ⇔ W ≥
8388607, 10 W values) byte-equal buffer encode at e00/e01/e05.
One enumerated diff class: **e09 rep4096flip at those 10 W**
(50 rows incl. patterns; 1 distinct byte stream): stream plen
91575 (sha `50362a…`, identical to e01/e05 whole-stream bytes)
vs buffer e09 plen 91760 (`aa5db7…`) — stream seg0 is stock
`encode_whole`, buffer e09 dispatch adds its own legs
(documented streaming/buffer divergence class, test_streamrep
header); roundtrip holds and the stream is 185B *smaller*, so
this is not an anchor/corruption bug and no fix is applied
(B7 fix criterion was anchor-general corruption: none found).
Multi-segment stream plen vs buffer (W-pattern rows): deltas
range −5007B..+54355B by file/level (smallest W worst;
rep251/rand4m ≤ +1254/+75B) — documented size/retention knob
behavior. ASan spot shard (e05, W idx 0–3): 60/60 rt clean.

No anchor-general bug: the R3-3 aligned-anchor fix holds at
every residue/magnitude/level. **B7 CLEAN, no fix.**

## B9 class-A traps — 0 hits (corpus + ≥1h fuzz); class-A confirmed by mechanism

Method: regenerated the missed-branch list at this tip from the
committed 411-seed corpus (coverage replay reproduced archcov
exactly: dec.c 85.29% branches, 395 summary-missed, 579 distinct
sites / 1102 annotations). Archcov collapsed those to 131
distinct-site class-A outcomes; the finer regenerated enumeration
is 203 (line:col,outcome) pairs over 136 lines. Every regenerated
outcome is assigned in `work/ev/trap-mapping.tsv`: **134 trapped**
(dominating-invariant `LZM_TRAP(id)` assertions, 72 distinct IDs,
scratch copy only via `work/src/make_traps.py` → `work/trap_src/`,
`-DLZMESH_DEBUG_TRAPS`, raise(SIGTRAP) with a driver handler that
saves the current input) and **69 skipped with stated reason**:
B-closed hand-seed legs (2511/2524/2589/2607, suffix overrun 2869),
margin-proof lane operands (2796–2804, proof-fail declines to the
checked path), fast-path selection/clamp legs (2613/2629/2632/
2636/2723/2846/2856/2864/2897/2902/2955/2960/2961/2973/3557/3581),
reachable declines (2811/2816 dist-exhausted, 3262/3501
lanes==NULL gate, 3339/3407/3436 proof-fail, 3665 lanes==NULL
suffix), OOM-only alloc-fail (2263), and the call-site-gated
overlap operand (3923, dominated at the strict callsite by the
scap≥65536 gate; a function-level trap would false-fire at other
callers). No trap ships in release code (scratch copy only; WT
dec.c untouched, `git diff ccf08c78d -- port/src/lzmesh_dec.c`
empty).

Trap-specification corrections during corpus validation (not
codec bugs): trap89 refined to the parsed-or-zeroed lane
invariant (fetch zeroes lanes; seed `a0233-c0004-b1-byte10C7`);
trap50 re-anchored from read_bits (live fail) to suffix_bits;
trap65 removed (lane_p==NULL reachable decline on unparsed
lanes; seed `s0048-f02722`). Final trap set frozen before fuzz.
Handler self-test verified (sigtest rc=99, input saved).

Corpus: trap+ASan/UBSan replay driver over all 411 committed
seeds (full fuzzdec sequence + API edges + every-prefix walks):
rc=0, **0 trap hits**.

Fuzz: standalone mutational driver (fuzzdec TestOneInput
sequence, deterministic replay mode) over the 411 seeds, trap
build + ASan/UBSan, foreground 600s chunks (masters 2001–2006):

| chunk | master | execs | elapsed | traps | ASan/UBSan |
|---|---|---|---|---|---|
| 1 | 2001 | 7,920,000 | 600.06s | 0 | 0 |
| 2 | 2002 | 15,020,000 | 600.02s | 0 | 0 |
| 3 | 2003 | 14,895,000 | 600.18s | 0 | 0 |
| 4 | 2004 | 14,870,000 | 600.03s | 0 | 0 |
| 5 | 2005 | 14,540,000 | 600.15s | 0 | 0 |
| 6 | 2006 | 15,105,000 | 600.10s | 0 | 0 |

Plus 60s smoke (master 1001: 1,035,000 execs, clean). Campaign
total: **83,385,000 execs over ~62min wall**, all rc=0.

**Zero trap hits across corpus + ≥1h fuzz: archcov class-A
confirmed by mechanism.** No reclassification, no codec fix.

## Gates

- Census-subset plen vs tip `ccf08c78d` (instrumentation off):
  37-file corpus × 4 levels = 148 cells, tip vs WT sha256+plen
  **diff empty (148/148)**.
- `make test` (traps/poison off, scratch tree copy): **GREEN**,
  `ROOT-TEST-GREEN` rc=0, 0 FAIL lines.
- ASan spots: poison suite all gutters clean (above);
  test_api_contract ASan+UBSan 235 pass 0 fail; B7 ASan shard
  clean; trap corpus/fuzz ASan clean (B9 below).

## Commits

- `0c60c4cd6` poison2 B6: configurable poison gutter (default 64,
  default-off) + REPORT skeleton; mutation positive control 23/23.
- This REPORT (final). No merge/push.
