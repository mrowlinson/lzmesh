/* SPDX-License-Identifier: 0BSD */
/*
 * test_ramworkclamp.c — RAMWORKCLAMP (ramHWM R3), opt-in only per
 * Q-RAM-R3-WORKCLAMP revised: the MT chunked transient-budget
 * worker clamp applies ONLY when env LZMESH_MT_WORK_BUDGET is a
 * positive integer, read as MiB of modeled transient budget.
 * Unset, empty, "0", or unparseable means NO clamp.
 *
 * Contract under test (bytes are the gate; the worker schedule
 * itself is observable only through the scratch query, which
 * mirrors dispatch):
 *   - env-unset encode == env=64 encode == env=1 encode == env=0
 *     encode == encode_ex at every max_workers cap == legacy
 *     encode, byte-for-byte, at e01/e05/e09 on a 16MiB chunked
 *     input, and both modes roundtrip through decode;
 *   - repeat env=64 encodes are deterministic;
 *   - query: unset == empty == "0" == garbage == overflow value
 *     (the no-clamp tip choice, byte-for-byte the same bound);
 *   - query under opt-in (F3, opus R7): at the geo chunk both
 *     chunked and stitch routes are possible for the shape
 *     class, so the bound is the max of the budgeted chunked
 *     term and the stitch term at the guard-only pre-budget
 *     count; env=64 and env=1 therefore sit between the
 *     model-cap bound (e01 1, e05 2, e09 3: floor(64MiB /
 *     lzm_build_bound(2MiB chunk, 2MiB prime)) with tip bounds
 *     34,603,008 / 33,161,216 / 20,255,868) and the env-unset
 *     w8 bound, inclusive, and env=1 equals env=64 (the stitch
 *     term dominates both at this shape);
 *   - e00 query is unaffected in both modes (alloc-free builds);
 *   - stitch-routed (periodic) and small whole-stream inputs are
 *     untouched: identical bytes with the clamp on/off.
 * Env is set/unset per leg (MT knobs are read per encode/query);
 * the process env is restored on exit. Exit 0 iff no FAIL.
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

static void expect_same(const char *name, const uint8_t *got, size_t gn,
                        const uint8_t *ref, size_t rn) {
    if (gn == rn && rn > 0 && !memcmp(got, ref, rn)) t_pass(name);
    else t_fail(name, "bytes differ");
}

int main(void) {
    uint8_t *src = (uint8_t *)malloc(NBYTES);
    uint8_t *ref = (uint8_t *)malloc(ENCCAP);
    uint8_t *got = (uint8_t *)malloc(ENCCAP);
    uint8_t *dec = (uint8_t *)malloc(NBYTES);
    if (!src || !ref || !got || !dec) { t_fail("alloc", "oom"); return 1; }
    fill_pattern(src, NBYTES, 0x51AB3u);
    static const int lvs[] = { 0xE01, 0xE05, 0xE09 };
    /* model caps at env=64MiB, geo chunk 2MiB / prime 2MiB (above) */
    static const unsigned caps[] = { 1u, 2u, 3u };
    static const unsigned ws[] = { 0u, 1u, 2u, 8u };
    char name[96];

    for (size_t li = 0; li < sizeof lvs / sizeof lvs[0]; li++) {
        int lv = lvs[li];
        unsigned cap = caps[li];
        /* reference: env unset (no clamp: the tip choice), w8 */
        set_budget(NULL);
        size_t rn = lzmesh_encode_ex(ref, ENCCAP, src, NBYTES, lv,
                                     NULL, 0, 8u);
        snprintf(name, sizeof name, "ref env-unset lv=0x%X", (unsigned)lv);
        if (rn > 0) t_pass(name); else t_fail(name, "encode returned 0");
        if (!rn) continue;
        /* roundtrip of the no-clamp bytes */
        size_t dn = lzmesh_decode(dec, NBYTES, ref, rn, NULL);
        snprintf(name, sizeof name, "roundtrip unset lv=0x%X", (unsigned)lv);
        if (dn == NBYTES && !memcmp(dec, src, NBYTES)) t_pass(name);
        else t_fail(name, "decode mismatch");
        /* env unset: legacy + ex at every cap identical */
        size_t gn = lzmesh_encode(got, ENCCAP, src, NBYTES, NULL, lv);
        snprintf(name, sizeof name, "unset legacy identical lv=0x%X", (unsigned)lv);
        expect_same(name, got, gn, ref, rn);
        for (size_t wi = 0; wi < sizeof ws / sizeof ws[0]; wi++) {
            gn = lzmesh_encode_ex(got, ENCCAP, src, NBYTES, lv,
                                  NULL, 0, ws[wi]);
            snprintf(name, sizeof name, "unset ex w=%u identical lv=0x%X",
                     ws[wi], (unsigned)lv);
            expect_same(name, got, gn, ref, rn);
        }
        /* env=64 (64MiB opt-in): legacy + ex identical, deterministic */
        set_budget("64");
        gn = lzmesh_encode(got, ENCCAP, src, NBYTES, NULL, lv);
        snprintf(name, sizeof name, "env64 legacy identical lv=0x%X", (unsigned)lv);
        expect_same(name, got, gn, ref, rn);
        /* roundtrip of the clamped-schedule bytes */
        dn = lzmesh_decode(dec, NBYTES, got, gn, NULL);
        snprintf(name, sizeof name, "roundtrip env64 lv=0x%X", (unsigned)lv);
        if (dn == NBYTES && !memcmp(dec, src, NBYTES)) t_pass(name);
        else t_fail(name, "decode mismatch");
        {
            size_t gn2 = lzmesh_encode(got, ENCCAP, src, NBYTES, NULL, lv);
            snprintf(name, sizeof name, "env64 deterministic lv=0x%X", (unsigned)lv);
            expect_same(name, got, gn2, ref, rn);
        }
        gn = lzmesh_encode_ex(got, ENCCAP, src, NBYTES, lv, NULL, 0, 8u);
        snprintf(name, sizeof name, "env64 ex w8 identical lv=0x%X", (unsigned)lv);
        expect_same(name, got, gn, ref, rn);
        /* env=1 (1MiB opt-in, clamps to 1 worker) identical */
        set_budget("1");
        gn = lzmesh_encode_ex(got, ENCCAP, src, NBYTES, lv, NULL, 0, 8u);
        snprintf(name, sizeof name, "env1 ex w8 identical lv=0x%X", (unsigned)lv);
        expect_same(name, got, gn, ref, rn);
        /* env=0: no clamp, identical */
        set_budget("0");
        gn = lzmesh_encode_ex(got, ENCCAP, src, NBYTES, lv, NULL, 0, 8u);
        snprintf(name, sizeof name, "env0 ex w8 identical lv=0x%X", (unsigned)lv);
        expect_same(name, got, gn, ref, rn);

        /* query pins the schedule: no-clamp equivalence class */
        set_budget(NULL);
        size_t qunset = lzmesh_encode_scratch_size_ex(NBYTES, lv, 8u);
        size_t qcap = lzmesh_encode_scratch_size_ex(NBYTES, lv, cap);
        size_t qw1 = lzmesh_encode_scratch_size_ex(NBYTES, lv, 1u);
        set_budget("");
        size_t qempty = lzmesh_encode_scratch_size_ex(NBYTES, lv, 8u);
        set_budget("0");
        size_t qzero = lzmesh_encode_scratch_size_ex(NBYTES, lv, 8u);
        set_budget("garbage");
        size_t qbad = lzmesh_encode_scratch_size_ex(NBYTES, lv, 8u);
        set_budget("999999999999999999999");
        size_t qovf = lzmesh_encode_scratch_size_ex(NBYTES, lv, 8u);
        /* F6: sign/whitespace/suffix spellings read as unset too
         * (leading-char digit check in lzmesh_mt_work_budget). */
        set_budget("-1");
        size_t qneg = lzmesh_encode_scratch_size_ex(NBYTES, lv, 8u);
        set_budget("+5");
        size_t qplus = lzmesh_encode_scratch_size_ex(NBYTES, lv, 8u);
        set_budget(" 5");
        size_t qspace = lzmesh_encode_scratch_size_ex(NBYTES, lv, 8u);
        set_budget("5M");
        size_t q5m = lzmesh_encode_scratch_size_ex(NBYTES, lv, 8u);
        set_budget("0x40");
        size_t qhex = lzmesh_encode_scratch_size_ex(NBYTES, lv, 8u);
        snprintf(name, sizeof name,
                 "query unset==empty==0==bad==ovf==neg==plus==space==5M==hex lv=0x%X",
                 (unsigned)lv);
        if (qunset > 0 && qempty == qunset && qzero == qunset
            && qbad == qunset && qovf == qunset && qneg == qunset
            && qplus == qunset && qspace == qunset && q5m == qunset
            && qhex == qunset) t_pass(name);
        else t_fail(name, "no-clamp env variants diverged");
        /* env=64: query = max(budgeted chunked term, stitch term
         * at the guard-only count) (F3: both routes possible at
         * the geo chunk), so it lies between the model-cap bound
         * and the env-unset w8 bound, inclusive. The strict
         * q64<qunset / q64==qcap equalities pre-F3 encoded the
         * undersized-stitch mirror and are replaced by these
         * inequalities (see REPORT.md). */
        set_budget("64");
        size_t q64 = lzmesh_encode_scratch_size_ex(NBYTES, lv, 8u);
        snprintf(name, sizeof name, "query env64>=unset w%u lv=0x%X",
                 cap, (unsigned)lv);
        if (q64 >= qcap && qcap > 0) t_pass(name);
        else t_fail(name, "env64 bound below model-cap bound");
        snprintf(name, sizeof name, "query env64<=unset w8 lv=0x%X", (unsigned)lv);
        if (q64 <= qunset) t_pass(name);
        else t_fail(name, "env64 bound above tip bound");
        /* env=1: budgeted terms drop further but the stitch
         * guard term is budget-independent and dominates at
         * this shape, so q1 == q64 (and >= the w1 bound). */
        set_budget("1");
        size_t q1 = lzmesh_encode_scratch_size_ex(NBYTES, lv, 8u);
        snprintf(name, sizeof name, "query env1==env64 lv=0x%X", (unsigned)lv);
        if (q1 == q64 && q1 >= qw1 && qw1 > 0) t_pass(name);
        else t_fail(name, "env1 bound != env64 bound");
        set_budget(NULL);
    }

    /* e00: alloc-free chunk emits, query unaffected in both modes */
    {
        set_budget(NULL);
        size_t q0 = lzmesh_encode_scratch_size_ex(NBYTES, 0xE00, 8u);
        set_budget("64");
        size_t q64 = lzmesh_encode_scratch_size_ex(NBYTES, 0xE00, 8u);
        set_budget("1");
        size_t q1 = lzmesh_encode_scratch_size_ex(NBYTES, 0xE00, 8u);
        if (q0 > 0 && q64 == q0 && q1 == q0)
            t_pass("query e00 unaffected by opt-in");
        else
            t_fail("query e00 unaffected by opt-in", "bound changed");
        set_budget(NULL);
    }

    /* stitch/whole routes untouched: periodic input (stitch want)
     * and a small whole-stream input, clamp off vs on. */
    {
        static const int one_lv[] = { 0xE05 };
        uint8_t tile[7] = { 0x51, 0xAB, 0x3C, 0x99, 0x01, 0x77, 0xF0 };
        for (size_t i = 0; i < NBYTES; i++) src[i] = tile[i % 7u];
        set_budget(NULL);
        size_t rn = lzmesh_encode(ref, ENCCAP, src, NBYTES, NULL, one_lv[0]);
        set_budget("64");
        size_t gn = lzmesh_encode(got, ENCCAP, src, NBYTES, NULL, one_lv[0]);
        expect_same("periodic stitch-route identical", got, gn, ref, rn);
        /* small whole-stream input */
        set_budget(NULL);
        rn = lzmesh_encode(ref, ENCCAP, src, 4096u, NULL, one_lv[0]);
        set_budget("64");
        gn = lzmesh_encode(got, ENCCAP, src, 4096u, NULL, one_lv[0]);
        expect_same("small whole-route identical", got, gn, ref, rn);
    }

    set_budget(NULL);
    free(src); free(ref); free(got); free(dec);
    printf("ramworkclamp: %d pass %d fail\n", g_pass, g_fail);
    return g_fail ? 1 : 0;
}
