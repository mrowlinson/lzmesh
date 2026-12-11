# CCFIX3 — port/bench/bench.c dense-input segfault/hang fix (harness only)

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ccfix3/wt/r`, branch `lanes/ccfix3` off tip `cc21fa564`. Scratch: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ccfix3/tmp-api-tmp/` (TMPDIR there; no `/tmp`, no repo `tmp/`). Prior attempt's scratch state reused and verified (ASan bench/CLI + dense16/inc16/words16 corpus, all rebuilt fresh for the gates below).
- Diff: `port/bench/bench.c` only (+ this REPORT). No library/CLI changes.

## Root cause (reproduced, ASan-pinpointed)

`bench_file` allocated ONE encode scratch block per level
(`lzmesh_encode_scratch_size(level)`; e05 = 1,388,428 B) and reused the
same block for the warmup encode and every rep encode
(`port/bench/bench.c` warmup + rep loop, old lines 129/154).

The encoder's TLS h3 memo (`pre/post/blks`) is carved from that caller
workspace and tagged only by the workspace header pointer
(`lzmesh_h3_memo_owner_ws`, `port/src/lzmesh_enc.c:26179-26180`); the
stale check at `port/src/lzmesh_enc.c:28470` and `:31729` compares that
pointer (and kind), never the workspace generation. On the second
encode with the same block, `lzmesh_internal_ws_activate` resets the
heap at the same address, the pointer-only stale check passes, and the
stale memo pointers into the reset heap are reused as live — writes
corrupt the workspace free list, so `lzm_ws_alloc_locked` walks garbage
(SEGV) or cycles (hang).

Evidence (dense16 = 16 MiB random, e05):

- Old bench, MT off (`LZMESH_MT_DISABLE=1`): hang 3/3 at >30 s. Phase
  trace of a scratch copy: warmup encode returns 16777222 (CLI-identical),
  warmup decode OK, rep-0 encode (2nd encode, same scratch) never returns.
- Old bench, MT on: 1 SEGV in 10 runs — ASan stack `lzm_ws_alloc_locked`
  <- `lzmesh_internal_ws_malloc` <- `lzmesh_h3_multi` <- `lzmesh_u37_build`
  on MT worker T3; 1 hang in 10; rest pass (race-shaped).
- Double-encode probe (3 encodes/call mode, MT off): compat-scratch
  reuse → hang at iter1; exact-scratch (`encode_ex`) reuse → SEGV at
  iter1 in `lzm_ws_alloc_locked` (main thread); NULL scratch → 3/3 OK;
  fresh-address scratch each call → 3/3 OK. Decode-scratch reuse → 3/3 OK.
- perfST1's inc16-e05 cell passed the old bench (tiny 523 B output;
  memo path not exercised the same way) — failure is dense/token-heavy
  input + level dependent, consistent with both field reports.

Library implication (reported, NOT fixed here per lane scope): the
`lzmesh_encode_ex` header promises "the block may be reused immediately
(no library pointers into it survive the call)" (`port/include/lzmesh.h:139-141`);
the second-call crash above violates that. Library-side candidate fix
for the parent: make the memo stale check generation-aware (store the
workspace `generation` alongside `lzmesh_h3_memo_owner_ws` and treat a
generation change as stale). Two prior lanes cleared library
encode/decode *bytes* (census-identical) — this is a scratch-reuse
liveness bug, invisible to single-call-per-process CLI calls.

## Is bench.c dead tooling? No.

Live refs: `port/Makefile` targets `bench`, `bench-gated`, `bench-ab`,
`matrix-gated` (via `bench/bench`), and the PGO training build drives
`bench/bench.c`. Fixed in place, not retired.

## Fix (bench.c only)

1. Encode via `lzmesh_encode_ex(..., NULL, 0, 0)` on every call
   (warmup + reps); the reused caller encode-scratch block is gone.
   NULL scratch is documented byte-identical. Level validity guard via
   `lzmesh_encode_scratch_size_ex(n, level, 0) == 0` → counted failure.
2. dst capacity: documented capacity-independent `n + n/8 + 4096`
   (same formula as `port_cli`), with an overflow guard that fails the
   file cleanly. Replaces `n + 65536`, under which MT-on chunked
   framing diverged from CLI (dense16 e05: 16777257 vs CLI 16777222).
3. Decode path unchanged (scratch reuse probed safe 3/3 on dense;
   bench already checks `decoded_size == n` and per-rep `dr == n`).

## Gates

- Builds warning-free: `cc -O2 -std=c11 -Wall -Wextra -Werror`
  (ASan and plain) exit 0, empty logs; `make -C port bench BENCH_REPS=1`
  pinned-corpus run exit 0, no warnings.
- ASan gate (fixed bench, reps=2 + warmup, levels 1/5/9, MT on and off):
  dense16/words16/inc16 × e01/e05/e09 = 9 cells × 2 modes = 18/18 OK,
  36 TSV rows per mode, exit 0, zero ASan output. Encoded sizes match
  `port_cli` (ASan build) in the same MT mode ±0 on all 18:
  dense 16777222 (all levels), words e01/e05/e09 MT-off
  2837066/2523521/2516825 and MT-on 2838135/2524507/2517849 (chunked
  framing; CLI MT-on bytes differ from MT-off the same way),
  inc 1064/523/523.
- Repeat race check: fixed bench dense16 e05 MT-on ×4 and MT-off ×2
  (ASan, reps=2) all exit 0 clean; plain `-O2` build dense16 e05
  MT-off reps=2 clean.
- Scope: `git diff` confined to `port/bench/bench.c` (+ this REPORT);
  library and CLI untouched (verified by diff stat before commit).

CCFIX3DONE rootcause=bench.c-reused-encode-scratch(stale-lib-memo-owner-ptr) fixed=y:NULL-scratch-encode_ex+CLI-cap-formula asan=clean benchcells=18
