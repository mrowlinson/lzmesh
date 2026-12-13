/* SPDX-License-Identifier: 0BSD */
/*
 * test_tsan_mt.c — tsan2 R3-5: TSan MT-path regression legs.
 *
 * Built plain it is a functional gate; built with -fsanitize=thread
 * (whole binary incl. library) it is the race gate for the MT chunked
 * pool paths the cold-start harness does not reach:
 *   capfail: w8 encodes whose dst_cap fits only half the chunked
 *     total (fails in the middle chunk's cumulative output): expect
 *     0 with dst untouched (retained mode), then a full-cap encode
 *     byte-identical to the reference — repeated concurrently.
 *   churn:   2000 caller threads spawn/exit, each one w8 encode at
 *     a mixed level (TLS init/drain per thread), output verified.
 *   fork:    fork after MT pool init; child (and grandchild) w8
 *     re-encode byte-identical under a deadline (hang = FAIL).
 * POSIX host gate like test_fork_pool.c (fork + pthreads).
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <signal.h>
#include <pthread.h>
#include <stdatomic.h>
#include <time.h>
#include <sys/wait.h>
#include "lzmesh.h"
#include "test_harness.h"

static uint64_t fnv64(const uint8_t *b, size_t n)
{
    uint64_t h = 14695981039346656037ull;
    for (size_t i = 0; i < n; i++) { h ^= b[i]; h *= 1099511628211ull; }
    return h;
}
static double now_s(void)
{
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return (double)ts.tv_sec + (double)ts.tv_nsec * 1e-9;
}
static void sleep_ms(long ms)
{
    struct timespec ts;
    ts.tv_sec = ms / 1000;
    ts.tv_nsec = (ms % 1000) * 1000000L;
    nanosleep(&ts, NULL);
}
static uint8_t *gen_rand(size_t n, uint32_t seed)
{
    uint8_t *p = (uint8_t *)malloc(n ? n : 1);
    uint32_t s = seed ? seed : 1u;
    if (!p) return NULL;
    for (size_t i = 0; i < n; i++) {
        s ^= s << 13; s ^= s >> 17; s ^= s << 5;
        p[i] = (uint8_t)(s >> 24);
    }
    return p;
}
static uint8_t *gen_text(size_t n, uint32_t seed)
{
    static const char *W[] = { "the ", "lzmesh ", "capfail ", "churn ",
                               "fork ", "pool ", "chunk ", "thread " };
    uint8_t *p = (uint8_t *)malloc(n ? n : 1);
    uint32_t s = seed ? seed : 1u;
    size_t i = 0;
    if (!p) return NULL;
    while (i < n) {
        const char *w;
        s ^= s << 13; s ^= s >> 17; s ^= s << 5;
        w = W[s % 8];
        for (size_t k = 0; w[k] && i < n; k++) p[i++] = (uint8_t)w[k];
    }
    return p;
}

/* ---- capfail leg ---- */
#define CF_N (16u << 20)
#define CF_REPS 15 /* per thread; 2 threads -> 30 fail+recover pairs */
static uint8_t *g_cf_src;
static size_t g_cf_capmid, g_cf_plen;
static uint64_t g_cf_fnv;
static _Atomic int g_cf_bad;
static _Atomic int g_cf_go;
static void *capfail_thread(void *arg)
{
    (void)arg;
    size_t fullcap = CF_N + CF_N / 8u + 4096u;
    uint8_t *dst = (uint8_t *)malloc(fullcap);
    if (!dst) { atomic_store(&g_cf_bad, 1); return NULL; }
    while (!atomic_load(&g_cf_go)) { }
    for (int r = 0; r < CF_REPS; r++) {
        size_t en;
        memset(dst, 0xA5, fullcap);
        en = lzmesh_encode_ex(dst, g_cf_capmid, g_cf_src, CF_N,
                              0xE05, NULL, 0, 8);
        if (en != 0) atomic_store(&g_cf_bad, 1);
        for (size_t i = 0; i < g_cf_capmid; i++)
            if (dst[i] != 0xA5) { atomic_store(&g_cf_bad, 1); break; }
        en = lzmesh_encode_ex(dst, fullcap, g_cf_src, CF_N,
                              0xE05, NULL, 0, 8);
        if (en != g_cf_plen || fnv64(dst, en) != g_cf_fnv)
            atomic_store(&g_cf_bad, 1);
    }
    free(dst);
    return NULL;
}
static void leg_capfail(void)
{
    size_t fullcap = CF_N + CF_N / 8u + 4096u;
    uint8_t *dst = (uint8_t *)malloc(fullcap);
    pthread_t th[2];
    if (!dst) { t_fail("capfail setup", "oom"); return; }
    g_cf_plen = lzmesh_encode_ex(dst, fullcap, g_cf_src, CF_N,
                                 0xE05, NULL, 0, 8);
    if (!g_cf_plen) { t_fail("capfail setup", "ref encode 0"); free(dst); return; }
    g_cf_fnv = fnv64(dst, g_cf_plen);
    g_cf_capmid = g_cf_plen / 2u; /* middle-chunk cumulative midpoint */
    memset(dst, 0xA5, fullcap);
    if (lzmesh_encode_ex(dst, g_cf_capmid, g_cf_src, CF_N,
                         0xE05, NULL, 0, 8) != 0) {
        t_fail("capfail probe", "capmid did not fail"); free(dst); return;
    }
    atomic_store(&g_cf_bad, 0);
    atomic_store(&g_cf_go, 0);
    for (int t = 0; t < 2; t++)
        if (pthread_create(&th[t], NULL, capfail_thread, NULL) != 0) {
            t_fail("capfail spawn", "pthread_create failed"); free(dst); return;
        }
    atomic_store(&g_cf_go, 1);
    for (int t = 0; t < 2; t++) pthread_join(th[t], NULL);
    free(dst);
    if (atomic_load(&g_cf_bad))
        t_fail("capfail x30", "fail-path race/output mismatch");
    else
        t_pass("capfail x30 dst-untouched + recovery identical");
}

/* ---- churn leg ---- */
#define CHURN_N 2000
#define CHURN_LEN 65536u
static const int CHURN_LV[4] = { 0xE00, 0xE01, 0xE05, 0xE09 };
static uint8_t *g_ch_src[2];
static size_t g_ch_plen[2][4];
static uint64_t g_ch_fnv[2][4];
static _Atomic int g_ch_bad;
static void *churn_thread(void *arg)
{
    int idx = *(int *)arg;
    int si = idx & 1, li = (idx >> 1) & 3;
    size_t cap = CHURN_LEN + CHURN_LEN / 8u + 65536u + 4096u;
    uint8_t *enc = (uint8_t *)malloc(cap);
    uint8_t *dec = (uint8_t *)malloc(CHURN_LEN);
    size_t en, dn;
    if (!enc || !dec) { atomic_store(&g_ch_bad, 1); free(enc); free(dec); return NULL; }
    en = lzmesh_encode_ex(enc, cap, g_ch_src[si], CHURN_LEN,
                          CHURN_LV[li], NULL, 0, 8);
    if (en != g_ch_plen[si][li] || fnv64(enc, en) != g_ch_fnv[si][li])
        atomic_store(&g_ch_bad, 1);
    else {
        dn = lzmesh_decode(dec, CHURN_LEN, enc, en, NULL);
        if (dn != CHURN_LEN || memcmp(dec, g_ch_src[si], CHURN_LEN) != 0)
            atomic_store(&g_ch_bad, 1);
    }
    free(enc); free(dec);
    return NULL;
}
static void leg_churn(void)
{
    g_ch_src[0] = gen_text(CHURN_LEN, 0xC301u);
    g_ch_src[1] = gen_rand(CHURN_LEN, 0xC302u);
    size_t cap = CHURN_LEN + CHURN_LEN / 8u + 65536u + 4096u;
    uint8_t *enc = (uint8_t *)malloc(cap);
    if (!g_ch_src[0] || !g_ch_src[1] || !enc) {
        t_fail("churn setup", "oom"); free(enc); return;
    }
    for (int si = 0; si < 2; si++)
        for (int li = 0; li < 4; li++) {
            size_t en = lzmesh_encode_ex(enc, cap, g_ch_src[si],
                                         CHURN_LEN, CHURN_LV[li],
                                         NULL, 0, 8);
            g_ch_plen[si][li] = en;
            g_ch_fnv[si][li] = en ? fnv64(enc, en) : 0;
            if (!en) t_fail("churn setup", "ref encode 0");
        }
    free(enc);
    atomic_store(&g_ch_bad, 0);
    for (int i = 0; i < CHURN_N; i++) {
        pthread_t th;
        int idx = i;
        if (pthread_create(&th, NULL, churn_thread, &idx) != 0) {
            atomic_store(&g_ch_bad, 1);
            continue;
        }
        pthread_join(th, NULL);
    }
    if (atomic_load(&g_ch_bad))
        t_fail("churn x2000", "encode mismatch in churn thread");
    else
        t_pass("churn x2000 spawn/exit w8 mixed levels");
}

/* ---- fork leg ---- */
static uint8_t *g_fk_src, *g_fk_dst, *g_fk_ref;
static size_t g_fk_plen;
static uint64_t g_fk_fnv;
#define FK_DEADLINE_S 10.0
static void fork_child(void)
{
    size_t cap = CF_N + CF_N / 8u + 4096u;
    size_t en;
    alarm(15);
    en = lzmesh_encode_ex(g_fk_dst, cap, g_fk_src, CF_N,
                          0xE05, NULL, 0, 8);
    if (en != g_fk_plen || fnv64(g_fk_dst, en) != g_fk_fnv) _exit(2);
    {
        pid_t g = fork();
        if (g == 0) {
            size_t e2;
            alarm(15);
            e2 = lzmesh_encode_ex(g_fk_dst, cap, g_fk_src, CF_N,
                                  0xE05, NULL, 0, 8);
            _exit((e2 == g_fk_plen && fnv64(g_fk_dst, e2) == g_fk_fnv) ? 0 : 3);
        }
        if (g < 0) _exit(4);
        {
            double t0 = now_s();
            int gst = 0;
            for (;;) {
                pid_t w = waitpid(g, &gst, WNOHANG);
                if (w == g) break;
                if (now_s() - t0 > FK_DEADLINE_S) _exit(10);
                sleep_ms(10);
            }
            if (!WIFEXITED(gst) || WEXITSTATUS(gst) != 0) _exit(10);
        }
    }
    _exit(0);
}
static void leg_fork(void)
{
    size_t cap = CF_N + CF_N / 8u + 4096u;
    g_fk_src = gen_rand(CF_N, 0xF00Du);
    g_fk_dst = (uint8_t *)malloc(cap);
    g_fk_ref = (uint8_t *)malloc(cap);
    if (!g_fk_src || !g_fk_dst || !g_fk_ref) {
        t_fail("fork setup", "oom"); return;
    }
    /* parent MT pool init (chunked w8 encode) before fork */
    g_fk_plen = lzmesh_encode_ex(g_fk_ref, cap, g_fk_src, CF_N,
                                 0xE05, NULL, 0, 8);
    if (!g_fk_plen) { t_fail("fork setup", "parent encode 0"); return; }
    g_fk_fnv = fnv64(g_fk_ref, g_fk_plen);
    {
        pid_t pid = fork();
        int gst = 0, done = 0;
        double t0;
        if (pid == 0) fork_child();
        if (pid < 0) { t_fail("fork spawn", "fork failed"); return; }
        t0 = now_s();
        for (;;) {
            pid_t w = waitpid(pid, &gst, WNOHANG);
            if (w == pid) { done = 1; break; }
            if (w < 0) break;
            if (now_s() - t0 > FK_DEADLINE_S) {
                kill(pid, SIGKILL);
                waitpid(pid, &gst, 0);
                break;
            }
            sleep_ms(10);
        }
        if (!done)
            t_fail("fork child", "child hung >10s (SIGKILLed)");
        else if (!WIFEXITED(gst) || WEXITSTATUS(gst) != 0)
            t_fail("fork child", "child exit nonzero/signaled");
        else
            t_pass("fork child+grandchild w8 identical");
    }
    {
        size_t en = lzmesh_encode_ex(g_fk_dst, cap, g_fk_src, CF_N,
                                     0xE05, NULL, 0, 8);
        if (en == g_fk_plen && fnv64(g_fk_dst, en) == g_fk_fnv)
            t_pass("fork parent re-encode identical");
        else
            t_fail("fork parent", "parent disturbed by fork");
    }
}

int main(void)
{
    g_cf_src = gen_rand(CF_N, 0xCF00u);
    if (!g_cf_src) { t_fail("setup", "oom"); return 1; }
    leg_capfail();
    leg_churn();
    leg_fork();
    printf("---\ntsan_mt: pass=%d fail=%d\n", g_pass, g_fail);
    return g_fail != 0;
}
