# CCFIX2 — S4 workspace heap-overflow fix (compat-scratch reuse + MT)

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ccfix2/wt/r`, branch `lanes/ccfix2` off tip `cc21fa564`. Scratch: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ccfix2/tmp-api-tmp/` (TMPDIR there; no `/tmp`, no repo `tmp/`). Prior WT-root REPORT (perfRAM10) remains in git history at `cc21fa564:REPORT.md`.
- Diff: `port/src/lzmesh_enc.c` + `port/tests/unit/test_api_contract.c` only. No stitch, parse/emit, or API-shape changes. Query unchanged (proven sufficient, gate d).

## Root cause (1 site, 2 triggers)

The `_Thread_local` `lzmesh_h3_split` memo (`lzmesh_h3_memo_pre/post/blks`) caches heap buffers across builds. Under an active S4 workspace those buffers are **carved from the caller's scratch block**. Provenance was recorded as a single kind (`owner_kind` 1=malloc / 2=workspace) plus the workspace header pointer (`owner_ws`), checked at build entry (`lzmesh_u37_build`, `lzmesh_r10_memo_reset`):

```c
stale = owner_kind != cur_kind
     || (cur_kind == 2 && owner_ws != lzm_ws_cur);
```

Reusing the **same caller scratch buffer** for a second encode re-activates a workspace at the **same header address** (new heap, new `generation` in the header — a field the check never compared). `owner_ws == lzm_ws_cur` ⇒ not stale ⇒ dead memo blocks retained. At the next memo publish the old pointers are `free()`d; the free routes by range into the **new** heap and inserts blocks that are **still live in the new encode** (re-carved for other allocations) into the free list. The allocator then hands overlapping storage to two owners:

- **MT chunked encode** (≥8MiB, workers ≥2): aliased writes stomp block headers / free-list next pointers ⇒ worker threads follow wild pointers in `lzm_ws_alloc_locked` (ASan SEGV/BUS, `h3_multi` calloc/malloc call chain) or read freed chunks (ASan heap-use-after-free with workers=1). First encode clean, reuse encode crashes — reproduced on unmodified tip (`repro`: 16MiB, e05/e01, compat scratch x2; also ex-exact scratch x2).
- **Whole-stream encode**: same aliasing, silent ⇒ different-but-valid output on reuse (11405399 B → 11404769 B, decode OK), breaking the S4 byte-identity contract. NULL-scratch and fresh-buffer encodes stay deterministic, which isolated the mechanism to retained workspace pointers (chain-validated debug build showed the block chain itself stays intact; only aliased payloads differ).

Fallback never triggered because carve accounting was never exceeded — the bug is ownership aliasing, not size accounting. The ex-size query was not involved (ex-exact buffers crash identically).

## Fix

`port/src/lzmesh_enc.c`:

1. **Per-buffer provenance + workspace generation** (root-cause fix):
   - New TLS fields `lzmesh_h3_memo_kind_pre/post/blks` (0=none, 1=real malloc, 2=workspace-carved, computed per buffer at publish via range check `lzm_memo_buf_kind`) and `lzmesh_h3_memo_owner_gen` (workspace `generation` at publish). Replaces the single `owner_kind`.
   - `lzmesh_r10_memo_reset` (now the single build-entry reset; `lzmesh_u37_build` entry calls it, r10/stitch drivers already did): a kind-2 buffer is retained only when `owner_ws == cur && owner_gen == cur->generation`; stale kind-2 buffers are **dropped without free** (they belong to the old heap). Kind-1 (malloc-owned) buffers are freed when leaving malloc mode, kept otherwise (publish-path free routes by range — a real malloc pointer is never inside a live heap). No leak change for kind-2 fallback buffers beyond tip behavior (tip already dropped kind-2 sets wholesale on workspace switch).
   - Publish path unchanged apart from recording kinds/generation; its `free()` of the old set is now safe: survivors are malloc-owned or same-generation carved blocks only.

2. **Allocator hard bounds** (defense, brief step 2; O(1) per op, all under the existing `mu`):
   - `lzm_ws_alloc_locked`: refuse the carve (→ per-allocation malloc fallback) if any free-list node lies outside `[heap_base, heap_end)`, has size `< LZM_WS_MIN_BLOCK`, or extends past `heap_end`; reject `n` near `SIZE_MAX` (align wrap).
   - `lzm_ws_free_locked`: refuse to insert a block not wholly inside the heap (leak-safe: costs carve room only).
   - `lzm_ws_insert_free` / `lzm_ws_fl_unlink`: stop the walk at a node failing the new `lzm_ws_blk_sane` check instead of dereferencing it (insert rewrites the link).
   - `lzm_ws_realloc_locked`: refuse in-workspace realloc on a stomped own header; grow-into-next only when the next header is sane and wholly in-heap (never extend past `heap_end`).
   - `lzmesh_internal_ws_realloc` fallback copy clamped to bytes remaining in the live heap.
   - Invariant preserved: carving can never cross `scap`; every refusal degrades to the existing byte-identical internal-malloc fallback, including worker-thread borrows (same borrowed `ws`, same `mu`).

## Audit of every borrow/cache site (same class)

| Site | Verdict |
|---|---|
| `lzmesh_h3_memo_*` (pre/post/blks) | **Bug. Fixed above.** All `lzmesh_h3_split` entries reset at build entry (`lzmesh_u37_build` incl. `u37_build_xq`, r10 chunk0/stitch drivers, `wa103_emit_score`/`r10_measure_L5` only called under those entries). |
| MT pool borrow: `job.ws = lzm_ws_cur`, `lzm_ws_set_borrowed/clear_borrowed` | Sound. Same header+generation for the whole encode; workers never outlive the submit (pool join before deactivate). Memo fix covers worker TLS memos published under a borrowed generation. |
| `p23_jrn_v/big/small/l5vis` journal | Sound. Freed + nulled after every online parse (`p23_jrn_free` in `p27_build_online` and `r10_chunk0_online`); never survives a build. |
| `lzmesh_b64cache[256]` | Sound. Value-only entries (gen/src/lo/hi/ends), generation scoped per build; no heap pointers dereferenced. |
| `wa_tiled_raw` | Sound. Armed only around the nested reparse, cleared immediately after; `traw` freed at build exit while raw is NULL on all paths. |
| `lzmesh_g6_vbits`, `ftpos/ftlen`, sim buffers, `wa_tiled_cuts/fire` | Sound. Fixed-size TLS storage, no heap pointers. |
| `lzmesh_dec.c` | Sound. No TLS caches; decode workspace is single-threaded, activation per call. |
| MT slot/spill/ring buffers (`job.slots/bufs/...`) | Sound. Allocated and freed inside one encode under one workspace generation (submitter or borrowed = same `ws`). |

Contract note (not changed): the compat `lzmesh_encode` API has no size parameter — it trusts the caller buffer to be ≥ `lzmesh_encode_scratch_size(level)` bytes (documented contract). A physically undersized buffer passed to the compat call is a caller contract violation the library cannot detect; undersized-via-`encode_ex` (scap < query) is ignored wholesale and covered by tests/gates below.

## Regression test

`port/tests/unit/test_api_contract.c`: new `t_scratch_reuse_mt` — 16MiB MT (workers default), e01+e05: compat-scratch buffer reused x3 + interleave-other-input, ex-exact scratch reused x2, undersized ex (compat-size scap) — every encode byte-identical to the NULL-scratch reference, plus decode roundtrip. Suite: **158 pass 0 fail** standalone; full gate below.

## Gates (all observed this session)

- **(a) ASan matrix clean**: modes {compat, ex-exact, ex-undersized, NULL} × levels {e01, e05, e09} × sizes {1MiB whole (x2), 16MiB MT (x3 reuse)} = 24 runs, all reps byte-identical across modes per cell, decode OK, zero ASan reports (`detect_leaks=0`). Tip crashes on the same harness at rep 2 (compat and ex modes; whole-stream byte drift).
- **(b) Byte-identity vs tip `cc21fa564`**: linked tip (prefix-renamed internals) vs fix in one census binary. **1800 comparisons, 0 diffs**: sizes {0,1,2,17,100,4096,65535,65536,100001,1MiB-1,1MiB,1MiB+1,4MiB} (1560) + {8MiB,16MiB} (240) × levels {e00,e01,e05,e09} × classes {zeros, periodic-7, mixed text/runs/noise, random, dense small-alpha} × fix modes {NULL, compat, ex-exact, ex-underscored, compat-reuse-2nd} vs tip-NULL.
- **(c) 0-malloc ex path incl MT**: fallback counter (`lzmesh_internal_ws_fallback_count` delta) = **0 on all 26 cells**: levels {e00,e01,e05,e09} × sizes {1MiB,16MiB} × workers {0,1,8} (mixed class) + dense small-alpha 16MiB e01/e05 w0.
- **(d) Query drift**: measured `peak/query` max **0.932** over the same 26 cells (min 0.000 e00-1MiB); query ≥ HWM everywhere ⇒ **no query fix** (`queryfix=n`).
- **(e) Suite**: `make BUILDDIR=<scratch>/rbuild test` ⇒ port unit (60 files incl. extended `test_api_contract`) + CLI smoke: **ROOT-TEST-GREEN**.
- **Perf spot (ex fast path)**: ABBA in-process tip-vs-fix, 16MiB e05 MT ex-exact, scratch ring (tip cannot reuse an address in-process — it crashes; each ring slot used once per lib). 7 runs × 6 encodes/side: deltas −8.69, −2.60, −1.25, −0.72, +3.47, +5.02, +10.74% ⇒ **median −0.72%, mean +0.85%** — unchanged within noise (gate ≥ −2% satisfied on median and mean; per-run spread is MT wakeup noise at ~38 ms/encode).

## Files

- `port/src/lzmesh_enc.c` — memo provenance/generation + allocator hard bounds (sites above).
- `port/tests/unit/test_api_contract.c` — `t_scratch_reuse_mt` regression.
- Repro/harness sources (scratch, not committed): `tmp-api-tmp/repro.c`, `counter.c`, `census.c`, `perf2.c`.
