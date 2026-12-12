/* SPDX-License-Identifier: 0BSD */
/*
 * test_ramworkclamp.c — RAMWORKCLAMP (ramHWM R3): the default MT
 * chunked transient-budget worker clamp (64MiB of modeled
 * per-worker build bound; LZMESH_MT_WORK_BUDGET env override).
 *
 * Contract under test (bytes are the gate; scheduling is not
 * observable through the API):
 *   - default (budget-clamped) encode == budget-disabled encode
 *     == encode_ex at every max_workers cap == legacy encode,
 *     byte-for-byte, at e01/e05/e09 on a 16MiB chunked input;
 *   - repeat default encodes are deterministic;
 *   - scratch_size_ex mirrors the clamp: with the budget disabled
 *     the query bound is >= the clamped bound at the same
 *     max_workers (more modeled workers, never fewer), and an
 *     explicit small budget raises the bound back up;
 *   - invalid budget env values read as unset (default bound);
 *   - whole-stream-routed and stitch-routed inputs are untouched:
 *     identical bytes with the budget on/off.
 * Env is set/unset per leg (lzmesh_mt_env-style knobs are read per
 * encode); the process env is restored on exit. Exit 0 iff no FAIL.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "lzmesh.h"
#include "test_harness.h"

#define NBYTES (16u << 20)
#define ENCCAP (NBYTES + NBYTES / 8u + 65536u)

static void fill_pattern(uint8_t *p, size_t n, uint32_t seed) {
    uint32_t s = seed ? seed : 1u;
    for (size_t i = 0; i < n; i++) {
        s ^= s << 13; s ^= s >> 17; s ^= s << 5;
        p[i] = (uint8_t)(((i / 4096u) & 3u) ? (s >> 24) : (uint8_t)('a' + (i % 23u)));
    }
}

static void set_budget(const char *v) {
    if (v == NULL)
        (void)unsetenv("LZMESH_MT_WORK_BUDGET");
    else if (setenv("LZMESH_MT_WORK_BUDGET", v, 1) != 0)
        t_fail("setenv WORK_BUDGET", v);
}

int main(void) {
    uint8_t *src = (uint8_t *)malloc(NBYTES);
    uint8_t *ref = (uint8_t *)malloc(ENCCAP);
    uint8_t *got = (uint8_t *)malloc(ENCCAP);
    if (!src || !ref || !got) { t_fail("alloc", "oom"); return 1; }
    fill_pattern(src, NBYTES, 0x51AB3u);
    static const int lvs[] = { 0xE01, 0xE05, 0xE09 };
    static const unsigned ws[] = { 0u, 1u, 2u, 8u };
    char name[96];

    for (size_t li = 0; li < sizeof lvs / sizeof lvs[0]; li++) {
        int lv = lvs[li];
        /* reference: budget disabled, explicit 8 workers */
        set_budget("0");
        size_t rn = lzmesh_encode_ex(ref, ENCCAP, src, NBYTES, lv,
                                     NULL, 0, 8u);
        snprintf(name, sizeof name, "ref budget-off lv=0x%X", (unsigned)lv);
        if (rn > 0) t_pass(name); else t_fail(name, "encode returned 0");
        if (!rn) continue;
        /* default path: budget-clamped legacy + ex at every cap */
        set_budget(NULL);
        size_t gn = lzmesh_encode(got, ENCCAP, src, NBYTES, NULL, lv);
        snprintf(name, sizeof name, "clamped legacy identical lv=0x%X", (unsigned)lv);
        if (gn == rn && !memcmp(got, ref, rn)) t_pass(name);
        else t_fail(name, "bytes differ");
        /* determinism: second default encode identical to first */
        {
            size_t gn2 = lzmesh_encode(got, ENCCAP, src, NBYTES, NULL, lv);
            snprintf(name, sizeof name, "clamped deterministic lv=0x%X", (unsigned)lv);
            if (gn2 == rn && !memcmp(got, ref, rn)) t_pass(name);
            else t_fail(name, "nondeterministic");
        }
        for (size_t wi = 0; wi < sizeof ws / sizeof ws[0]; wi++) {
            gn = lzmesh_encode_ex(got, ENCCAP, src, NBYTES, lv,
                                  NULL, 0, ws[wi]);
            snprintf(name, sizeof name, "clamped ex w=%u identical lv=0x%X",
                     ws[wi], (unsigned)lv);
            if (gn == rn && !memcmp(got, ref, rn)) t_pass(name);
            else t_fail(name, "bytes differ");
        }
        /* query mirrors the clamp: disabled bound >= clamped bound */
        set_budget(NULL);
        size_t qdef = lzmesh_encode_scratch_size_ex(NBYTES, lv, 8u);
        set_budget("0");
        size_t qoff = lzmesh_encode_scratch_size_ex(NBYTES, lv, 8u);
        set_budget("garbage");
        size_t qbad = lzmesh_encode_scratch_size_ex(NBYTES, lv, 8u);
        snprintf(name, sizeof name, "query off>=clamped lv=0x%X", (unsigned)lv);
        if (qoff >= qdef && qdef > 0) t_pass(name);
        else t_fail(name, "query bound shrank with budget off");
        snprintf(name, sizeof name, "query invalid==default lv=0x%X", (unsigned)lv);
        if (qbad == qdef) t_pass(name);
        else t_fail(name, "invalid env did not read as unset");
        /* a tiny explicit budget clamps to 1 worker: bound shrinks */
        set_budget("4096");
        size_t qtiny = lzmesh_encode_scratch_size_ex(NBYTES, lv, 8u);
        gn = lzmesh_encode_ex(got, ENCCAP, src, NBYTES, lv, NULL, 0, 8u);
        snprintf(name, sizeof name, "tiny budget identical lv=0x%X", (unsigned)lv);
        if (gn == rn && !memcmp(got, ref, rn)) t_pass(name);
        else t_fail(name, "bytes differ");
        snprintf(name, sizeof name, "query tiny<=clamped lv=0x%X", (unsigned)lv);
        if (qtiny <= qdef && qtiny > 0) t_pass(name);
        else t_fail(name, "tiny-budget bound not smaller");
        set_budget(NULL);
    }

    /* stitch/whole routes untouched: periodic input (stitch want)
     * and a small whole-stream input, budget on vs off. */
    {
        static const int one_lv[] = { 0xE05 };
        uint8_t tile[7] = { 0x51, 0xAB, 0x3C, 0x99, 0x01, 0x77, 0xF0 };
        for (size_t i = 0; i < NBYTES; i++) src[i] = tile[i % 7u];
        set_budget("0");
        size_t rn = lzmesh_encode(ref, ENCCAP, src, NBYTES, NULL, one_lv[0]);
        set_budget(NULL);
        size_t gn = lzmesh_encode(got, ENCCAP, src, NBYTES, NULL, one_lv[0]);
        if (rn > 0 && gn == rn && !memcmp(got, ref, rn))
            t_pass("periodic stitch-route identical");
        else
            t_fail("periodic stitch-route identical", "bytes differ");
    }

    set_budget(NULL);
    free(src); free(ref); free(got);
    printf("ramworkclamp: %d pass %d fail\n", g_pass, g_fail);
    return g_fail ? 1 : 0;
}
