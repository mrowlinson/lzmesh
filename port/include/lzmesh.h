/* SPDX-License-Identifier: 0BSD */
/*
 * lzmesh.h — public API of the standalone clean-room LZMESH port.
 *
 * STUB: declarations only. No bodies, no constants, no internals.
 * Implementer lanes provide definitions from the final spec prose.
 *
 * Shape mirrors Apple's public libcompression *buffer* API
 * (compression_encode_buffer / compression_decode_buffer /
 * compression_{encode,decode}_scratch_buffer_size), simplified where the
 * spec settles behaviour:
 *   - buffer API only; no streaming path exists in the format;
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
 * Release version 1.0.5 (2026-11-15): review-pass robustness
 * patch over 1.0.4. Decoder no longer refuses valid streams
 * (Q1 lane-head gate removed); L1 exact-end lit-HUF multitok
 * stream fixed (was undecodable); encode no longer returns 0
 * on valid input (R12 fold decline + RAW last resort); one
 * 1-byte source over-read closed. Every previously-gated
 * cell is byte-identical (full/holdout green, same 5 fresh +
 * 46 XL + 143 WA residuals, waraw 672/672).
 */
#define LZMESH_VERSION_MAJOR 1
#define LZMESH_VERSION_MINOR 0
#define LZMESH_VERSION_PATCH 6
#define LZMESH_VERSION_STRING "1.0.6"

/*
 * Migration prefix (B4): compile with -DLZMESH_API_PREFIX=<pfx> (e.g.
 * ak_) to rename all five public symbols (ak_lzmesh_encode, ...),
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
 * can still return 0. Size dst at src_size + src_size/8 + 4096 for
 * capacity-independent bytes. With dst_capacity >= src_size + 6 (one
 * RAW block + END) a valid call never returns 0: if the compressed
 * form does not fit its working room, the RAW form is returned.
 * src_size above 0x7FFFFFFF is not encodable (returns 0).
 * Parallel chunked encode (PERFMT2): inputs >= 8MiB are encoded as
 * independent chunks in parallel (chunk 0 stock whole-stream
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
 * Thread-safe: concurrent encodes/decodes on distinct threads
 * share no mutable state (per-thread TLS scratch/memos are
 * private; chunked encodes serialize their internal pool jobs).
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
 *   workspace header. Returns 0 for an invalid level. The bound is
 *   calibrated exact over the perfRAM1 corpus classes (see
 *   REPORT.md); token-denser inputs may exceed it, in which case
 *   the call still succeeds byte-identically via internal fallback
 *   allocation below. max_workers=0 selects the default policy;
 *   values >8 are clamped to 8. The LZMESH_MT_* env geometry knobs
 *   are mirrored by the query (default build); a forced chunk
 *   override is included when set.
 *   lzmesh_encode_ex honours scratch when scratch!=NULL and
 *   scap >= the query result (zero library mallocs on that path);
 *   with NULL or undersized scratch it allocates internally.
 *   Output bytes are identical in every case, and identical across
 *   max_workers values (workers cap scheduling only, never chunk
 *   geometry or parse). dst-capacity and level-rejection rules are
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
 */
size_t lzmesh_decode(uint8_t *dst, size_t dst_capacity,
                     const uint8_t *src, size_t src_size,
                     void *scratch);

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
