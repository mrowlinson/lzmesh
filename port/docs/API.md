# API.md — function reference

Source of truth: `include/lzmesh.h` (declarations + contract docs)
and the API-shape record in `DECISIONS.md` D5. Nothing here goes
beyond those two sources; constants and internals are lane work.

Buffer-framed format; the streaming encode below emits the same
framing incrementally (decode stays buffer-only). Naming uses the
`lzmesh_` prefix; upstream `mesh_*`/`MESH_*` and Apple-private
`Msh*`/`msh_*` identifiers are forbidden here.

There is no checksum anywhere in the format. Decoding never validates
integrity; applications needing integrity layer their own digest above
the codec.

## `lzmesh_encode`

```c
size_t lzmesh_encode(uint8_t *dst, size_t dst_capacity,
                     const uint8_t *src, size_t src_size,
                     void *scratch, int level);
```

Encodes `src[0..src_size]` into `dst[0..dst_capacity]`. `level` selects
parse effort only (`0xE00`, `0xE01`, `0xE05`, `0xE09`; bare 0/1/5/9 and
every other value return 0); it changes no grammar. `scratch` may be
`NULL` (the library allocates) or point to at least
`lzmesh_encode_scratch_size(level)` bytes. Returns bytes written, or 0
on failure. Deterministic: same input + level yields identical bytes on
every run.

Capacity: the encoder may need working room in `dst` beyond the bytes
it finally returns, so a capacity equal to the eventual output size can
still return 0. Size `dst` at `src_size + src_size/8 + 4096` for
capacity-independent bytes. With `dst_capacity >= src_size + 6` a valid
call never returns 0 (1.0.5): if the compressed form does not fit its
working room, the single-RAW-block form is returned instead.

Failure side (measured, parity2): where our encoded length exceeds
Apple's for the same input and level, a call sized at exactly Apple's
length fails here (returns 0) where Apple succeeds; at one byte below
our own length the call likewise fails (42 of the 43 freshhold viol
cells; the remaining cell succeeds with a smaller leg). No bytes are
written at or past `dst_capacity` on any path (guard-page verified,
129 cases, 0 faults), and on the measured cells a 0 return leaves
`dst` untouched — the header's do-not-read-`dst`-after-0 rule still
governs other paths. A tight-capacity retry re-runs a bounded number
of legs (2.7x–4.8x the bound-capacity time at 64 MiB), never a loop.

## `lzmesh_decode`

```c
size_t lzmesh_decode(uint8_t *dst, size_t dst_capacity,
                     const uint8_t *src, size_t src_size,
                     void *scratch);
```

Decodes `src[0..src_size]` into `dst[0..dst_capacity]`. Takes no
selector — one decoder handles all levels. `scratch` may be `NULL` or
point to at least `lzmesh_decode_scratch_size()` bytes. Returns bytes
written; returns 0 on truncated/invalid input (`dst` may already hold a
partial prefix; rejection of damaged streams is best-effort, and the
declared size of an untrusted stream should be capped before
allocating). If `dst_capacity` is
smaller than the decoded size, returns `dst_capacity` with a correct
prefix and NO error signal — size the destination with
`lzmesh_decoded_size()` first.

## `lzmesh_encode_scratch_size` / `lzmesh_decode_scratch_size`

```c
size_t lzmesh_encode_scratch_size(int level);
size_t lzmesh_decode_scratch_size(void);
```

Scratch sizes. Decode scratch is level-independent.

## `lzmesh_decoded_size`

```c
size_t lzmesh_decoded_size(const uint8_t *src, size_t src_size);
```

Walks the block framing of `src[0..src_size]` and returns the total
decoded size (sum over blocks to the end marker). Returns 0 if framing
is invalid. Call this to size the decode destination. Reads framing
only; decodes no entropy data.

## `LZMESH_VERSION_*`

```c
#define LZMESH_VERSION_MAJOR 1
#define LZMESH_VERSION_MINOR 0
#define LZMESH_VERSION_PATCH 6
#define LZMESH_VERSION_STRING "1.0.6"
```

Release version for downstream feature-gating; the header is the
source of truth.

## RAMAPI additions (additive; existing symbols unchanged)

### `lzmesh_encode_strict` / `lzmesh_decode_strict` — caller-scratch-only

```c
size_t lzmesh_encode_strict(uint8_t *dst, size_t dst_capacity,
                            const uint8_t *src, size_t n, int level,
                            void *scratch, size_t scap,
                            unsigned max_workers);
size_t lzmesh_decode_strict(uint8_t *dst, size_t dst_capacity,
                            const uint8_t *src, size_t src_size,
                            void *scratch, size_t scap);
```

The caller scratch block is the only allocation source; there is
no silent malloc fallback on any path (the opt-in fallback is
`lzmesh_encode_ex` / `lzmesh_decode` with NULL scratch, chosen
explicitly by calling those symbols). Encode: `scratch == NULL`
or `scap < lzmesh_encode_scratch_size_ex(n, level, max_workers)`
returns 0 before `dst` is touched. Mid-call exhaustion — the
size query is a calibrated bound, so a token-denser input or
allocator fragmentation can exceed it — also returns 0 and never
mallocs (any strict refusal converts the result to 0, so a
strict success is always byte-identical to the NULL-scratch
`lzmesh_encode_ex` call; grow `scap`, e.g. ×1.5, and retry).
Measured witness: pool-shaped 4 MiB at `0xE09` escapes the exact
query repeatedly through `lzmesh_encode_ex`'s fallback (the
concurrent chunked leg's per-worker spans exceed the bound; the
count varies with scheduling). Strict execution sequentializes
that leg, so at the exact query it fits with zero refusals and
zero escapes and succeeds byte-identically — an `ex` escape
count above zero does not by itself imply strict refusal, which
occurs only on an actual mid-call carve failure under strict
execution. A ×1.5 block likewise succeeds byte-identically. Scratch bytes are unspecified on return and
the block is reusable immediately, including after a 0 return.
Zero library mallocs includes failures; scoping: a chunked
(≥8 MiB) call with `max_workers > 1` may spawn the process MT
pool once (libc-owned thread stacks, no library allocation);
`max_workers = 1` never spawns it. Thread contract: one scratch
block serves one call at a time; concurrent calls need distinct
blocks; nested calls on one thread are unsupported (as before).

Decode inventory (why strict decode needs no size query):
`lzmesh_decode_scratch_size()` is 65536 bytes for every level,
independent of input size. The only decoder allocations are the
per-COMP-block Huffman substream buffers (≤4 lanes, counts bytes
each, freed per block); RAW blocks allocate nothing. Simultaneous
bytes are ceiling-gated below the 65536 size in the decoder
itself (count sum with dist counted ×5 ≤ 65536−2576), and
measured workspace peaks over text/dense/periodic/pool/random
shapes at all levels were 256 B (RAW-only streams, header only)
to 62,720 B (largest COMP blocks), always with zero fallback
escapes at the queried size. `lzmesh_decode_strict` therefore
only pre-checks `scap ≥ 65536` (NULL/undersized → 0, dst
untouched) and arms the same no-malloc workspace. Success bytes
are identical to `lzmesh_decode`; all other decode rules are
unchanged. (`lzmesh_decode` with a non-NULL compat scratch
already carves the same 65536 workspace and falls back to
malloc only if a carve fails, which the ceiling makes
unreachable at the full size.)

### Bounded-window streaming encode

```c
size_t lzmesh_stream_encode_ctx_size(int level, size_t window,
                                     unsigned flags);
int    lzmesh_stream_encode_init(lzmesh_stream_ctx_t *ctx,
                                 size_t ctx_size, int level,
                                 size_t window, unsigned flags);
size_t lzmesh_stream_encode_update(lzmesh_stream_ctx_t *ctx,
                                   uint8_t *dst, size_t dst_capacity,
                                   const uint8_t *src, size_t src_len,
                                   size_t *consumed_out);
size_t lzmesh_stream_encode_finish(lzmesh_stream_ctx_t *ctx,
                                   uint8_t *dst, size_t dst_capacity);
size_t lzmesh_stream_encode_pending(const lzmesh_stream_ctx_t *ctx);
int    lzmesh_stream_encode_error(const lzmesh_stream_ctx_t *ctx);
int    lzmesh_stream_encode_done(const lzmesh_stream_ctx_t *ctx);
```

Feed input in any chunk sizes; emit one chunk-framed stream
incrementally (segment 0 stock whole-segment, later segments
non-first with history priming, per-segment END stripped, one
final END at finish) that decodes with both this library and
Apple's decoder. The streaming encode has no total-size
limit, but a stream whose total decoded size exceeds
0x7FFFFFFF is not buffer-decodable in one call by either
decoder (Apple's buffer decoder refuses sizes above the
same bound); `lzmesh_decoded_size` still reports the total
and a decode capped at 0x7FFFFFFF returns the correct
prefix. Retention is bounded independent of stream
length: caller ctx storage (16-byte aligned) laid out as
header 256 B + history `window` W (right-aligned) + segment S +
staging `cap0(S)`, where S = clamp(W/2 snapped up to 256 KiB,
256 KiB, 4 MiB) and cap0(S) = S + S/64 + 4096; e.g. ctx sizes
are 794,880 B at W=256 KiB and 42,012,928 B at W=32 MiB (levels
share the layout). Priming per segment uses the full retained
history (`prime = history`, ≤ W; e00 keeps the driver's 64 KiB
cap — its emit has no finder), so effective reach is segment +
window (W + S): repeats at lag ≤ W (+ segment offset) are
primed at every W, including far repeats the buffer route
handles whole-stream (cls=8-class cells measure ≤ Apple at
W=32 MiB and at W=8 MiB for lags ≤ 8 MiB; lag > W still loses,
as below). Segment-local keep-best/loose-span legs mirror the
whole-stream bands (segment 0 already routes through the
whole-stream encoder). (R2-6; previously prime was capped at
the MT driver's chunk-relative cap, saturating reach at
≈8 MiB — the W=256 KiB size figures below are unchanged.)
`update` returns bytes written or `(size_t)-1` on sticky error
(`LZMESH_STREAM_ERR_*`); `*consumed_out` reports input accepted
(with a small dst, acceptance can be less than `src_len` — advance
by exactly that; NULL asserts dst drains all staged output).
`finish` may be repeated to drain staged output/END into small
dst buffers; `pending`/`done`/`error` report state. Output is
deterministic for fixed level+W+input regardless of feed
chunking. One ctx is driven by one thread at a time.

Size honesty (measured vs Apple, 8 MiB shapes, e05): at
W=256 KiB periodic-300K streaming is 1,056,547 B vs Apple
194,473 B (5.4×) and pool-64K is 7,936,235 B vs Apple 5,424,471 B;
text/random/dense at W=256 KiB stay within ~0.5% of Apple.
At W=4 MiB–8 MiB most periodic/pool shapes return to
whole-stream sizes (per300K@2MiB and pool64K-e01@4MiB already
beat Apple). (Pre-R2-6, periodic-4M at e01 remained +27% over
whole even at W=8 MiB because prime saturated at the MT cap;
reach is now W+S, so that shape's window loss is gone — the
W=256 KiB figures above are unchanged.)
Small W on far-repeat shapes therefore loses, badly — pick W
for the repeat distance of your data, or use the refusal flag.

`LZMESH_STREAM_FLAG_REFUSE_FAR_LOSS` (opt-in, +1 MiB detector
table in ctx): samples every 16th input position's 8-byte hash
into a bounded latest-position table and counts "runs" —
consecutive sampled far hits (previous occurrence beyond the
segment's encoder reach prime+offset) at the same distance,
which mark long repeats the window cannot reach. When the
cumulative run-rate over hit-samples exceeds 1% (≥2048 samples)
the stream refuses with `LZMESH_STREAM_ERR_FAR_LOSS` (sticky;
discard emitted output and fall back to a whole-buffer encode).
Measured run-rates: loss shapes 0.016–0.74 (periodic beyond W,
pool at W ≤ 1 MiB), no-loss shapes 0.000 (text, random, dense
small-alphabet — its raw far-hit rate 0.44 collapses to 0.000
under the run weighting, since coincidental repeats are short).
Refusal is conservative and level-independent, may trigger
late on sparse-hit shapes (periodic-4M), and predicts loss
versus the whole-stream encode, not directly versus Apple.

## Notes

- The simplified shape (level on encode only, no selector on decode)
  records measured behaviour over mimicry of Apple's 6-arg calls; the
  Apple buffer-API shape is the documented origin (DECISIONS.md D5).
  Shape confirmation is OPEN (O3): simplified vs Apple-exact 6-arg
  mirror — coordinator decides.
- Level representation is a bare `int`; a header enum would
  add spec values to the skeleton and stays deferred (O4).
