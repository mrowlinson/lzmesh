/* SPDX-License-Identifier: 0BSD */
/*
 * test_w16_route_matrix.c — opus R7 F10: worker x route x budget
 * matrix evidence for the 9..16 worker range.
 *
 * Covers w in {0,8,9,12,16,100} x levels {E01,E05,E09} x
 * LZMESH_MT_WORK_BUDGET in {unset,1,64} (setenv in-test) on:
 *   (a) chunked16: ramworkclamp fill_pattern, 16MiB. Observed
 *       route (R11CLS trace, dispatch): cls=7 want=0 at
 *       e01/e05 (pool-sig whole route), cls=9 at e09 (chunked
 *       double-keep-best legs).
 *   (b) periodic251: period-251 tile, 16MiB. Observed route:
 *       cls=1 want=1 at e01/e05/e09 (stitch legs).
 *   (c) words16: words stream seed 4242, 16MiB. Observed route:
 *       cls=8 at all levels — e01 whole, e05/e09 FXLARGE
 *       wide-prime chunked legs (geometry2 chunk=2MiB,
 *       far_lag=4566258; see test_farseg_invariance for the
 *       detector probe). NB the census longrep generator
 *       (5MiB block + sparse mutations) probes cls=2 in
 *       geometry2 and never reaches the cls8/FXLARGE legs, so
 *       the words shape carries the FXLARGE route here.
 *   (d) small200: 200B words, whole route.
 *
 * Assertions per shape x level (cells aggregated; the first
 * failing cell is named in the FAIL line):
 *   - encode_ex bytes identical across all w and budget values
 *     (reference: budget unset, w=0);
 *   - lzmesh_encode_strict at exactly
 *     lzmesh_encode_scratch_size_ex(n, level, w) succeeds
 *     (nonzero) under every budget value, bytes equal to
 *     encode_ex;
 *   - decode roundtrip of the strict bytes == source, per cell;
 *   - legacy lzmesh_encode bytes identical under budget 1/64
 *     (and unset) vs the reference.
 * Env (WORK_BUDGET per cell; MT_WORKERS/FARSEG/FXL_FARSEQ unset
 * for determinism) is restored on exit. Exit 0 iff no FAIL.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "lzmesh.h"
#include "test_harness.h"

#define N16 (16u << 20)
#define ENCCAP (N16 + N16 / 8u + 65536u)

static uint32_t xs32(uint32_t *s) {
    uint32_t x = *s;
    x ^= x << 13; x ^= x >> 17; x ^= x << 5;
    *s = x;
    return x;
}

static void fill_pattern(uint8_t *p, size_t n, uint32_t seed) {
    uint32_t s = seed ? seed : 1u;
    for (size_t i = 0; i < n; i++) {
        s ^= s << 13; s ^= s >> 17; s ^= s << 5;
        p[i] = (uint8_t)(((i / 4096u) & 3u) ? (s >> 24)
                                            : (uint8_t)('a' + (i % 23u)));
    }
}

static void fill_words(uint8_t *p, size_t n, uint32_t seed) {
    static const char *ws[] = { "the ", "quick ", "brown ", "fox ",
                                "lzmesh ", "token ", "\n",
                                "compression ", "stream " };
    uint32_t s = seed;
    size_t t = 0;
    while (t < n) {
        const char *w = ws[xs32(&s) % 9u];
        size_t L = strlen(w);
        for (size_t k = 0; k < L && t < n; k++)
            p[t++] = (uint8_t)w[k];
    }
}

static void fill_per251(uint8_t *p, size_t n, uint32_t seed) {
    uint8_t tile[251];
    uint32_t s = seed;
    for (size_t i = 0; i < 251; i++)
        tile[i] = (uint8_t)(xs32(&s) >> 24);
    for (size_t i = 0; i < n; i++)
        p[i] = tile[i % 251u];
}

typedef void (*fill_fn)(uint8_t *, size_t, uint32_t);
struct shape {
    const char *name;
    size_t n;
    fill_fn fill;
    uint32_t seed;
};

static void set_budget(const char *v) {
    if (v == NULL)
        (void)unsetenv("LZMESH_MT_WORK_BUDGET");
    else if (setenv("LZMESH_MT_WORK_BUDGET", v, 1) != 0)
        t_fail("setenv WORK_BUDGET", v);
}

static const unsigned WS[] = { 0u, 8u, 9u, 12u, 16u, 100u };
static const char *BUDGETS[] = { NULL, "1", "64" };
static const char *BUDGET_TAG[] = { "unset", "1", "64" };
static const int LVS[] = { 0xE01, 0xE05, 0xE09 };

static uint8_t *g_src, *g_ref, *g_got, *g_dec;

static void run_shape(const struct shape *sh) {
    char name[160];
    char cell[96];
    g_src = (uint8_t *)malloc(sh->n);
    g_ref = (uint8_t *)malloc(ENCCAP);
    g_got = (uint8_t *)malloc(ENCCAP);
    g_dec = (uint8_t *)malloc(sh->n);
    if (!g_src || !g_ref || !g_got || !g_dec) {
        t_fail("matrix alloc", sh->name);
        free(g_src); free(g_ref); free(g_got); free(g_dec);
        return;
    }
    sh->fill(g_src, sh->n, sh->seed);
    for (size_t li = 0; li < sizeof LVS / sizeof LVS[0]; li++) {
        int lv = LVS[li];
        /* reference: budget unset, w=0 */
        set_budget(NULL);
        size_t rn = lzmesh_encode_ex(g_ref, ENCCAP, g_src, sh->n, lv,
                                     NULL, 0, 0u);
        snprintf(name, sizeof name, "%s lv=0x%X ref encode>0", sh->name,
                 (unsigned)lv);
        if (rn > 0) t_pass(name);
        else { t_fail(name, "encode returned 0"); continue; }
        int ex_bad = 0, strict_bad = 0, rt_bad = 0;
        char first_ex[sizeof cell], first_strict[sizeof cell];
        char first_rt[sizeof cell];
        first_ex[0] = first_strict[0] = first_rt[0] = '\0';
        for (size_t bi = 0; bi < sizeof BUDGETS / sizeof BUDGETS[0]; bi++) {
            set_budget(BUDGETS[bi]);
            for (size_t wi = 0; wi < sizeof WS / sizeof WS[0]; wi++) {
                unsigned w = WS[wi];
                snprintf(cell, sizeof cell, "budget=%s w=%u",
                         BUDGET_TAG[bi], w);
                /* encode_ex bytes identical across the matrix */
                size_t gn = lzmesh_encode_ex(g_got, ENCCAP, g_src, sh->n,
                                             lv, NULL, 0, w);
                if (!(gn == rn && !memcmp(g_got, g_ref, rn))) {
                    if (!ex_bad) snprintf(first_ex, sizeof first_ex, "%s", cell);
                    ex_bad++;
                }
                /* strict at exactly the queried scratch, this budget */
                size_t q = lzmesh_encode_scratch_size_ex(sh->n, lv, w);
                uint8_t *scratch = q ? (uint8_t *)malloc(q) : NULL;
                size_t sn = 0u;
                if (scratch != NULL)
                    sn = lzmesh_encode_strict(g_got, ENCCAP, g_src, sh->n,
                                              lv, scratch, q, w);
                free(scratch);
                if (!(sn == rn && !memcmp(g_got, g_ref, rn))) {
                    if (!strict_bad)
                        snprintf(first_strict, sizeof first_strict, "%s", cell);
                    strict_bad++;
                    continue;
                }
                /* decode roundtrip of the strict bytes */
                size_t dn = lzmesh_decode(g_dec, sh->n, g_got, sn, NULL);
                if (!(dn == sh->n && !memcmp(g_dec, g_src, sh->n))) {
                    if (!rt_bad)
                        snprintf(first_rt, sizeof first_rt, "%s", cell);
                    rt_bad++;
                }
            }
        }
        snprintf(name, sizeof name,
                 "%s lv=0x%X ex bytes identical w{0,8,9,12,16,100} x budget{unset,1,64}",
                 sh->name, (unsigned)lv);
        if (!ex_bad) t_pass(name);
        else t_fail(name, first_ex);
        snprintf(name, sizeof name,
                 "%s lv=0x%X strict@queried succeeds+bytes==ex all cells",
                 sh->name, (unsigned)lv);
        if (!strict_bad) t_pass(name);
        else t_fail(name, first_strict);
        snprintf(name, sizeof name, "%s lv=0x%X roundtrip all cells",
                 sh->name, (unsigned)lv);
        if (!rt_bad) t_pass(name);
        else t_fail(name, first_rt);
        /* legacy identical under budget unset/1/64 */
        int legacy_bad = 0;
        char first_leg[sizeof cell];
        first_leg[0] = '\0';
        for (size_t bi = 0; bi < sizeof BUDGETS / sizeof BUDGETS[0]; bi++) {
            set_budget(BUDGETS[bi]);
            size_t gn = lzmesh_encode(g_got, ENCCAP, g_src, sh->n, NULL,
                                      lv);
            if (!(gn == rn && !memcmp(g_got, g_ref, rn))) {
                if (!legacy_bad)
                    snprintf(first_leg, sizeof first_leg, "budget=%s",
                             BUDGET_TAG[bi]);
                legacy_bad++;
            }
        }
        snprintf(name, sizeof name,
                 "%s lv=0x%X legacy bytes identical budget{unset,1,64}",
                 sh->name, (unsigned)lv);
        if (!legacy_bad) t_pass(name);
        else t_fail(name, first_leg);
        set_budget(NULL);
    }
    free(g_src); free(g_ref); free(g_got); free(g_dec);
    g_src = g_ref = g_got = g_dec = NULL;
}

int main(void) {
    static const struct shape shapes[] = {
        { "chunked16", N16, fill_pattern, 0x51AB3u },
        { "periodic251", N16, fill_per251, 0xBEEF1u },
        { "words16", N16, fill_words, 4242u },
        { "small200", 200u, fill_words, 99u },
    };
    /* determinism: clear unrelated MT knobs for this process */
    (void)unsetenv("LZMESH_MT_WORKERS");
    (void)unsetenv("LZMESH_MT_FARSEG");
    (void)unsetenv("LZMESH_FXL_FARSEQ");
    (void)unsetenv("LZMESH_MT_DISABLE");
    (void)unsetenv("LZMESH_MT_CHUNK");
    (void)unsetenv("LZMESH_MT_STITCH");
    for (size_t i = 0; i < sizeof shapes / sizeof shapes[0]; i++)
        run_shape(&shapes[i]);
    set_budget(NULL);
    printf("w16_route_matrix: %d pass %d fail\n", g_pass, g_fail);
    return g_fail ? 1 : 0;
}
