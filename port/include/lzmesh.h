/* SPDX-License-Identifier: 0BSD */
/*
 * lzmesh.h — public API of the standalone clean-room LZMESH port.
 *
 * Declarations only (no bodies or internals here); definitions are
 * in src/lzmesh_enc.c and src/lzmesh_dec.c.
 *
 * Shape mirrors Apple's public libcompression *buffer* API
 * (compression_encode_buffer / compression_decode_buffer /
 * compression_{encode,decode}_scratch_buffer_size), simplified where the
 * spec settles behaviour:
 *   - buffer-framed format; the streaming encode below emits the
 *     same framing incrementally (decode stays buffer-only);
 *   - encode takes a level (0xE00/0xE01/0xE05/0xE09, full-form only);
 *     decode takes no selector — one decoder handles all levels;
 *   - a decoded-size walker is part of the API so callers cannot
 *     under-allocate silently (undersized destination truncates with
 *     no error signal).
 *
 * Naming: `lzmesh_` prefix. LZMESH / COMPRESSION_LZMESH is Apple's public
 * name. Upstream `mesh_*` / `MESH_*` and Apple-private `Msh*` / `msh_*`
 * identifiers are forbidden here (spec-source naming rule).
 *
 * There is no checksum anywhere in the format. Decoding never validates
 * integrity; applications needing integrity layer their own digest above.
 */

#ifndef LZMESH_H
#define LZMESH_H

#include <stddef.h>
#include <stdint.h>

/*
 * Release version 1.0.6 (2026-12-11): gate pivot plus RAM
 * minimization, MT stitch, cleanliness passes and census-v2
 * size fixes over 1.0.5 (2026-11-15, review-pass robustness:
 * Q1 gate removed, L1 exact-end lit-HUF fix, encode never 0
 * on valid input via RAW last resort, one 1-byte over-read
 * closed). Byte-identity with Apple is no longer the release
 * gate: gates are (1) encoded size <= Apple per input/level
 * and (2) identical extraction under both decoders. Adds the
 * caller-scratch exact-size and strict APIs and the
 * bounded-window streaming encode documented below.
 */
#define LZMESH_VERSION_MAJOR 1
#define LZMESH_VERSION_MINOR 0
#define LZMESH_VERSION_PATCH 6
#define LZMESH_VERSION_STRING "1.0.6"

/*
 * Migration prefix (B4): compile with -DLZMESH_API_PREFIX=<pfx> (e.g.
 * ak_) to rename all public symbols (ak_lzmesh_encode, ...),
 * so this library links beside another LZMESH implementation during
 * migration. Both the library sources and consumers rename through
 * this header; default names are unchanged when undefined.
 */
#ifdef LZMESH_API_PREFIX
#define LZMESH_CONCAT_(p, n) p ## n
#define LZMESH_CONCAT(p, n) LZMESH_CONCAT_(p, n)
#define lzmesh_encode LZMESH_CONCAT(LZMESH_API_PREFIX, lzmesh_encode)
#define lzmesh_decode LZMESH_CONCAT(LZMESH_API_PREFIX, lzmesh_decode)
#define lzmesh_encode_scratch_size \
    LZMESH_CONCAT(LZMESH_API_PREFIX, lzmesh_encode_scratch_size)
#define lzmesh_decode_scratch_size \
    LZMESH_CONCAT(LZMESH_API_PREFIX, lzmesh_decode_scratch_size)
#define lzmesh_decoded_size \
    LZMESH_CONCAT(LZMESH_API_PREFIX, lzmesh_decoded_size)
#define lzmesh_encode_scratch_size_ex \
    LZMESH_CONCAT(LZMESH_API_PREFIX, lzmesh_encode_scratch_size_ex)
#define lzmesh_encode_ex \
    LZMESH_CONCAT(LZMESH_API_PREFIX, lzmesh_encode_ex)
#define lzmesh_encode_strict \
    LZMESH_CONCAT(LZMESH_API_PREFIX, lzmesh_encode_strict)
#define lzmesh_decode_strict \
    LZMESH_CONCAT(LZMESH_API_PREFIX, lzmesh_decode_strict)
#define lzmesh_stream_encode_ctx_size \
    LZMESH_CONCAT(LZMESH_API_PREFIX, lzmesh_stream_encode_ctx_size)
#define lzmesh_stream_encode_init \
    LZMESH_CONCAT(LZMESH_API_PREFIX, lzmesh_stream_encode_init)
#define lzmesh_stream_encode_update \
    LZMESH_CONCAT(LZMESH_API_PREFIX, lzmesh_stream_encode_update)
#define lzmesh_stream_encode_finish \
    LZMESH_CONCAT(LZMESH_API_PREFIX, lzmesh_stream_encode_finish)
#define lzmesh_stream_encode_pending \
    LZMESH_CONCAT(LZMESH_API_PREFIX, lzmesh_stream_encode_pending)
#define lzmesh_stream_encode_error \
    LZMESH_CONCAT(LZMESH_API_PREFIX, lzmesh_stream_encode_error)
#define lzmesh_stream_encode_done \
    LZMESH_CONCAT(LZMESH_API_PREFIX, lzmesh_stream_encode_done)
#define lzmesh_stream_ctx_t \
    LZMESH_CONCAT(LZMESH_API_PREFIX, lzmesh_stream_ctx_t)
#endif

/*
 * Encode src[0..src_size] into dst[0..dst_capacity].
 * level selects parse effort only (0xE00, 0xE01, 0xE05, 0xE09); it
 * changes no grammar. Bare 0/1/5/9 and every other value are rejected
 * (encode returns 0, scratch returns 0); full-integer match, no masking.
 * scratch may be NULL (library allocates) or point to at least
 * lzmesh_encode_scratch_size(level) bytes.
 * Returns bytes written, or 0 on failure. Deterministic: same input +
 * level yields identical bytes on every run.
 * Capacity: the encoder may need working room in dst beyond the bytes
 * it finally returns, so a capacity equal to the eventual output size
 * could historically return 0 or a different fallback form. Below
 * the bound (src_size + src_size/8 + 4096) a tight call now retries
 * once at the bound and returns the capacity-independent bytes
 * whenever they fit the capacity (R3-3); otherwise the inner result
 * stands (0, or a documented fallback form below). Size dst at
 * src_size + src_size/8 + 4096 for capacity-independent bytes
 * without the retry. With dst_capacity >= src_size + 6 (one
 * RAW block + END) a valid call never returns 0: if the compressed
 * form does not fit its working room, the RAW form is returned
 * (a chunked decline at such a capacity falls back to the
 * whole-stream encode, which carries the same last resort).
 * Failure side (measured, parity2 B5): where our encoded length
 * exceeds Apple's for the same input/level, a call sized at exactly
 * Apple's length fails here (returns 0) where Apple succeeds; at
 * one byte below our own length the call likewise fails (42 of 43
 * freshhold viol cells; the remaining cell succeeds with a smaller
 * leg). No bytes are written at or past dst_capacity on any path,
 * and on the measured cells a 0 return leaves dst untouched; the
 * do-not-read-dst-after-0 rule below still governs other paths.
 * A tight-capacity retry re-runs a bounded number of legs
 * (2.7x-4.8x the bound-capacity time at 64MiB), never a loop.
 * src_size above 0x7FFFFFFF is not encodable (returns 0).
 * Parallel chunked encode (PERFMT2): inputs >= 8MiB may be encoded
 * as independent chunks in parallel (geometry/content classes
 * routed whole-stream keep the whole-stream form; chunk 0 stock whole-stream
 * semantics, later chunks non-first with dictionary priming;
 * geometry derived only from input size/level/content scan).
 * Output bytes are identical regardless of worker/thread count.
 * In the chunked path dst is written only on success: if
 * dst_capacity cannot hold the chunked total the call returns 0
 * with dst untouched (never partial). Below 8MiB, bytes are the
 * unchanged whole-stream form; there a 0 return may leave partial
 * writes in dst (the RAW last resort overwrites only when it fits)
 * — do not read dst after a 0 return (CCA-R01). S4 (1.0.6): the
 * caller scratch buffer IS honoured as a bounded workspace of
 * lzmesh_encode_scratch_size(level) bytes (the n-independent
 * compat size): encoder allocations carve it first and fall back
 * to internal allocation beyond it, so bytes are identical to the
 * NULL-scratch call and no commitment is made for large inputs.
 * For an exact-size guarantee use lzmesh_encode_ex below.
 * Buffer overlap: src, dst and scratch must not overlap one
 * another. All encode/decode entries (legacy, ex, strict) return 0
 * before dst is touched when the scratch range overlaps src or
 * dst. Adjacent ranges (one ending where the next begins) and
 * zero-length ranges do not overlap. A zero dst_capacity returns
 * 0 without touching dst or scratch on every entry. Overlapping
 * src/dst (in-place operation) is undefined, as with
 * libcompression.
 * Thread-safe: concurrent encodes/decodes on distinct threads
 * share no mutable state (per-thread TLS scratch/memos are
 * private; chunked encodes serialize their internal pool jobs).
 * Environment: the LZMESH_MT_* geometry knobs (and the other
 * release env hooks) are read with getenv; most are re-read on
 * every encode, a few (LZMESH_INCSNAP_*, LZMESH_SNAPSTAT,
 * LZMESH_P27_FORCE) only once at first use. Callers must not
 * call setenv/unsetenv concurrently with any encode/decode:
 * concurrent getenv/setenv is undefined in POSIX itself, and
 * once-read knobs would keep their first value regardless.
 * Set knobs before concurrent calls begin. The ours-only mode
 * tuple suppression (0002/0100/2201 on Huffman-selection paths) is
 * compile-time (LZMESH_BAN_OURS_ONLY_TUPLES, default on), not an
 * environment knob: setting it in the environment has no effect.
 * Trivial-mode legs can still emit 0100, which Apple's own encoder
 * also emits on the same host, so residual tuple risk there equals
 * Apple's own encoder's; no oldest-OS safety claim is made.
 * Nested/reentrant calls on one thread are unsupported (CCC-S5;
 * the API has no callbacks, so this cannot arise via the API).
 * Fork safety: fork() outside an encode call on the forking
 * thread is safe — the chunked pool records its owner pid and,
 * in a child whose pid differs, lazily discards the inherited
 * pool state (possibly-locked mutexes included) and respawns
 * its workers on first chunked encode, with byte-identical
 * output in parent and child. Forking while an encode is in
 * flight on another thread leaves no pool hang in the child
 * (same reinit), but everything else about that moment is
 * undefined as with any library: locks held by the threads
 * that do not exist in the child, their TLS, and any workspace
 * they were using are gone — only "the child's next encode
 * does not hang on pool state" is guaranteed.
 * Stack: encode may use up to ~400KB on some inputs (measured worst
 * static nesting); call it on threads with at least 512KB stacks
 * (1MB+ recommended). Decode stack use is small (<64KB).
 */
size_t lzmesh_encode(uint8_t *dst, size_t dst_capacity,
                     const uint8_t *src, size_t src_size,
                     void *scratch, int level);

/*
 * Exact-size encode (S4, 1.0.6): like lzmesh_encode, with caller
 * scratch honoured exactly and a worker cap.
 *   lzmesh_encode_scratch_size_ex(n, level, max_workers) returns the
 *   number of scratch bytes that covers every library-owned
 *   allocation of the call for that shape (n = input size, level as
 *   for lzmesh_encode) with zero library mallocs, including the
 *   workspace header. Returns 0 for an invalid level. Huge n
 *   saturates the result at SIZE_MAX/2 (never wraps to a small
 *   value). The bound is
 *   calibrated exact over the perfRAM1 corpus classes (see
 *   REPORT.md); token-denser inputs may exceed it, in which case
 *   the call still succeeds byte-identically via internal fallback
 *   allocation below. max_workers=0 selects the default policy:
 *   effective workers = min(8, machine perf-core count) further
 *   clamped by the sizing guard (LZMESH_MT_TRANSIENT_BUDGET,
 *   always on), where the perf-core
 *   count comes from hw.perflevel0.physicalcpu (the Performance
 *   cluster on Apple Silicon) first, then
 *   hw.perflevel1.physicalcpu, then hw.ncpu, clamped to 8 (8
 *   when undetectable; sysconf off Apple). Explicit
 *   values above 16 are clamped to 16 (hard cap); explicit values
 *   up to 16 are honoured as the scheduling cap, still subject to
 *   LZMESH_MT_WORKERS when set and to the sizing guard
 *   (LZMESH_MT_TRANSIENT_BUDGET, always on). At
 *   chunked shapes (>=8MiB) the query result varies with the
 *   effective worker count (LZMESH_MT_WORKERS, the machine pool
 *   for the default policy, and the WORK_BUDGET opt-in budget
 *   included)
 *   — query on the target machine/env
 *   rather than caching a value across machines; encoded bytes
 *   never vary with it. The LZMESH_MT_* env geometry knobs
 *   are mirrored by the query (default build); a forced chunk
 *   override is included when set.
 *   lzmesh_encode_ex honours scratch when scratch!=NULL and
 *   scap >= the query result (zero library mallocs on that path);
 *   with NULL or undersized scratch it allocates internally.
 *   Output bytes are identical in every case, and identical across
 *   max_workers values (workers cap scheduling only, never chunk
 *   geometry or parse). Opt-in only (the WORK_BUDGET opt-in
 *   budget): when env LZMESH_MT_WORK_BUDGET is set to a positive
 *   integer, read as MiB of modeled transient budget
 *   (deterministic in input
 *   size/level/geometry; the stitch and whole-stream paths are
 *   not capped), chunked-path effective workers are further
 *   capped at floor(budget / per-worker build bound), floored
 *   at 1, so an explicit max_workers is a request the budget can
 *   only lower (the query mirrors the env). The per-worker bound
 *   uses each leg's own prime (the wide-prime legs included), and
 *   where a stitch route is possible for the shape the query
 *   sizes the stitch term at the guard-only pre-budget count, so
 *   the query bound is the max of the budgeted chunked term and
 *   the stitch term and never undersizes a stitch-routed shape
 *   under opt-in. Unset, empty, 0, or
 *   unparseable values mean no budget clamp: worker choice and
 *   the query are exactly the default policy above. No env
 *   combination enables the clamp by default. dst-capacity and
 *   level-rejection rules are
 *   exactly as for lzmesh_encode. Scratch bytes are unspecified on
 *   return and the block may be reused immediately (no library
 *   pointers into it survive the call). Concurrent calls with
 *   distinct scratch blocks are supported (also in MT mode).
 */
size_t lzmesh_encode_scratch_size_ex(size_t n, int level,
                                     unsigned max_workers);
size_t lzmesh_encode_ex(uint8_t *dst, size_t dst_capacity,
                        const uint8_t *src, size_t n, int level,
                        void *scratch, size_t scap,
                        unsigned max_workers);

/*
 * Strict caller-scratch encode (RAMAPI): like lzmesh_encode_ex,
 * but the caller scratch block is the ONLY allocation source.
 *   - scratch==NULL or scap < lzmesh_encode_scratch_size_ex(n,
 *     level, max_workers): returns 0 before dst is touched.
 *   - Mid-call exhaustion (the query is a calibrated bound; a
 *     token-denser input or allocator fragmentation can exceed
 *     it) returns 0 and never mallocs: any strict refusal during
 *     the call converts the result to 0 even if a decline path
 *     produced bytes. Grow scap (e.g. x1.5) and retry, or choose
 *     lzmesh_encode_ex explicitly as the opt-in malloc-fallback
 *     path. After a 0 return dst may hold partial writes (the
 *     lzmesh_encode rule); after the pre-check 0 it is untouched.
 *   - Success bytes are identical to lzmesh_encode_ex with NULL
 *     scratch (same n/level/max_workers). Scratch bytes are
 *     unspecified on return; the block may be reused immediately,
 *     including after a 0 return (reuse-after-error is safe).
 *   - Zero library mallocs on every path, including failures.
 *     Scoping: the MT pool may be spawned once per process by a
 *     chunked (>=8MiB) call with max_workers>1 (libc-owned thread
 *     stacks, no library allocation); max_workers=1 never spawns
 *     it. Thread contract: one scratch block serves one call at a
 *     time; concurrent calls need distinct blocks (as encode_ex).
 *     A block must not be shared concurrently, and nested calls
 *     on one thread remain unsupported.
 */
size_t lzmesh_encode_strict(uint8_t *dst, size_t dst_capacity,
                            const uint8_t *src, size_t n, int level,
                            void *scratch, size_t scap,
                            unsigned max_workers);

/*
 * Decode src[0..src_size] into dst[0..dst_capacity].
 * scratch may be NULL or point to at least lzmesh_decode_scratch_size().
 * S4: a non-NULL scratch is honoured as a 65536-byte workspace
 * (the decoder's simultaneous Huffman buffers are bounded by the
 * same 65536 ceiling), so decode makes no library allocations on
 * that path. NULL keeps internal allocation (and returns 0 if an
 * allocation fails). Bytes identical.
 * Returns bytes written. Returns 0 on truncated/invalid input (dst may
 * already hold a partial prefix). Bounds-checked for arbitrary bytes:
 * reads stay inside src[0..src_size], writes inside
 * dst[0..dst_capacity] (ASan/UBSan mutation-fuzzed, see CHANGELOG).
 * Rejection of damaged streams is best-effort (no checksum): some
 * decode to wrong bytes instead of 0. A stream's declared size is
 * attacker-controlled (up to 2 GiB from a few bytes): cap what
 * lzmesh_decoded_size() returns before allocating for untrusted input.
 * If dst_capacity is smaller than the decoded size, returns dst_capacity
 * with a correct prefix and NO error signal — size the destination with
 * lzmesh_decoded_size() first.
 * Entry gate: src_size or dst_capacity above 0x7FFFFFFF returns
 * 0 before dst is touched, so a stream whose total decoded size
 * exceeds that bound (only producible via the streaming encode)
 * cannot be buffer-decoded in one call; lzmesh_decoded_size()
 * still walks and reports such totals. The bound gates the two
 * call sizes and each block's declared ds field (ds==0 or
 * ds>0x7FFFFFFF rejects); no sum gate applies: decode stops at
 * the dst_capacity prefix and the walker accumulates the total
 * in size_t with an overflow check (0 on overflow).
 */
size_t lzmesh_decode(uint8_t *dst, size_t dst_capacity,
                     const uint8_t *src, size_t src_size,
                     void *scratch);

/*
 * Strict caller-scratch decode (RAMAPI): scratch (at least
 * lzmesh_decode_scratch_size() bytes) is the only allocation
 * source. NULL or undersized scratch returns 0 before dst is
 * touched; exhaustion also returns 0 and never mallocs (at the
 * full queried size exhaustion cannot happen: simultaneous
 * Huffman buffers are ceiling-bounded below it). Success bytes
 * identical to lzmesh_decode; all other decode rules (partial
 * prefix on truncation, silent-prefix on small dst) unchanged.
 * Scratch reusable immediately, including after a 0 return.
 * One block serves one call at a time (thread contract as
 * lzmesh_encode_strict). Opt-in malloc fallback: lzmesh_decode
 * with NULL scratch.
 */
size_t lzmesh_decode_strict(uint8_t *dst, size_t dst_capacity,
                            const uint8_t *src, size_t src_size,
                            void *scratch, size_t scap);

/*
 * Bounded-window streaming encode (RAMAPI): feed input in any
 * chunk sizes, emit one chunk-framed stream incrementally.
 * Retention is bounded by the window parameter W (history)
 * plus one internal segment S (256KiB..4MiB, derived from W)
 * plus one segment of output staging — all inside the caller
 * ctx block; stream length does not grow retention. Segment 0
 * uses stock whole-segment semantics; later segments use the
 * proven non-first chunk semantics (dictionary priming from
 * the retained history: prime = the full retained window, not
 * the MT driver's chunk-relative cap; distant prime positions
 * insert sampled into span-sized finder tables), END stripped
 * per segment and one final END at finish, so the emitted
 * stream decodes with lzmesh_decode (subject to its
 * 0x7FFFFFFF entry gate) and with Apple's decoder. The
 * streaming encode itself has no total-size limit, but a
 * stream whose total decoded size exceeds 0x7FFFFFFF is not
 * buffer-decodable in one call by either decoder (Apple's
 * buffer decoder refuses src/dst sizes above the same bound;
 * lzmesh_decoded_size still reports the total, and a decode
 * capped at 0x7FFFFFFF returns the correct prefix). Output may
 * exceed the whole-stream encode (and Apple's) on inputs whose
 * repeats fall beyond the retained window (far-repeat pool /
 * long-period shapes, and by per-segment framing overhead at
 * small W): W is the size/retention knob, and the next
 * section / docs/API.md quantify the tradeoff per W.
 * Effective reach is segment+window (W + S, S <= 4MiB): repeats
 * at lag <= W (+ segment offset) are primed at every W, and
 * larger W keeps improving reach up to the 32MiB maximum.
 * Thread contract: one ctx is driven by one
 * thread at a time; distinct ctxs may run concurrently.
 * Buffer overlap: dst and src must not overlap the ctx storage
 * or each other; update/finish then fail with ERR_ARG.
 */
struct lzmesh_stream_ctx;
typedef struct lzmesh_stream_ctx lzmesh_stream_ctx_t;
#define LZMESH_STREAM_WINDOW_MIN ((size_t)256u << 10)
#define LZMESH_STREAM_WINDOW_MAX ((size_t)32u << 20)
#define LZMESH_STREAM_ERR_NONE 0
#define LZMESH_STREAM_ERR_STATE 1
#define LZMESH_STREAM_ERR_ARG 2
#define LZMESH_STREAM_ERR_INTERNAL 3
#define LZMESH_STREAM_ERR_FAR_LOSS 4
/* Opt-in: refuse (ERR_FAR_LOSS) when the sampled far-repeat
 * profile predicts the bounded window loses to a whole-stream
 * encode; see docs/API.md for the measured predictor. */
#define LZMESH_STREAM_FLAG_REFUSE_FAR_LOSS 0x1u
/* Bytes of caller storage for a stream ctx (0 = invalid level,
 * window outside [MIN,MAX], or unknown flags). Storage must be
 * 16-byte aligned (malloc satisfies this). */
size_t lzmesh_stream_encode_ctx_size(int level, size_t window,
                                     unsigned flags);
/* Initialise ctx over caller storage of ctx_size bytes (larger
 * is accepted). Returns 1 on success, 0 on invalid arguments. */
int lzmesh_stream_encode_init(lzmesh_stream_ctx_t *ctx,
                              size_t ctx_size, int level,
                              size_t window, unsigned flags);
/* Feed src[0..src_len]; write any completed output into
 * dst[0..dst_capacity] (dst may be NULL iff capacity is 0).
 * Returns bytes written, or (size_t)-1 on error (sticky; query
 * lzmesh_stream_encode_error). *consumed_out (when non-NULL)
 * receives the input bytes accepted into the ctx by this call:
 * with a small dst the call may accept less than src_len
 * (staged output not yet drained blocks further input), and
 * the caller must advance by exactly *consumed_out. When
 * consumed_out is NULL the caller asserts dst drains every
 * staged segment (dst_capacity >= pending + seg staging), and
 * short acceptance is then the caller's own contract break.
 * Deterministic: same level+W+input bytes give identical
 * output regardless of feed chunking. */
size_t lzmesh_stream_encode_update(lzmesh_stream_ctx_t *ctx,
                                   uint8_t *dst, size_t dst_capacity,
                                   const uint8_t *src, size_t src_len,
                                   size_t *consumed_out);
/* Encode the final partial segment and append the stream END.
 * Returns bytes written, or (size_t)-1 on error. May be called
 * again to drain pending output (or the END byte) into a
 * larger dst; returns 0 when dst fills before completion.
 * After lzmesh_stream_encode_done() it returns 0. */
size_t lzmesh_stream_encode_finish(lzmesh_stream_ctx_t *ctx,
                                   uint8_t *dst, size_t dst_capacity);
/* Staged bytes not yet drained (segment output + pending END). */
size_t lzmesh_stream_encode_pending(const lzmesh_stream_ctx_t *ctx);
/* Sticky error code (LZMESH_STREAM_ERR_*), 0 = none. */
int lzmesh_stream_encode_error(const lzmesh_stream_ctx_t *ctx);
/* 1 once the final END byte has been written to dst. */
int lzmesh_stream_encode_done(const lzmesh_stream_ctx_t *ctx);

/* Scratch sizes. Decode scratch is level-independent. */
size_t lzmesh_encode_scratch_size(int level);
size_t lzmesh_decode_scratch_size(void);

/*
 * Walk the block framing of src[0..src_size] and return the total decoded
 * size (sum over blocks to the end marker). Returns 0 if framing invalid.
 * Call this to size the decode destination. Reads framing only; decodes
 * no entropy data.
 */
size_t lzmesh_decoded_size(const uint8_t *src, size_t src_size);

#endif /* LZMESH_H */
