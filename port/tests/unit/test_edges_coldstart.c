/* SPDX-License-Identifier: 0BSD */
/*
 * test_edges_coldstart.c — EDGES item3: TSan cold-start harness.
 *
 * 8 threads rendezvous on a barrier so their FIRST codec calls race
 * any lazy init (TLS memos, workspace counters, MT pool spawn).
 * Main makes no codec call before spawning (references are
 * cross-thread FNV comparisons + roundtrips, never pre-warmed).
 * Each thread loops 200 iterations of mixed level/shape/scratch-mode
 * encode+decode roundtrips, periodic streaming encodes on distinct
 * ctxs, then one >=8MiB chunked (MT pool) encode after a second
 * barrier. Built plain it is a functional gate; built with
 * -fsanitize=thread it is the race gate (any TSan report = fail).
 * Link: needs the test_concurrency-style -pthread Makefile rule.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <pthread.h>
#include "lzmesh.h"

#define NTHREAD 8
#define NITER 200
static const int LV[4] = { 0xE00, 0xE01, 0xE05, 0xE09 };

typedef struct { uint8_t *data; size_t len; const char *name; } cell_t;
static cell_t g_cells[8];
static int g_ncell;
static uint8_t *g_big; static size_t g_bign;
/* Reusable rendezvous (Darwin has no pthread_barrier). */
static pthread_mutex_t g_bar_mu = PTHREAD_MUTEX_INITIALIZER;
static pthread_cond_t g_bar_cv = PTHREAD_COND_INITIALIZER;
static int g_bar_count, g_bar_gen;
static void bar_wait(void)
{
    pthread_mutex_lock(&g_bar_mu);
    int gen = g_bar_gen;
    if (++g_bar_count == NTHREAD) {
        g_bar_count = 0;
        g_bar_gen++;
        pthread_cond_broadcast(&g_bar_cv);
    } else {
        while (g_bar_gen == gen)
            pthread_cond_wait(&g_bar_cv, &g_bar_mu);
    }
    pthread_mutex_unlock(&g_bar_mu);
}
static int g_fail;
static pthread_mutex_t g_fail_mu = PTHREAD_MUTEX_INITIALIZER;
static uint64_t g_fnv[NTHREAD][8][4]; /* per-thread slots, no sharing */
static uint64_t g_bigfnv[NTHREAD]; /* 9MiB encode fnv per thread */
static int g_checks[NTHREAD];

static void note_fail(int tid, const char *what, long a, long b)
{
    pthread_mutex_lock(&g_fail_mu);
    if (g_fail < 20)
        printf("FAIL  t%d %s :: %ld %ld\n", tid, what, a, b);
    g_fail++;
    pthread_mutex_unlock(&g_fail_mu);
}
static uint32_t xs(uint32_t *s)
{
    uint32_t x = *s; x ^= x << 13; x ^= x >> 17; x ^= x << 5; *s = x;
    return x;
}
static uint64_t fnv(const uint8_t *b, size_t n)
{
    uint64_t h = 14695981039346656037ull;
    for (size_t i = 0; i < n; i++) { h ^= b[i]; h *= 1099511628211ull; }
    return h;
}
static uint8_t *gen(int kind, size_t n, uint32_t seed)
{
    uint8_t *p = (uint8_t *)malloc(n ? n : 1);
    uint32_t s = seed ? seed : 1u;
    size_t i;
    if (!p) return NULL;
    if (kind == 0) { /* textlike */
        static const char *W[] = { "the ", "lzmesh ", "cold ",
            "start ", "thread ", "window ", "stream " };
        i = 0;
        while (i < n) {
            const char *w = W[xs(&s) % 7];
            size_t l = strlen(w), k;
            for (k = 0; k < l && i < n; k++) p[i++] = (uint8_t)w[k];
        }
    } else if (kind == 1) {
        for (i = 0; i < n; i++) p[i] = (uint8_t)(xs(&s) >> 24);
    } else if (kind == 2) {
        for (i = 0; i < n; i++) p[i] = (uint8_t)(xs(&s) % 4);
    } else if (kind == 3) { /* periodic 65536 */
        uint8_t blk[65536];
        for (size_t k = 0; k < sizeof blk; k++) blk[k] = (uint8_t)('a' + xs(&s) % 26);
        for (i = 0; i < n; i++) p[i] = blk[i % sizeof blk];
    } else if (kind == 4) {
        memset(p, 0, n);
    } else {
        for (i = 0; i < n; i++) p[i] = (uint8_t)(i & 0xFF);
    }
    return p;
}

/* one streaming encode of src (feed 4093, out 4KiB), own ctx */
static int stream_roundtrip(const uint8_t *src, size_t n, int lv)
{
    size_t csz = lzmesh_stream_encode_ctx_size(lv, 262144u, 0);
    lzmesh_stream_ctx_t *ctx;
    uint8_t *win, *out = NULL, *dec;
    size_t olen = 0, ocap = 0, off = 0, cons = 0, w, dn;
    int ok = 0;
    if (!csz) return 0;
    ctx = (lzmesh_stream_ctx_t *)malloc(csz);
    win = (uint8_t *)malloc(4096);
    dec = (uint8_t *)malloc(n ? n : 1);
    if (!ctx || !win || !dec) { free(ctx); free(win); free(dec); return 0; }
    if (!lzmesh_stream_encode_init(ctx, csz, lv, 262144u, 0))
        { free(ctx); free(win); free(dec); return 0; }
    while (off < n) {
        size_t take = n - off < 4093 ? n - off : 4093;
        w = lzmesh_stream_encode_update(ctx, win, 4096, src + off, take, &cons);
        if (w == (size_t)-1 || (w == 0 && cons == 0)) goto out;
        if (w) {
            if (olen + w > ocap) { ocap = (olen + w) * 2 + 65536; out = (uint8_t *)realloc(out, ocap); if (!out) goto out; }
            memcpy(out + olen, win, w); olen += w;
        }
        off += cons;
    }
    while (!lzmesh_stream_encode_done(ctx)) {
        w = lzmesh_stream_encode_finish(ctx, win, 4096);
        if (w == (size_t)-1) goto out;
        if (w) {
            if (olen + w > ocap) { ocap = (olen + w) * 2 + 65536; out = (uint8_t *)realloc(out, ocap); if (!out) goto out; }
            memcpy(out + olen, win, w); olen += w;
        }
        if (w == 0 && !lzmesh_stream_encode_done(ctx)) goto out;
    }
    dn = lzmesh_decode(dec, n, out, olen, NULL);
    ok = (dn == n && !memcmp(dec, src, n));
out:
    free(ctx); free(win); free(out); free(dec);
    return ok;
}

static void *worker(void *arg)
{
    int tid = *(int *)arg;
    bar_wait(); /* cold-start rendezvous */
    for (int it = 0; it < NITER; it++) {
        int ci = (tid * 7 + it) % g_ncell;
        int li = (tid + it) & 3;
        int mode = (tid + it) & 3; /* 0 NULL 1 compat 2 ex 3 strict */
        int lv = LV[li];
        const uint8_t *src = g_cells[ci].data;
        size_t n = g_cells[ci].len;
        size_t cap = n + n / 8 + 65536 + 4096;
        uint8_t *enc = (uint8_t *)malloc(cap);
        uint8_t *dec = (uint8_t *)malloc(n ? n : 1);
        void *scratch = NULL;
        size_t en, dn;
        if (!enc || !dec) { note_fail(tid, "oom", ci, it); free(enc); free(dec); continue; }
        if (mode == 1) {
            scratch = malloc(lzmesh_encode_scratch_size(lv));
            en = lzmesh_encode(enc, cap, src, n, scratch, lv);
        } else if (mode == 2) {
            size_t q = lzmesh_encode_scratch_size_ex(n, lv, 0);
            scratch = malloc(q ? q : 1);
            en = lzmesh_encode_ex(enc, cap, src, n, lv, scratch, q, 0);
        } else if (mode == 3) {
            size_t q = lzmesh_encode_scratch_size_ex(n, lv, 0);
            scratch = malloc(q ? q : 1);
            en = lzmesh_encode_strict(enc, cap, src, n, lv, scratch, q, 0);
        } else {
            en = lzmesh_encode(enc, cap, src, n, NULL, lv);
        }
        if (en == 0)
            note_fail(tid, "enc-zero", ci, lv);
        if (en == 0) { free(enc); free(dec); free(scratch); continue; }
        g_checks[tid]++;
        {
            uint64_t h = fnv(enc, en);
            if (g_fnv[tid][ci][li] == 0) g_fnv[tid][ci][li] = h;
            else if (g_fnv[tid][ci][li] != h) note_fail(tid, "enc-nondeterm", ci, li);
        }
        if (lzmesh_decoded_size(enc, en) != n)
            note_fail(tid, "dsz", ci, li);
        if ((it & 1) == 0) {
            dn = lzmesh_decode(dec, n, enc, en, NULL);
        } else {
            size_t dq = lzmesh_decode_scratch_size();
            void *dsc = malloc(dq ? dq : 1);
            dn = lzmesh_decode_strict(dec, n, enc, en, dsc, dq);
            free(dsc);
        }
        if (dn != n || (n && memcmp(dec, src, n)))
            note_fail(tid, "roundtrip", ci, li);
        else
            g_checks[tid]++;
        if (it % 25 == 0 && !stream_roundtrip(src, n, lv))
            note_fail(tid, "stream-rt", ci, li);
        else if (it % 25 == 0)
            g_checks[tid]++;
        free(enc); free(dec); free(scratch);
    }
    bar_wait(); /* pool cold-start rendezvous */
    {
        int lv = (tid % 2 == 0) ? 0xE01 : 0xE05;
        size_t cap = g_bign + g_bign / 8 + 65536 + 4096;
        uint8_t *enc = (uint8_t *)malloc(cap);
        uint8_t *dec = (uint8_t *)malloc(g_bign);
        size_t en, dn;
        if (!enc || !dec) { note_fail(tid, "big-oom", 0, 0); }
        else {
            en = lzmesh_encode(enc, cap, g_big, g_bign, NULL, lv);
            if (en == 0) note_fail(tid, "big-enc-zero", tid, lv);
            else {
                g_checks[tid]++;
                dn = lzmesh_decode(dec, g_bign, enc, en, NULL);
                if (dn != g_bign || memcmp(dec, g_big, g_bign))
                    note_fail(tid, "big-rt", tid, lv);
                else
                    g_checks[tid]++;
                g_bigfnv[tid] = fnv(enc, en);
            }
        }
        free(enc); free(dec);
    }
    return NULL;
}

int main(void)
{
    static const struct { int kind; size_t n; const char *name; } DEF[] = {
        { 0, 65536, "text64k" }, { 1, 65536, "rand64k" },
        { 2, 131072, "dense128k" }, { 3, 131072, "per128k" },
        { 0, 4096, "text4k" }, { 4, 16384, "zeros16k" },
        { 5, 100000, "ramp100k" }, { 0, 17, "text17" },
    };
    pthread_t th[NTHREAD];
    int tids[NTHREAD];
    int total = 0;
    g_ncell = (int)(sizeof(DEF) / sizeof(DEF[0]));
    for (int i = 0; i < g_ncell; i++) {
        g_cells[i].len = DEF[i].n;
        g_cells[i].name = DEF[i].name;
        g_cells[i].data = gen(DEF[i].kind, DEF[i].n, 0xC01D0000u + (uint32_t)i * 7919u);
        if (!g_cells[i].data) { printf("FAIL setup gen %d\n", i); return 1; }
    }
    g_bign = 9000001u; /* >8MiB: chunked MT pool path */
    g_big = gen(0, g_bign, 0xB16000u);
    if (!g_big) { printf("FAIL setup big\n"); return 1; }
    /* NO codec call in main before this point: threads cold-start. */
    for (int t = 0; t < NTHREAD; t++) {
        tids[t] = t;
        if (pthread_create(&th[t], NULL, worker, &tids[t]) != 0) { printf("FAIL spawn %d\n", t); return 1; }
    }
    for (int t = 0; t < NTHREAD; t++) pthread_join(th[t], NULL);
    /* cross-thread determinism: same (cell,level) fnv must agree */
    for (int ci = 0; ci < g_ncell; ci++)
        for (int li = 0; li < 4; li++) {
            uint64_t h = 0;
            for (int t = 0; t < NTHREAD; t++) {
                if (g_fnv[t][ci][li]) {
                    if (!h) h = g_fnv[t][ci][li];
                    else if (h != g_fnv[t][ci][li]) {
                        printf("FAIL xthread fnv ci=%d li=%d t=%d\n", ci, li, t);
                        g_fail++;
                    }
                }
            }
        }
    for (int par = 0; par < 2; par++) {
        uint64_t h = 0;
        for (int t = par; t < NTHREAD; t += 2) {
            if (!h) h = g_bigfnv[t];
            else if (h != g_bigfnv[t]) { printf("FAIL big xthread fnv t=%d\n", t); g_fail++; }
        }
    }
    for (int t = 0; t < NTHREAD; t++) total += g_checks[t];
    printf("coldstart: threads=%d iters/thread=%d checks=%d fail=%d\n", NTHREAD, NITER, total, g_fail);
    return g_fail != 0;
}
