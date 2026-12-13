/* SPDX-License-Identifier: 0BSD */
/*
 * test_encfuzz2_huf_end.c — regression for the encfuzz2 ASan finding:
 * heap-buffer-overflow WRITE of size 1 in lzmesh_h3_multi (loop-2 END
 * byte) on prefix+block+filler+blockxk inputs where the last block
 * takes the Huffman emit at hsz == fo+11 (the exactall +1 acceptance)
 * while loop 1 accounted fo+10, so s == need at the END write and an
 * exact-size esc buffer (malloc(meas)) was overrun by one byte.
 *
 * The cell below regenerates the fuzz harness input byte-for-byte
 * (splitmix64 generator, family 'B', seedbase 16 parameters from
 * port/fuzz/lzmesh_enc_harness.c). Pre-fix it aborts under
 * ASan+UBSan; post-fix the candidate declines cleanly and the
 * fallback encode round-trips. Exit 0 iff zero FAILs.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "lzmesh.h"
#include "test_harness.h"

#define CHECK(cond, ...) do { \
    if (cond) { t_pass(__func__); } \
    else { char d_[256]; snprintf(d_, sizeof d_, __VA_ARGS__); \
           t_fail(__func__, d_); } \
} while (0)

static uint64_t rng_state;
static uint64_t rng_next(void) {
    uint64_t z = (rng_state += 0x9E3779B97F4A7C15ull);
    z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ull;
    z = (z ^ (z >> 27)) * 0x94D049BB133111EBull;
    return z ^ (z >> 31);
}
static void fill_random(uint8_t *p, size_t n) {
    size_t i = 0;
    while (i < n) {
        uint64_t v = rng_next();
        unsigned b;
        for (b = 0; b < 8 && i < n; b++, i++) {
            p[i] = (uint8_t)(v & 0xFFu);
            v >>= 8;
        }
    }
}

/* prefix(64KiB rand) + block(64KiB rand) + filler(8MiB periodic-251)
 * + block x2, seed = harness formula with fam 'B', seedbase 16. */
static uint8_t *gen_cell(size_t *out_n) {
    const size_t P = 65536, L = 65536, D = (size_t)8u << 20;
    const int k = 2;
    uint64_t seed = 16ull * 1000003ull + (uint64_t)'B' * 9176ull
        + (uint64_t)D * 131ull + (uint64_t)L * 17ull
        + (uint64_t)P * 31ull
        + (uint64_t)(k * 3 + 4) * 7919ull
        + (uint64_t)(0xE01 & 0xFF) * 104729ull;
    size_t n = P + L + D + (size_t)k * L, i;
    int j;
    uint8_t *buf = (uint8_t *)malloc(n);
    uint8_t *tile = (uint8_t *)malloc(251);
    if (buf == NULL || tile == NULL) { free(buf); free(tile); return NULL; }
    rng_state = seed;
    fill_random(buf, P);
    fill_random(buf + P, L);
    fill_random(tile, 251);
    for (i = 0; i < D; i++) buf[P + L + i] = tile[i % 251];
    free(tile);
    for (j = 0; j < k; j++)
        memcpy(buf + P + L + D + (size_t)j * L, buf + P, L);
    *out_n = n;
    return buf;
}

int main(void) {
    size_t n = 0, cap, plen, ds, dr;
    uint8_t *src = gen_cell(&n);
    uint8_t *enc, *dec;
    CHECK(src != NULL, "gen_cell alloc");
    if (src == NULL) return 1;
    cap = n + n / 8 + 4096;
    enc = (uint8_t *)malloc(cap);
    dec = (uint8_t *)malloc(n);
    CHECK(enc != NULL && dec != NULL, "enc/dec alloc");
    if (enc == NULL || dec == NULL) { free(src); free(enc); free(dec); return 1; }
    setenv("LZMESH_MT_WORKERS", "1", 1);
    plen = lzmesh_encode(enc, cap, src, n, NULL, 0xE01);
    CHECK(plen != 0, "encode e01 plen==0");
    ds = plen ? lzmesh_decoded_size(enc, plen) : 0;
    CHECK(ds == n, "decoded_size %lu want %lu",
          (unsigned long)ds, (unsigned long)n);
    memset(dec, 0xA5, n);
    dr = plen ? lzmesh_decode(dec, n, enc, plen, NULL) : 0;
    CHECK(dr == n && memcmp(dec, src, n) == 0,
          "roundtrip dr=%lu", (unsigned long)dr);
    free(src); free(enc); free(dec);
    printf("encfuzz2_huf_end: %d pass %d fail\n", g_pass, g_fail);
    return g_fail ? 1 : 0;
}
