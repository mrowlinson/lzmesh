/* SPDX-License-Identifier: 0BSD */
/*
 * lzmesh_fuzz.c — libFuzzer harness for the LZMESH decoder (fuzzdec lane).
 *
 * Targets (port/include/lzmesh.h):
 *   lzmesh_decoded_size(src, src_size)   framing walk, attacker-sized sums
 *   lzmesh_decode(dst, cap, src, n, NULL)          internal alloc path
 *   lzmesh_decode(dst, cap, src, n, scratch)       caller-scratch path
 *   lzmesh_decode_strict(dst, cap, src, n, scr, sz) strict path
 *
 * There is no streaming decode entry in the API (streaming exists for
 * encode only); truncated-feed coverage is by decoding input prefixes
 * of derived lengths, which exercises the same truncation rejection.
 *
 * Contract under test: for arbitrary bytes, no crash, no OOB read/write,
 * no UB (ASan+UBSan, recover off), no hang. A 0 return or a wrong-bytes
 * decode of damaged input is accepted behaviour (no checksum exists).
 * Destination caps are clamped to 16 MiB so a few-byte stream declaring
 * 2 GiB cannot force a huge allocation per exec; the decoder writes
 * only a correct prefix into small destinations.
 *
 * Build (outputs in scratch, never in-tree):
 *   clang -O1 -g -std=c11 -fsanitize=fuzzer,address,undefined \
 *         -fno-sanitize-recover=all -Iport/include \
 *         -o lzmesh_fuzz port/fuzz/lzmesh_fuzz.c \
 *         port/src/lzmesh_dec.c port/src/lzmesh_enc.c -lpthread
 */
#include <stdint.h>
#include <stddef.h>
#include <stdlib.h>
#include <string.h>

#include "lzmesh.h"

#define DST_CAP_MAX ((size_t)16u << 20)
#define SCRATCH_SZ 65536u /* lzmesh_decode_scratch_size() */

static uint8_t *g_dst;
static size_t g_dst_cap;
static uint8_t *g_scratch;

static int ensure_dst(size_t need) {
    if (need <= g_dst_cap) return 1;
    size_t nc = g_dst_cap ? g_dst_cap : 65536;
    while (nc < need) {
        if (nc > DST_CAP_MAX) { nc = DST_CAP_MAX; break; }
        nc *= 2;
    }
    if (nc < need) nc = need;
    uint8_t *np = (uint8_t *)realloc(g_dst, nc);
    if (!np) return 0;
    g_dst = np;
    g_dst_cap = nc;
    return 1;
}

static void call_decode_all(const uint8_t *src, size_t src_size, size_t cap) {
    size_t r;
    if (cap > DST_CAP_MAX) cap = DST_CAP_MAX;
    if (!ensure_dst(cap ? cap : 1)) return;
    /* NULL-scratch path */
    r = lzmesh_decode(g_dst, cap, src, src_size, NULL);
    (void)r;
    /* caller-scratch path */
    r = lzmesh_decode(g_dst, cap, src, src_size, g_scratch);
    (void)r;
    /* strict path (full-size scratch) */
    r = lzmesh_decode_strict(g_dst, cap, src, src_size, g_scratch, SCRATCH_SZ);
    (void)r;
}

int LLVMFuzzerInitialize(int *argc, char ***argv) {
    (void)argc; (void)argv;
    g_scratch = (uint8_t *)malloc(SCRATCH_SZ);
    return 0;
}

int LLVMFuzzerTestOneInput(const uint8_t *data, size_t size) {
    size_t ds, cap;
    if (!g_scratch) return 0;
    if (size == 0) {
        /* empty: framing walk + decode must just refuse */
        (void)lzmesh_decoded_size(data, 0);
        return 0;
    }
    ds = lzmesh_decoded_size(data, size);
    /* full-size destination (clamped), plus undersized variants the
       header promises truncate silently with a correct prefix */
    cap = ds ? ds : (size * 8 + 4096);
    if (cap == 0) cap = 1;
    call_decode_all(data, size, cap);
    call_decode_all(data, size, cap / 2);
    call_decode_all(data, size, 1);
    call_decode_all(data, size, 0);
    /* NULL-dst edges (legal early-return paths, must not deref) */
    (void)lzmesh_decode(NULL, 0, data, size, NULL);
    (void)lzmesh_decode(NULL, 0, data, size, g_scratch);
    (void)lzmesh_decode_strict(NULL, 0, data, size, g_scratch, SCRATCH_SZ);
    (void)lzmesh_decode_strict(g_dst, 0, data, size, NULL, 0);
    /* truncated feeds: decode derived prefixes (streaming-decode
       equivalent for this buffer-only API) */
    {
        size_t p1 = size / 3;
        size_t p2 = (size >= 2) ? (size - 1) : size;
        size_t p3 = (size >= 2) ? (data[size - 1] % size) : size;
        call_decode_all(data, p1, cap);
        call_decode_all(data, p2, cap);
        call_decode_all(data, p3, cap);
    }
    return 0;
}
