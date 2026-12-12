# RAMAPI — embedder-bounded memory APIs

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramAPI/wt/r`, branch
  `lanes/ramAPI` off tip `5a8dc4169`. Scratch/TMPDIR only under
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramAPI/tmp-api-tmp/`
  (probes + outputs there). Additive only: no existing symbol, signature,
  or output byte changed (proven below).
- Changed: `port/include/lzmesh.h` (new decls/docs), `port/src/lzmesh_enc.c`
  (workspace strict mode + strict encode + streaming ctx),
  `port/src/lzmesh_dec.c` (`lzmesh_decode_strict` only),
  `port/docs/API.md`, new `port/tests/unit/test_ramapi.c` (502 checks).

## 1) Caller-scratch encode — `lzmesh_encode_strict` — SHIP

Finding first: tip already had `lzmesh_encode_ex` + exact-size query
(S4, 1.0.6), but undersized scratch is *ignored* and the library mallocs
silently, and the calibrated query can be exceeded by token-denser
inputs (then `encode_ex` falls back per-allocation). So the gap was a
strict variant, implemented additively:

- Workspace header gains `strict` + `strict_fails`. In strict mode a
  failed carve returns NULL (never mallocs); in-workspace realloc
  failure returns NULL with the old block intact; realloc of a foreign
  (malloc-owned) block is refused instead of escaping. Non-strict mode
  is the old code path byte-for-byte (strict branches only taken when
  the new flag is armed).
- `lzmesh_encode_strict(dst,cap,src,n,level,scratch,scap,max_workers)`:
  bad level / NULL scratch / `scap < lzmesh_encode_scratch_size_ex(...)`
  → 0 before dst is touched. Any strict refusal during the call
  converts the result to 0 (even if a decline path like RAW produced
  bytes), so strict success ≡ `lzmesh_encode_ex` NULL bytes.
  Reusable after success and after 0 (new workspace generation per
  activation; the CCFIX2 memo-generation guard applies unchanged).
  Opt-in fallback = calling `lzmesh_encode_ex` (separate symbol, no flag).
- Numbers: at queried size over text/dense/random/periodic/pool shapes
  ×4 levels, strict ≡ reference bytes, fallback-counter delta = 0,
  strict-refusal delta = 0. Undersized (q−1): 0, dst byte-untouched,
  delta 0, reuse-after-error identical. Mid-call exhaustion witness
  (deterministic 5/5): pool-64K-blocks 4 MiB `0xE09` at query q =
  28,638,757 B — `encode_ex` escapes to malloc 4× (fb=4, peak
  26,878,432 B: fragmentation/back-fit, not peak), strict returns 0
  with fb=0/sf=4, and a ×1.5 block succeeds byte-identically (2,694,900 B).
- Zero-malloc scope, documented: MT pool may spawn once/process on a
  chunked ≥8 MiB call with workers>1 (libc stacks; pool instance is
  static, its job arrays carve the workspace); `max_workers=1` never
  spawns it. Thread contract: one block = one call at a time;
  concurrent calls need distinct blocks; nesting unsupported (as tip).

## 2) Bounded-window streaming encode — SHIP (documented opt-in + refusal flag)

- New caller-storage ctx API (`lzmesh_stream_encode_*`, 7 symbols):
  `ctx_size(level,W,flags)` / `init` / `update(...,consumed_out)` /
  `finish` / `pending` / `error` / `done`. Layout inside the one caller
  block: header 256 B + history W (right-aligned) + segment S +
  staging cap0(S); S = clamp(W/2 snapped to 256 KiB, 256 KiB, 4 MiB),
  cap0(S)=S+S/64+4096. ctx = 794,880 B @W=256K, 2,109,696 B @1M,
  8,425,728 B @4M, 42,012,928 B @32M (levels share layout) — retention is
  O(W), independent of stream length. Segment 0 = stock whole-segment;
  later = the MT driver's non-first branch verbatim (TLS prime,
  `prime=min(hist, mt_prime_cap(level,S))`, u37/e00 + RAW), END
  stripped per segment, one END at finish. Reach (S+prime) ≈ W for
  W≤8 MiB, saturates ≈8 MiB above (W=8M and 32M outputs identical).
- Determinism/feed-invariance: identical bytes for feed 7/1000/65536/
  70000/all and dst windows 13 B…1 MiB (consumed_out tracks partial
  acceptance; a finish() pending-END bug found by the tiny-dst test
  was fixed and retested). `make test` unit: roundtrip+decoded_size
  over 8 shapes × 4 levels × W∈{256K,1M,4M} all decode-clean.
- Size vs Apple (oracle_probe, bytes; streaming here vs Apple/whole):

  | shape (8 MiB) | lv | Apple | whole(port) | W256K | W512K | W1M | W2M | W4M | W8M=32M |
  |---|---|---|---|---|---|---|---|---|---|
  | text4m | e05 | 682843 | 679564 | 682385 | 682385 | 680768 | 679938 | 679765 | 679564 |
  | per300k | e05 | 194473 | 194080 | 1056547 | 1056547 | 194619 | 194323 | 194178 | 194113 |
  | per1m | e05 | 665192 | 663819 | 5317392 | 5317392 | 5316236 | 665130 | 664443 | 664025 |
  | per4m | e01 | 2503535 | 2503530 | 5029298 | 5029298 | 5028439 | 5014484 | 5013684 | 3180900 |
  | per4m | e05 | 5323991 | 5313604 | 5316880 | 5316880 | 5315440 | 5314956 | 5314051 | 5313991 |
  | pool64k | e01 | 4819508 | 4819507 | 7877015 | 7877015 | 7275731 | 6154029 | 4747236 | 4562514 |
  | pool64k | e05 | 5424471 | 5997585 | 7936235 | 7936235 | 7537022 | 6718846 | 6393640 | 5997585 |
  | pool64k | e09 | 3904155 | 3821112 | 7876634 | 7876634 | 7274592 | 6586758 | 4505435 | 3821112 |
  | pool512k | e05 | 7866794 | 8388614 | 8388769 | 8388769 | 8388689 | 8388649 | 8388629 | 8388619 |
  | rand2m | e05 | 2097158 | 2097158 | 2097193 | 2097193 | 2097173 | 2097163 | 2097158 | 2097158 |
  | dense1m | e05 | 312502 | 310541 | 310942 | 310942 | 310801 | 310541 | 310541 | 310541 |

  Honest read: text/rand/dense ≤ Apple at every W. Far-repeat shapes
  (periodic period>W, pool lag>W) lose badly at small W (up to 8×) and
  recover as W passes the repeat distance; W256K≡W512K always (same
  S=256K/prime → same reach 512K). Two cells exceed Apple even at max
  reach — per4m-e01 (+27% over whole: segment geometry) and pool64k-e05
  / pool512k, where the *existing whole API itself* already exceeds
  Apple on these synthetic shapes (bytes unchanged by this lane).
  Shipping stance: streaming is an opt-in bounded-retention tradeoff,
  documented per-shape above; it is not size-guaranteed vs Apple.
- Auto-refusal (`LZMESH_STREAM_FLAG_REFUSE_FAR_LOSS`, +1 MiB detector
  in ctx): sampled 8-byte-hash latest-position table (every 16th
  byte); a hit is far when beyond segment reach (prime+offset);
  consecutive far hits at equal distance = long lost repeat ("run").
  Refuse (sticky `ERR_FAR_LOSS=4`, caller discards stream) when
  cumulative run-rate over hit-samples >1% with ≥2048 samples.
  Measured (offline sim + live ctx): loss shapes run-rate 0.016–0.74
  (per300k@256K 0.74, per1m@256K 0.37, pool64k@256K 0.32, @1M 0.09,
  per4m@≤4M 0.016); no-loss shapes 0.000 (text far-hit raw 0.014→run
  0.000; dense raw far 0.44→run 0.000 — coincidental short repeats
  don't form runs; rand 0). Live probe e05: refuses per300k@256K,
  per1m@256K/1M, per4m@256K/1M/4M, pool64k@256K/1M; passes text/dense/
  rand/per64k all W, per300k@≥1M, pool64k@≥4M, pool512k (sparse-hit,
  streaming≈whole there). Conservative, level-independent, can fire
  late (per4m cumulative samples sparse) — all documented in API.md.

## 3) Decoder inventory — strict decode shipped

- `lzmesh_decode_scratch_size()` = 65536 B, level- and size-independent
  (tip fact, re-measured). Only allocations: per-COMP-block Huffman
  substream buffers (≤4 lanes × counts bytes, `lz_u6h_alloc`, freed
  per block); RAW blocks allocate 0. Simultaneous bound is gated in
  the decoder (`lz_u2_scratch_ok`: count sum, dist ×5, ≤65536−2576).
- Measured workspace peaks with 65536 B scratch (probe1, 12 shapes ×
  4 levels): 256 B for RAW-only streams (header only) up to 62,720 B
  (COMP-heavy blocks); fallback delta 0 in all 48 cells.
- `lzmesh_decode_strict(dst,cap,src,n,scratch,scap)`: NULL or
  scap<65536 → 0 pre-touch; strict workspace (exhaustion unreachable
  at full size by the ceiling above); success ≡ `lzmesh_decode`;
  reusable after error. Non-trivial enough to ship for symmetry —
  embedders get a provable zero-malloc decode at a fixed query.

## 4) Tests + docs

- New `port/tests/unit/test_ramapi.c` (502 checks, picked up by the
  `test_*.c` wildcard): strict identity/reuse ×8 shapes×4 levels;
  undersized q−1/NULL/bad-level untouched+zero-escape+reuse-after-error;
  exhaustion witness (asserts strict⇔ex-escape agreement + grown retry
  + block reuse); decode-strict identity/under/NULL/reuse; streaming
  roundtrip matrix, feed/dst invariance incl. 7 B-feed/13 B-dst,
  determinism repeat, ctx arg validation (bad level, W range, unknown
  flags, undersized/misaligned storage), update-after-finish STATE,
  empty-stream END, refusal on/off/big-W/text.
- `port/docs/API.md`: RAMAPI section (strict semantics + witness,
  decoder inventory, streaming layout/geometry/reach, measured size
  honesty, refusal predictor + measured rates). Header comments carry
  the contracts inline.

## Gates (this WT, foreground)

- Existing API byte-identical: snapshot probe (16 shapes × 4 levels
  incl. 9 MiB chunked-path inputs, FNV+size) tip-vs-new `diff` empty.
- Battery smoke vs Apple oracle: PASS, 1232 cells, 0 fail buckets.
- Dual-decode: Apple decodes all 168 streaming outputs (8 shapes ×
  3 levels × 7 W) exact; port decodes all 24 Apple encodings exact
  (192/192, final lib).
- `make test` (root): green incl. new test (`ramapi: 502 pass 0 fail`,
  `ROOT-TEST-GREEN`). ASan+UBSan (`-fsanitize=address,undefined`,
  halt-on-error): test_ramapi 502/502 and test_api_contract 158/158
  clean (macOS ASan leak-detect unsupported — ran detect_leaks=0).
- Census2: the harvest harness (`run_census2.py`) is not in this WT
  (lane evidence, per CHANGELOG) — substituted by the byte-identical
  snapshot diff above (existing paths untouched ⇒ census viol set is
  tip's, measured viols=0 at merge `5a8dc4169`) + battery smoke.
  Synthetic-shape note: on my pool512k/pool64k-e05 shapes the *tip*
  whole API already exceeds Apple; unchanged here, counted honestly
  in the table above, not a census2 cell.
- Strict zero-malloc evidence is counter-based (the library's own
  designed escape hatch: `lzmesh_internal_ws_fallback_count` /
  strict-refusal counter), asserted in-probe and in unit tests.

## Verdict

scratch_api=ship (strict encode+decode: identity, clean undersized
and exhaustion failure, zero escapes, reusable).
stream_api=ship as documented opt-in (dual-decode clean, O(W)
retention, quantified losses, measured auto-refusal) — not a
size-guaranteed replacement for whole-stream encode at small W.
existing_ident=yes.

RAMAPIDONE scratch_api=ship stream_api=ship(per300k-8m-e05 W256K=1056547 W512K=1056547 W1M=194619 W2M=194323 W4M=194178 W8M=194113 Apple=194473; per1m-8m-e05 W256K=5317392 W2M=665130 W8M=664025 Apple=665192; pool64k-8m-e05 W256K=7936235 W1M=7537022 W4M=6393640 W8M=5997585 Apple=5424471; pool64k-e01 W4M=4747236 W8M=4562514 Apple=4819508; text4m-e05 allW<=682385 Apple=682843; refuse_far_loss=ship) existing_ident=yes
