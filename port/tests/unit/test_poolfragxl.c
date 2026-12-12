/* SPDX-License-Identifier: 0BSD */
/* test_poolfragxl.c — POOLFRAGXL lane: large-fragment pool
 * whole-stream size violations (ramAPI disclosure).
 * Family-A replica fragments (xorshift32 streams, test_ramapi
 * family): F=64KiB pool=64 @4MiB e05 stock whole declined to a
 * single RAW block (4,194,310B); the pool keep-best must emit a
 * COMP stream well below that and roundtrip. F=256KiB pool=16
 * @4MiB e09 whole-stock gaps the other parses; the cls=9
 * double-keep-best (whole-stock vs chunked+prime16M) must beat
 * the whole-stock size and roundtrip. Determinism: repeat
 * encodes identical. */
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

static uint32_t xs(uint32_t *s) {
    uint32_t x = *s; x ^= x << 13; x ^= x >> 17; x ^= x << 5; *s = x;
    return x;
}

/* fragment id k stream (bed gen.c family A) */
static void frag_bytes(size_t F, size_t k, uint8_t *dst) {
    uint32_t s = (uint32_t)(0x9E3779B9u
                            ^ (uint32_t)((k + 1u) * 2654435761u)
                            ^ 0x504F4F4Cu);
    size_t i;
    if (s == 0u) s = 1u;
    for (i = 0; i < F; i++) dst[i] = (uint8_t)(xs(&s) >> 24);
}

static uint8_t *gen_pool(size_t F, size_t P, size_t n) {
    uint8_t *out = (uint8_t *)malloc(n ? n : 1);
    uint8_t *frag = (uint8_t *)malloc(F);
    uint32_t s = (uint32_t)(0xC0FFEEu ^ (uint32_t)F
                            ^ (uint32_t)(P * 1000003u));
    size_t off = 0;
    if (s == 0u) s = 1u;
    if (!out || !frag) { free(out); free(frag); return NULL; }
    while (off < n) {
        size_t take = F;
        if (take > n - off) take = n - off;
        frag_bytes(F, (size_t)(xs(&s) % P), frag);
        memcpy(out + off, frag, take);
        off += take;
    }
    free(frag);
    return out;
}

static void roundtrip(const uint8_t *src, size_t n, int level,
                      size_t *sz_out, uint8_t *enc, size_t enc_cap,
                      uint8_t *dec) {
    size_t w = lzmesh_encode(enc, enc_cap, src, n, NULL, level);
    size_t d = 0;
    *sz_out = w;
    CHECK(w > 0u, "enc lv=%X w=%zu", level, w);
    if (w) {
        d = lzmesh_decode(dec, n, enc, w, NULL);
        CHECK(d == n && (n == 0 || memcmp(dec, src, n) == 0),
              "roundtrip lv=%X d=%zu", level, d);
    }
}

static void t_pool_case(size_t F, size_t P, size_t n, int level,
                        size_t sz_limit) {
    size_t dcap = n + n / 8u + 65536u + 4096u;
    uint8_t *src = gen_pool(F, P, n);
    uint8_t *enc = (uint8_t *)malloc(dcap);
    uint8_t *enc2 = (uint8_t *)malloc(dcap);
    uint8_t *dec = (uint8_t *)malloc(n);
    size_t w = 0u, w2 = 0u;
    CHECK(src && enc && enc2 && dec, "alloc F=%zu P=%zu", F, P);
    if (!src || !enc || !enc2 || !dec) {
        free(src); free(enc); free(enc2); free(dec);
        return;
    }
    roundtrip(src, n, level, &w, enc, dcap, dec);
    CHECK(w > 0u && w < sz_limit,
          "pool size F=%zu P=%zu lv=%X w=%zu limit=%zu",
          F, P, level, w, sz_limit);
    /* determinism: repeat encode byte-identical */
    w2 = lzmesh_encode(enc2, dcap, src, n, NULL, level);
    CHECK(w2 == w && (w == 0u || memcmp(enc, enc2, w) == 0),
          "determinism F=%zu P=%zu lv=%X", F, P, level);
    free(src); free(enc); free(enc2); free(dec);
}

int main(void) {
    /* e05 RAW-decline witness: tip emitted single RAW 4,194,310B;
     * keep-best candidate (e09 parse) measures 2,913,806B. */
    t_pool_case(65536u, 64u, (size_t)4u << 20, 0xE05, 3500000u);
    /* e09 cls=9 double-keep-best: whole-stock 2,641,906B; chunk
     * leg passes at 2,622,238B (bed sweep). */
    t_pool_case(262144u, 16u, (size_t)4u << 20, 0xE09, 2632000u);
    printf("poolfragxl: %d pass %d fail\n", g_pass, g_fail);
    return g_fail ? 1 : 0;
}
