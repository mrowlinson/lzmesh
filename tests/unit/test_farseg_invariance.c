/* SPDX-License-Identifier: 0BSD */
/*
 * test_farseg_invariance.c — opus R7 F9: cross-machine invariance
 * of the far-repeat detector segmentation.
 *
 * lzmesh_mt_far_repeat derives its segment count from
 * lzmesh_mt_perf_workers() (machine-dependent), not from
 * max_workers/LZMESH_MT_WORKERS, so worker-invariance tests on one
 * host never vary the segmentation. The F9 research hook
 * LZMESH_MT_FARSEG forces the segment count (2..8) on one host;
 * unset/0/1 keeps the perf_workers derivation. This test pins,
 * via TU-include of lzmesh_enc.c:
 *   - direct detector verdict + maxlag identical for seg in
 *     {unset,2,3,4,5,6,7,8} via setenv/unsetenv, and identical to
 *     lzmesh_mt_far_repeat_seq, on shapes verified to fire the
 *     detector (verdict 1, lag > 2MiB);
 *   - encoded bytes (encode_ex) identical across all seg values
 *     and identical to the sequential reference encode
 *     (LZMESH_FXL_FARSEQ=1) at e01/e05/e09;
 *   - unset-default bytes equal seg==lzmesh_mt_perf_workers()
 *     bytes on this host (explicit pin), at detector and encode
 *     level;
 *   - geometry2 class pins proving which shapes reach the
 *     detector through the encode path (cls=8) vs the direct
 *     detector only (longrep16: cls=2 long-period short-circuits
 *     geometry2 before far_repeat — probe-verified, see below).
 *
 * Trigger shapes (detector hits probe-verified 2026-12-14 with an
 * instrumented white-box probe against enc.c geometry2/far_repeat,
 * not assumed):
 *   - words16 (16MiB words stream, seed 4242): geometry2 cls=8,
 *     far verdict 1, lag 4566258 at e01/e05/e09 (e05/e09 route to
 *     the FXLARGE wide-prime chunked legs in dispatch).
 *   - words12 (12MiB prefix of words16): cls=8 whole route,
 *     verdict 1, lag 4566258.
 *   - longrep16 (census-style 5MiB words block repeated with 50
 *     sparse mutations per copy, 16MiB): direct detector verdict
 *     1, lag 4918726 (seq == parallel), but geometry2 cls=2
 *     (long-period info fires first), so public encodes never
 *     reach far_repeat on this shape; included for direct
 *     detector invariance only.
 * words shapes reach far_repeat only because periodic /
 * long-period / pool_sig / long_repeat all miss on them
 * (probe: pool 0/0, long_repeat 0); a 5MiB-block-repeat variant
 * probes cls=7 (pool_sig) and census longrep probes cls=2, both
 * short-circuiting before the detector.
 * Env is set/unset per leg and restored on exit. Exit 0 iff no
 * FAIL.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "lzmesh.h"
#include "../../src/lzmesh_enc.c"
#include "test_harness.h"

#define N16 (16u << 20)
#define ENCCAP (N16 + N16 / 8u + 65536u)

static uint32_t xs32(uint32_t *s) {
    uint32_t x = *s;
    x ^= x << 13; x ^= x >> 17; x ^= x << 5;
    *s = x;
    return x;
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

/* census2 longrep model: 5MiB words block repeated, 50 sparse
 * mutations per copy */
static void fill_longrep(uint8_t *p, size_t n, uint32_t seed) {
    size_t blksz = 5u << 20;
    uint8_t *blk = (uint8_t *)malloc(blksz);
    uint32_t s = seed * 2654435761u + 97u;
    size_t t = 0;
    if (blk == NULL) { t_fail("fill_longrep", "oom"); return; }
    fill_words(blk, blksz, seed + 3u);
    while (t < n) {
        size_t c = blksz > n - t ? n - t : blksz;
        memcpy(p + t, blk, c);
        for (int k = 0; k < 50; k++) {
            size_t g = t + (size_t)(xs32(&s) % blksz);
            if (g < n)
                p[g] = (uint8_t)(xs32(&s) >> 24);
        }
        t += blksz;
    }
    free(blk);
}

static void set_env(const char *name, const char *v) {
    if (v == NULL)
        (void)unsetenv(name);
    else if (setenv(name, v, 1) != 0)
        t_fail("setenv", name);
}

static void expect_same(const char *name, const uint8_t *got, size_t gn,
                        const uint8_t *ref, size_t rn) {
    if (gn == rn && rn > 0 && !memcmp(got, ref, rn)) t_pass(name);
    else t_fail(name, "bytes differ");
}

/* direct detector sweep on one shape: verdict+lag identical for
 * seg unset/2..8 and FARSEQ, all equal to the sequential scan */
static void detector_sweep(const char *tag, const uint8_t *src, size_t n,
                           int want_verdict, size_t want_lag) {
    char name[128];
    char segbuf[16];
    size_t lag_seq = 0u, lag = 0u;
    int v_seq = lzmesh_mt_far_repeat_seq(src, n, &lag_seq);
    snprintf(name, sizeof name, "%s seq verdict==%d lag==%zu", tag,
             want_verdict, want_lag);
    if (v_seq == want_verdict && lag_seq == want_lag
        && lag_seq > (size_t)(2u << 20))
        t_pass(name);
    else
        t_fail(name, "sequential detector mismatch (shape no longer fires?)");
    /* unset (perf_workers derivation on this host) */
    set_env("LZMESH_MT_FARSEG", NULL);
    set_env("LZMESH_FXL_FARSEQ", NULL);
    int v_unset = lzmesh_mt_far_repeat(src, n, &lag);
    snprintf(name, sizeof name, "%s unset verdict/lag == seq", tag);
    if (v_unset == v_seq && lag == lag_seq) t_pass(name);
    else t_fail(name, "unset derivation diverged from sequential");
    /* explicit pin: unset == seg == perf_workers() on this host */
    {
        int pw = lzmesh_mt_perf_workers();
        size_t lag_pw = 0u;
        int v_pw;
        snprintf(segbuf, sizeof segbuf, "%d", pw);
        set_env("LZMESH_MT_FARSEG", segbuf);
        v_pw = lzmesh_mt_far_repeat(src, n, &lag_pw);
        snprintf(name, sizeof name,
                 "%s unset == seg==perf_workers(%d)", tag, pw);
        if (v_pw == v_unset && lag_pw == lag) t_pass(name);
        else t_fail(name, "unset != seg==perf_workers");
    }
    for (int seg = 2; seg <= 8; seg++) {
        int v;
        snprintf(segbuf, sizeof segbuf, "%d", seg);
        set_env("LZMESH_MT_FARSEG", segbuf);
        set_env("LZMESH_FXL_FARSEQ", NULL);
        lag = 0u;
        v = lzmesh_mt_far_repeat(src, n, &lag);
        snprintf(name, sizeof name, "%s seg=%d verdict/lag == seq", tag,
                 seg);
        if (v == v_seq && lag == lag_seq) t_pass(name);
        else t_fail(name, "segmentation changed detector output");
    }
    /* FARSEQ=1 wins over FARSEG (sequential reference path) */
    set_env("LZMESH_MT_FARSEG", "3");
    set_env("LZMESH_FXL_FARSEQ", "1");
    lag = 0u;
    {
        int v = lzmesh_mt_far_repeat(src, n, &lag);
        snprintf(name, sizeof name, "%s FARSEQ+seg3 == seq", tag);
        if (v == v_seq && lag == lag_seq) t_pass(name);
        else t_fail(name, "FARSEQ precedence broken");
    }
    set_env("LZMESH_MT_FARSEG", NULL);
    set_env("LZMESH_FXL_FARSEQ", NULL);
}

/* encoded-bytes sweep on one shape: identical across seg values
 * and vs the FARSEQ sequential reference encode, per level */
static void encode_sweep(const char *tag, const uint8_t *src, size_t n) {
    uint8_t *ref = (uint8_t *)malloc(ENCCAP);
    uint8_t *got = (uint8_t *)malloc(ENCCAP);
    char name[128];
    char segbuf[16];
    static const int lvs[] = { 0xE01, 0xE05, 0xE09 };
    if (ref == NULL || got == NULL) { t_fail("encode_sweep", "oom"); free(ref); free(got); return; }
    for (size_t li = 0; li < sizeof lvs / sizeof lvs[0]; li++) {
        int lv = lvs[li];
        /* sequential reference encode */
        set_env("LZMESH_MT_FARSEG", NULL);
        set_env("LZMESH_FXL_FARSEQ", "1");
        size_t rn = lzmesh_encode_ex(ref, ENCCAP, src, n, lv, NULL, 0, 0u);
        snprintf(name, sizeof name, "%s lv=0x%X seq-ref encode>0", tag,
                 (unsigned)lv);
        if (rn > 0) t_pass(name); else t_fail(name, "encode returned 0");
        if (!rn) continue;
        set_env("LZMESH_FXL_FARSEQ", NULL);
        /* unset default */
        set_env("LZMESH_MT_FARSEG", NULL);
        size_t gn = lzmesh_encode_ex(got, ENCCAP, src, n, lv, NULL, 0, 0u);
        snprintf(name, sizeof name, "%s lv=0x%X unset == seq-ref", tag,
                 (unsigned)lv);
        expect_same(name, got, gn, ref, rn);
        size_t unset_n = gn;
        /* explicit pin: seg == perf_workers on this host */
        {
            int pw = lzmesh_mt_perf_workers();
            snprintf(segbuf, sizeof segbuf, "%d", pw);
            set_env("LZMESH_MT_FARSEG", segbuf);
            gn = lzmesh_encode_ex(got, ENCCAP, src, n, lv, NULL, 0, 0u);
            snprintf(name, sizeof name,
                     "%s lv=0x%X unset == seg==perf_workers(%d)", tag,
                     (unsigned)lv, pw);
            if (gn == unset_n && !memcmp(got, ref, unset_n)
                && gn == rn)
                t_pass(name);
            else
                t_fail(name, "unset bytes != seg==perf_workers bytes");
        }
        for (int seg = 2; seg <= 8; seg++) {
            snprintf(segbuf, sizeof segbuf, "%d", seg);
            set_env("LZMESH_MT_FARSEG", segbuf);
            gn = lzmesh_encode_ex(got, ENCCAP, src, n, lv, NULL, 0, 0u);
            snprintf(name, sizeof name, "%s lv=0x%X seg=%d == seq-ref",
                     tag, (unsigned)lv, seg);
            expect_same(name, got, gn, ref, rn);
        }
        set_env("LZMESH_MT_FARSEG", NULL);
    }
    free(ref);
    free(got);
}

int main(void) {
    uint8_t *src = (uint8_t *)malloc(N16);
    if (src == NULL) { t_fail("alloc", "oom"); return 1; }
    set_env("LZMESH_MT_FARSEG", NULL);
    set_env("LZMESH_FXL_FARSEQ", NULL);
    /* PWORDCERT is default-OFF; pin this test to the default route
     * so an outer LZMESH_MT_PWORDCERT=1 cannot flip the geometry2
     * pin below (opt-in whole route clears cls to 0). */
    set_env("LZMESH_MT_PWORDCERT", NULL);

    /* words16: cls=8 in geometry2 (detector reached via encode) */
    fill_words(src, N16, 4242u);
    {
        int cls = -1;
        size_t far_lag = 0u, chunk0 = 0u, gcd_d = 0u, per = 0u;
        unsigned mean_pm = 0u;
        size_t chunk = lzmesh_mt_geometry2(src, N16, 5, &chunk0, &cls,
                                           &mean_pm, &gcd_d, &per,
                                           &far_lag);
        if (cls == 8 && far_lag == 4566258u
            && chunk == (size_t)(2u << 20))
            t_pass("words16 geometry2 cls=8 far_lag=4566258 (FXLARGE chunk)");
        else
            t_fail("words16 geometry2 cls=8", "route changed; re-probe shape");
    }
    detector_sweep("words16", src, N16, 1, 4566258u);
    encode_sweep("words16", src, N16);

    /* words12: cls=8 whole route */
    {
        int cls = -1;
        size_t far_lag = 0u, chunk0 = 0u, gcd_d = 0u, per = 0u;
        unsigned mean_pm = 0u;
        size_t chunk = lzmesh_mt_geometry2(src, 12u << 20, 5, &chunk0,
                                           &cls, &mean_pm, &gcd_d, &per,
                                           &far_lag);
        if (cls == 8 && far_lag == 4566258u
            && chunk == (size_t)(12u << 20))
            t_pass("words12 geometry2 cls=8 whole far_lag=4566258");
        else
            t_fail("words12 geometry2 cls=8", "route changed; re-probe shape");
    }
    detector_sweep("words12", src, 12u << 20, 1, 4566258u);
    encode_sweep("words12", src, 12u << 20);

    /* longrep16: direct detector fires; geometry2 cls=2 pre-empts */
    fill_longrep(src, N16, 777u);
    {
        int cls = -1;
        size_t far_lag = 0u, chunk0 = 0u, gcd_d = 0u, per = 0u;
        unsigned mean_pm = 0u;
        (void)lzmesh_mt_geometry2(src, N16, 5, &chunk0, &cls, &mean_pm,
                                  &gcd_d, &per, &far_lag);
        if (cls == 2)
            t_pass("longrep16 geometry2 cls=2 (direct-detector shape only)");
        else
            t_fail("longrep16 geometry2 cls=2", "route changed; re-probe shape");
    }
    detector_sweep("longrep16", src, N16, 1, 4918726u);

    set_env("LZMESH_MT_FARSEG", NULL);
    set_env("LZMESH_FXL_FARSEQ", NULL);
    set_env("LZMESH_MT_PWORDCERT", NULL);
    free(src);
    printf("farseg_invariance: %d pass %d fail\n", g_pass, g_fail);
    return g_fail ? 1 : 0;
}
