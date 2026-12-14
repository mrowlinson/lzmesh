/* SPDX-License-Identifier: 0BSD */
/*
 * test_ramstagediv.c — RAMSTAGERING: the streaming-ring slot divisor
 * (LZMESH_MT_SLOTS_DIV) must never change encode bytes.
 *
 * Ring slots = ceil(min(workers, nch) / D); D=4 ships by default.
 * Legs:
 *   divs:      9MiB two-shape encodes at workers=8 with D unset
 *              (shipped default) and D in {1,2,3,4,6,8} are all
 *              byte-identical (fewer slots than workers included).
 *   smallchunk: same with LZMESH_MT_CHUNK=256KiB (36 chunks, one
 *              slot at D=8) — producer/consumer backpressure path.
 *   strict:    lzmesh_encode_strict at the queried size succeeds
 *              byte-identical at D=4 and D=8 (spill-heavy carve).
 * Env is restored after each leg. Exit 0 iff no FAIL.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "test_harness.h"
#include "../../include/lzmesh.h"

#define CHECK(cond, ...) do { \
    if (cond) { t_pass(__func__); } \
    else { char d_[256]; snprintf(d_, sizeof d_, __VA_ARGS__); \
           t_fail(__func__, d_); } \
} while (0)

static uint64_t xs64(uint64_t *s)
{
    uint64_t x = *s;
    x ^= x >> 12; x ^= x << 25; x ^= x >> 27;
    *s = x;
    return x * 0x2545F4914F6CDD1DULL;
}

static uint8_t *gen_shape(int shape, size_t n)
{
    uint8_t *b = (uint8_t *)malloc(n);
    if (b == NULL)
        return NULL;
    uint64_t s = 0x9E3779B97F4A7C15ULL ^ (uint64_t)(shape + 1) * n;
    if (shape == 0) { /* counter-ish pattern */
        for (size_t i = 0; i < n; i++) {
            uint32_t v = (uint32_t)(i * 2654435761u >> 13) + (uint32_t)(i >> 9);
            b[i] = (uint8_t)(v ^ (v >> 11));
        }
    } else { /* repeated fragments with mutations */
        uint8_t frag[997];
        for (size_t k = 0; k < sizeof frag; k++)
            frag[k] = (uint8_t)xs64(&s);
        size_t i = 0;
        while (i < n) {
            size_t L = 1u + (size_t)(xs64(&s) % 997u);
            if (i + L > n)
                L = n - i;
            memcpy(b + i, frag, L);
            if (L > 8u)
                b[i + (size_t)(xs64(&s) % (L - 4u))] ^= 0xA5u;
            i += L;
        }
    }
    return b;
}

static void leg_divs(int shape, const char *sname)
{
    const size_t n = 9u << 20;
    const size_t dcap = n + n / 8u + 4096u;
    static const char *divs[] = { NULL, "1", "2", "3", "4", "6", "8" };
    uint8_t *src = gen_shape(shape, n);
    uint8_t *ref = (uint8_t *)malloc(dcap);
    uint8_t *got = (uint8_t *)malloc(dcap);
    char nm[96];
    CHECK(src && ref && got, "ramstagediv alloc");
    if (!src || !ref || !got) { free(src); free(ref); free(got); return; }
    setenv("LZMESH_MT_WORKERS", "8", 1);
    size_t rn = 0;
    for (size_t t = 0; t < sizeof divs / sizeof divs[0]; t++) {
        if (divs[t] != NULL)
            setenv("LZMESH_MT_SLOTS_DIV", divs[t], 1);
        else
            unsetenv("LZMESH_MT_SLOTS_DIV");
        size_t w = lzmesh_encode(got, dcap, src, n, NULL, 0xE05);
        snprintf(nm, sizeof nm, "ramstagediv %s div=%s rc", sname,
                 divs[t] ? divs[t] : "default");
        CHECK(w > 0, "%s", nm);
        if (t == 0) {
            rn = w;
            memcpy(ref, got, w);
        } else {
            snprintf(nm, sizeof nm, "ramstagediv %s div=%s ident", sname,
                     divs[t]);
            CHECK(w == rn && memcmp(got, ref, rn) == 0, "%s", nm);
        }
    }
    /* forced small chunks: 36 chunks through 1 slot at D=8 */
    setenv("LZMESH_MT_CHUNK", "262144", 1);
    unsetenv("LZMESH_MT_SLOTS_DIV");
    size_t rc = lzmesh_encode(ref, dcap, src, n, NULL, 0xE05);
    setenv("LZMESH_MT_SLOTS_DIV", "8", 1);
    size_t w8 = lzmesh_encode(got, dcap, src, n, NULL, 0xE05);
    snprintf(nm, sizeof nm, "ramstagediv %s smallchunk D8 ident", sname);
    CHECK(rc > 0 && w8 == rc && memcmp(got, ref, rc) == 0, "%s", nm);
    /* strict at query size, spill-heavy divisors (ref currently
     * holds small-chunk bytes; refresh the default-geometry ref) */
    unsetenv("LZMESH_MT_CHUNK");
    unsetenv("LZMESH_MT_SLOTS_DIV");
    rn = lzmesh_encode(ref, dcap, src, n, NULL, 0xE05);
    CHECK(rn > 0, "ramstagediv %s strict ref", sname);
    size_t q = lzmesh_encode_scratch_size_ex(n, 0xE05, 0);
    uint8_t *sc = (uint8_t *)malloc(q ? q : 1);
    CHECK(q > 0 && sc != NULL, "ramstagediv strict alloc");
    if (sc) {
        static const char *sdivs[] = { "4", "8" };
        for (size_t t = 0; t < 2; t++) {
            setenv("LZMESH_MT_SLOTS_DIV", sdivs[t], 1);
            size_t w = lzmesh_encode_strict(got, dcap, src, n, 0xE05, sc, q, 0);
            snprintf(nm, sizeof nm, "ramstagediv %s strict D%s", sname, sdivs[t]);
            CHECK(w == rn && memcmp(got, ref, rn) == 0, "%s", nm);
        }
        free(sc);
    }
    unsetenv("LZMESH_MT_SLOTS_DIV");
    unsetenv("LZMESH_MT_WORKERS");
    free(src); free(ref); free(got);
}

/* Header: the LZMESH_MT_* env geometry knobs are mirrored by
 * lzmesh_encode_scratch_size_ex; a forced chunk override is
 * included when set. At 16MiB the forced-chunk bound differs
 * from the default-geometry bound in both directions probed
 * (256KiB and 4MiB), and unsetting restores the default. */
static void leg_query_env(void)
{
    unsetenv("LZMESH_MT_CHUNK");
    size_t q0 = lzmesh_encode_scratch_size_ex(16777216u, 0xE05, 0);
    setenv("LZMESH_MT_CHUNK", "262144", 1);
    size_t q1 = lzmesh_encode_scratch_size_ex(16777216u, 0xE05, 0);
    setenv("LZMESH_MT_CHUNK", "4194304", 1);
    size_t q2 = lzmesh_encode_scratch_size_ex(16777216u, 0xE05, 0);
    unsetenv("LZMESH_MT_CHUNK");
    size_t q3 = lzmesh_encode_scratch_size_ex(16777216u, 0xE05, 0);
    CHECK(q0 > 0 && q1 > 0 && q1 != q0, "query mirror forced256k q0=%zu q1=%zu", q0, q1);
    CHECK(q2 > 0 && q2 != q0, "query mirror forced4M q0=%zu q2=%zu", q0, q2);
    CHECK(q3 == q0, "query mirror restored q3=%zu q0=%zu", q3, q0);
}

int main(void)
{
    leg_query_env();
    leg_divs(0, "inc9");
    leg_divs(1, "frag9");
    printf("ramstagediv: %d pass %d fail\n", g_pass, g_fail);
    return g_fail ? 1 : 0;
}
