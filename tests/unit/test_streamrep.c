/* SPDX-License-Identifier: 0BSD */
/*
 * test_streamrep.c — streaming replication of the round-2 buffer
 * fixes (R3-2) + >DS_MAX streaming pins (R3-7).
 *
 * Audit backdrop (REPORT.md): streaming segment builds share the
 * buffer non-first chunk code (u37_build_xq primed parse) and the
 * seg0 whole code (encode_whole); the cls=8 span-verify and the
 * cls=2 gcd keep-best legs live in buffer dispatch routing only
 * (no stale copies in streaming — segments replicate buffer
 * forced-chunked bytes at matched chunk geometry, pinned below).
 *
 * Families through the streaming API: cls=8 sampled-aligned fakes
 * (must not fire cls=8 in buffer route; streaming size <= Apple at
 * parity windows), hex odd-stride de-alias (streaming <= Apple at
 * W=32MiB on random hex; pattern hex matches buffer forced-chunked
 * bound), gcd noisy tiles (<= Apple at W=32MiB; byte-equal to
 * buffer forced-chunked at 256KiB), h3_multi encfuzz2 cell
 * (roundtrip through streaming; ASan-clean), donor spans
 * straddling the history-roll point (exact roundtrip), and a
 * DS_MAX+1MiB zeros stream (encode ok, decoded_size exact, buffer
 * decode refuses untouched above the entry gate).
 * Apple comparisons use dlopen libcompression when available.
 * Exits nonzero on FAIL.
 */
#define _POSIX_C_SOURCE 200809L
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <fcntl.h>
#include <dlfcn.h>
#include <time.h>
#include "lzmesh.h"
#include "test_harness.h"

#define CHECK(cond, ...) do { \
    if (cond) { t_pass(__func__); } \
    else { char d_[256]; snprintf(d_, sizeof d_, __VA_ARGS__); \
           t_fail(__func__, d_); } \
} while (0)

static double now_ms(void) {
    struct timespec ts; clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec * 1e3 + ts.tv_nsec / 1e6;
}
static uint64_t rng_state;
static uint64_t rng_next(void) {
    uint64_t z = (rng_state += 0x9E3779B97F4A7C15ull);
    z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ull;
    z = (z ^ (z >> 27)) * 0x94D049BB133111EBull;
    return z ^ (z >> 31);
}
static void fill_random(uint8_t *p, size_t n) {
    size_t i = 0;
    while (i < n) { uint64_t v = rng_next(); unsigned b;
        for (b = 0; b < 8 && i < n; b++, i++) { p[i] = (uint8_t)v; v >>= 8; } }
}
typedef size_t (*apple_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, int);
static apple_fn apple_enc_fn = NULL, apple_dec_fn = NULL;
static int apple_ok(void) { return apple_enc_fn != NULL; }
static void apple_init(void) {
    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) return;
    apple_enc_fn = (apple_fn)dlsym(h, "compression_encode_buffer");
    apple_dec_fn = (apple_fn)dlsym(h, "compression_decode_buffer");
    if (!apple_dec_fn) apple_enc_fn = NULL;
}
static uint8_t *stream_all(const uint8_t *src, size_t n, int lv, size_t W,
                           size_t *lenp, int *errp) {
    size_t csz = lzmesh_stream_encode_ctx_size(lv, W, 0);
    lzmesh_stream_ctx_t *ctx; uint8_t *out = NULL, *win = NULL;
    size_t olen = 0, ocap = 0, off = 0; const size_t dchunk = 1u << 20;
    int err = 0;
    if (errp) *errp = 0;
    if (!csz) { if (errp) *errp = -1; return NULL; }
    ctx = (lzmesh_stream_ctx_t *)malloc(csz);
    win = (uint8_t *)malloc(dchunk);
    if (!ctx || !win) { free(ctx); free(win); if (errp) *errp = -2; return NULL; }
    if (!lzmesh_stream_encode_init(ctx, csz, lv, W, 0)) {
        free(ctx); free(win); if (errp) *errp = -3; return NULL; }
    while (off < n && !err) {
        size_t take = 65536, cons = 0, w;
        if (take > n - off) take = n - off;
        w = lzmesh_stream_encode_update(ctx, win, dchunk, src + off, take, &cons);
        if (w == (size_t)-1) { err = lzmesh_stream_encode_error(ctx); break; }
        if (w + cons == 0) { err = -4; break; }
        if (w) {
            if (olen + w > ocap) { ocap = (olen + w) * 2u + 65536u;
                out = (uint8_t *)realloc(out, ocap); if (!out) { err = -2; break; } }
            memcpy(out + olen, win, w); olen += w;
        }
        off += cons;
    }
    while (!err && !lzmesh_stream_encode_done(ctx)) {
        size_t w = lzmesh_stream_encode_finish(ctx, win, dchunk);
        if (w == (size_t)-1) { err = lzmesh_stream_encode_error(ctx); break; }
        if (w) {
            if (olen + w > ocap) { ocap = (olen + w) * 2u + 65536u;
                out = (uint8_t *)realloc(out, ocap); if (!out) { err = -2; break; } }
            memcpy(out + olen, win, w); olen += w;
        }
        if (w == 0 && !lzmesh_stream_encode_done(ctx)) { err = -4; break; }
    }
    free(ctx); free(win);
    if (err) { if (errp) *errp = err; free(out); return NULL; }
    if (lenp) *lenp = olen;
    return out;
}
static uint8_t *buf_enc(const uint8_t *src, size_t n, int lv, size_t *lenp) {
    size_t cap = n + n / 8u + 65536u, w;
    uint8_t *dst = (uint8_t *)malloc(cap ? cap : 1);
    if (!dst) return NULL;
    w = lzmesh_encode(dst, cap, src, n, NULL, lv);
    if (!w && n) { free(dst); return NULL; }
    *lenp = w; return dst;
}
static int route_capture(const uint8_t *src, size_t n, int lv, size_t *lenp) {
    int pfd[2], saved, cls = -1;
    uint8_t *enc;
    if (pipe(pfd) != 0) return -1;
    fflush(stderr); saved = dup(2);
    if (saved >= 0) dup2(pfd[1], 2);
    enc = buf_enc(src, n, lv, lenp);
    fflush(stderr);
    if (saved >= 0) { dup2(saved, 2); close(saved); }
    close(pfd[1]);
    {
        char buf[512]; size_t got = 0; ssize_t r;
        while (got < sizeof buf - 1 && (r = read(pfd[0], buf + got, sizeof buf - 1 - got)) > 0)
            got += (size_t)r;
        buf[got] = 0; close(pfd[0]);
        { char *pp = strstr(buf, "cls=");
          if (pp) cls = (int)strtol(pp + 4, NULL, 10); }
    }
    free(enc); return cls;
}
/* streaming cell: returns stream bytes; CHECKs ours roundtrip (+Apple
 * decode interop when apple_ok). If apple_le != 0, CHECKs stream <= Apple
 * buffer size. Prints one INFO line. */
static uint8_t *cell_stream(const char *tag, const uint8_t *src, size_t n,
                            int lv, size_t W, int apple_le, size_t *slenp) {
    size_t sl = 0, al = 0; int err = 0;
    double t0 = now_ms(), t1;
    uint8_t *se = stream_all(src, n, lv, W, &sl, &err);
    t1 = now_ms();
    CHECK(se != NULL && err == 0, "%s stream lv=%X W=%zu err=%d", tag, lv, W, err);
    if (!se) { *slenp = 0; return NULL; }
    {
        uint8_t *dec = (uint8_t *)malloc(n ? n : 1);
        size_t dr = dec ? lzmesh_decode(dec, n, se, sl, NULL) : 0;
        CHECK(dec && dr == n && (n == 0 || memcmp(dec, src, n) == 0),
              "%s rt lv=%X W=%zu dr=%zu", tag, lv, W, dr);
        free(dec);
    }
    if (apple_ok()) {
        size_t cap = n + n / 8u + 65536u;
        uint8_t *ae = (uint8_t *)malloc(cap), *ad = (uint8_t *)malloc(n ? n : 1);
        al = ae ? apple_enc_fn(ae, cap, src, n, NULL, lv) : 0;
        if (apple_le)
            CHECK(al > 0 && sl <= al, "%s stream<=apple lv=%X W=%zu sl=%zu al=%zu",
                  tag, lv, W, sl, al);
        if (ad && ae && al) {
            size_t r = apple_dec_fn(ad, n, se, sl, NULL, lv);
            CHECK(r == n && (n == 0 || memcmp(ad, src, n) == 0),
                  "%s apple-dec(stream) lv=%X W=%zu r=%zu", tag, lv, W, r);
        }
        free(ae); free(ad);
    }
    printf("INFO %s lv=%X W=%zu stream=%zu apple=%zu t=%.0fms\n",
           tag, lv, W, sl, al, t1 - t0);
    *slenp = sl; return se;
}
static void t_cls8(void) {
    static const int LVS[2] = { 0xE05, 0xE09 };
    const size_t n = (size_t)8 << 20, p0 = 64u << 10, dlen = 32u << 10;
    const size_t lag = ((size_t)4 << 20) + 37, q = p0 + lag;
    int var, li;
    for (var = 0; var < 2; var++) {
        uint8_t *src = (uint8_t *)malloc(n);
        size_t i;
        rng_state = 0xC18u + 7919u; fill_random(src, n);
        if (var == 0) memcpy(src + q, src + p0, dlen);
        else for (i = 0; i < dlen; i++) {
            uint8_t b = src[p0 + i];
            if ((i & 255u) >= 32u) b ^= 0xFFu;
            src[q + i] = b;
        }
        for (li = 0; li < 2; li++) {
            size_t bl = 0, cl = 0, sl = 0;
            int cls = route_capture(src, n, LVS[li], &bl);
            uint8_t *ce, *se;
            setenv("LZMESH_MT_CHUNK", "2097152", 1);
            ce = buf_enc(src, n, LVS[li], &cl);
            setenv("LZMESH_MT_CHUNK", "0", 1);
            if (var == 0)
                /* PBYPASS/PBYPASSFLIP: unless LZMESH_MT_BYPASS
                 * parses to exactly 0 (never bypass), the bypass
                 * pre-pass legitimately preempts geometry routing
                 * (no cls= debug line) -- under =1 always, under
                 * AUTO (unset/empty/unparseable) on this
                 * random-headed shape too, reproducing the =1
                 * bytes; buffer size is still gated by
                 * cell_stream <= Apple below. Parse mirrors the
                 * encoder mode parse (strtoull whole string). */
                {
                    const char *be = getenv("LZMESH_MT_BYPASS");
                    int bypass_never = 0;
                    if (be != NULL && *be != '\0') {
                        char *end = NULL;
                        unsigned long long v = strtoull(be, &end, 10);
                        if (end != be && *end == '\0')
                            bypass_never = (v == 0u);
                    }
                    if (bypass_never)
                        CHECK(cls == 8, "cls8-true route cls=%d lv=%X", cls, LVS[li]);
                }
            else {
                CHECK(cls != 8, "cls8-fake nofire cls=%d lv=%X (buf=%zu chunked=%zu)",
                      cls, LVS[li], bl, cl);
                CHECK(ce && bl <= cl, "cls8-fake buf<=chunked lv=%X", LVS[li]);
            }
            free(ce);
            se = cell_stream(var ? "cls8fake" : "cls8true", src, n, LVS[li],
                             (size_t)32 << 20, 1, &sl);
            free(se);
            se = cell_stream(var ? "cls8fake" : "cls8true", src, n, LVS[li],
                             (size_t)8 << 20, 1, &sl);
            free(se);
        }
        free(src);
    }
}
static uint8_t *gen_hex(size_t *out_n, int variant) {
    const size_t sn = (size_t)3 << 20;
    uint8_t *sraw = (uint8_t *)malloc(sn), *out;
    size_t cap = sn / 16 * 96 + 4096, len = 0, i;
    rng_state = 0xBE7u; fill_random(sraw, sn);
    if (variant == 1) for (i = 0; i < sn; i++) sraw[i] = (uint8_t)(i * 7u);
    out = (uint8_t *)malloc(cap);
    for (i = 0; i < sn; i += 16) {
        unsigned k; int w;
        w = snprintf((char *)out + len, cap - len, "%08zx  ", i); len += (size_t)w;
        for (k = 0; k < 16; k++) {
            w = snprintf((char *)out + len, cap - len, "%02x%s", sraw[i + k],
                         k == 7 ? "  " : " ");
            len += (size_t)w;
        }
        w = snprintf((char *)out + len, cap - len, " |"); len += (size_t)w;
        for (k = 0; k < 16; k++) {
            uint8_t b = sraw[i + k];
            out[len++] = (b >= 32 && b < 127) ? b : '.';
        }
        w = snprintf((char *)out + len, cap - len, "|\n"); len += (size_t)w;
    }
    free(sraw); *out_n = len; return out;
}
static void t_hex(void) {
    size_t n = 0, sl = 0, cl = 0;
    uint8_t *src = gen_hex(&n, 0), *se, *ce;
    se = cell_stream("hexrand", src, n, 0xE09, (size_t)32 << 20, 1, &sl);
    free(se); free(src);
    /* pattern hex: chunking-inherent template loss (buffer forced-chunked
     * at 4MiB is worse); pin streaming <= that bound, not <= Apple. */
    src = gen_hex(&n, 1);
    setenv("LZMESH_MT_CHUNK", "4194304", 1);
    ce = buf_enc(src, n, 0xE09, &cl);
    setenv("LZMESH_MT_CHUNK", "0", 1);
    se = cell_stream("hexpat", src, n, 0xE09, (size_t)32 << 20, 0, &sl);
    CHECK(ce && sl <= cl, "hexpat stream<=bufchunk4M sl=%zu cl=%zu", sl, cl);
    free(se); free(ce); free(src);
}
static void t_gcd(void) {
    const size_t n = (size_t)8 << 20, per = 251;
    uint8_t *tile = (uint8_t *)malloc(per), *src = (uint8_t *)malloc(n);
    size_t i, sl = 0, cl = 0, bl = 0;
    uint8_t *se, *ce;
    rng_state = 0x6CDu + per; fill_random(tile, per);
    for (i = 0; i < n; i++) {
        uint8_t b = tile[i % per];
        if ((rng_next() & 255u) == 0) b = (uint8_t)(rng_next() & 0xFFu);
        src[i] = b;
    }
    free(tile);
    { int cls = route_capture(src, n, 0xE01, &bl);
      CHECK(cls == 2, "gcd buffer route cls=%d (gcd clause)", cls); }
    se = cell_stream("gcdnoisy", src, n, 0xE01, (size_t)32 << 20, 1, &sl);
    free(se);
    /* replication pin: streaming at S=256KiB byte-equals buffer
     * forced-chunked at 256KiB (shared non-first chunk code). */
    se = cell_stream("gcdnoisy", src, n, 0xE01, (size_t)256 << 10, 0, &sl);
    setenv("LZMESH_MT_CHUNK", "262144", 1);
    ce = buf_enc(src, n, 0xE01, &cl);
    setenv("LZMESH_MT_CHUNK", "0", 1);
    CHECK(ce && sl == cl && memcmp(se, ce, sl) == 0,
          "gcd stream==bufchunk256 sl=%zu cl=%zu", sl, cl);
    free(se); free(ce); free(src);
}
static void t_h3(void) {
    /* encfuzz2 cell regenerated (test_encfuzz2_huf_end pattern) */
    const size_t P = 65536, L = 65536, D = (size_t)8 << 20; const int k = 2;
    uint64_t seed = 16ull * 1000003ull + (uint64_t)'B' * 9176ull
        + (uint64_t)D * 131ull + (uint64_t)L * 17ull + (uint64_t)P * 31ull
        + (uint64_t)(k * 3 + 4) * 7919ull + (uint64_t)(0xE01 & 0xFF) * 104729ull;
    size_t n = P + L + D + (size_t)k * L, i, sl = 0; int j;
    uint8_t *src = (uint8_t *)malloc(n), *tile = (uint8_t *)malloc(251), *se;
    rng_state = seed; fill_random(src, P); fill_random(src + P, L);
    fill_random(tile, 251);
    for (i = 0; i < D; i++) src[P + L + i] = tile[i % 251];
    free(tile);
    for (j = 0; j < k; j++) memcpy(src + P + L + D + (size_t)j * L, src + P, L);
    se = cell_stream("h3cell", src, n, 0xE01, (size_t)256 << 10, 0, &sl);
    free(se);
    se = cell_stream("h3cell", src, n, 0xE01, (size_t)32 << 20, 1, &sl);
    free(se); free(src);
}
static void t_roll(void) {
    static const size_t KS[5] = { 1, 17, 251, 2048, 4095 };
    const size_t W = (size_t)256 << 10, G = (size_t)1 << 20, N = (size_t)4 << 20, span = 4096;
    unsigned ki;
    for (ki = 0; ki < 5; ki++) {
        uint8_t *src = (uint8_t *)malloc(N); size_t p, q, sl = 0; uint8_t *se;
        rng_state = 0x5011u + (uint64_t)G + KS[ki] * 131u; fill_random(src, N);
        p = G - W - (span - KS[ki]); q = G + 65536;
        memcpy(src + q, src + p, span);
        se = cell_stream("roll", src, N, 0xE05, W, 0, &sl);
        free(se); free(src);
    }
    {   /* donor straddling a segment boundary (prime adjacency) */
        uint8_t *src = (uint8_t *)malloc(N); size_t sl = 0; uint8_t *se;
        rng_state = 0x9011u; fill_random(src, N);
        memcpy(src + G + 65536, src + ((size_t)512 << 10) - 17, span);
        se = cell_stream("rollseg", src, N, 0xE09, W, 0, &sl);
        free(se); free(src);
    }
}
static void t_dsmax_stream(void) {
    /* DS_MAX+1MiB zeros through streaming (procedural feed): encode
     * has no total limit; decoded_size reports the total; buffer
     * decode refuses above the entry gate without touching dst. */
    const size_t total = (size_t)0x7FFFFFFFu + ((size_t)1 << 20);
    const size_t zchunk = (size_t)16 << 20, dchunk = (size_t)4 << 20;
    size_t csz = lzmesh_stream_encode_ctx_size(0xE05, (size_t)32 << 20, 0);
    lzmesh_stream_ctx_t *ctx; uint8_t *win, *zbuf, *out = NULL;
    size_t olen = 0, ocap = 0, left = total; int ok = 1;
    CHECK(csz > 0, "dsmax ctx_size");
    ctx = (lzmesh_stream_ctx_t *)malloc(csz ? csz : 1);
    win = (uint8_t *)malloc(dchunk); zbuf = (uint8_t *)calloc(zchunk, 1);
    CHECK(ctx && win && zbuf, "dsmax allocs");
    if (!ctx || !win || !zbuf) { free(ctx); free(win); free(zbuf); return; }
    ok = lzmesh_stream_encode_init(ctx, csz, 0xE05, (size_t)32 << 20, 0);
    while (ok && left) {
        size_t fl = left < zchunk ? left : zchunk, fo = 0;
        while (ok && fo < fl) {
            size_t cons = 0, w = lzmesh_stream_encode_update(ctx, win, dchunk,
                                                             zbuf + fo, fl - fo, &cons);
            if (w == (size_t)-1) ok = 0;
            else {
                if (w) {
                    if (olen + w > ocap) { ocap = (olen + w) * 2u + 65536u;
                        out = (uint8_t *)realloc(out, ocap); if (!out) ok = 0; }
                    if (ok) { memcpy(out + olen, win, w); olen += w; }
                }
                fo += cons; if (w + cons == 0) ok = 0;
            }
        }
        left -= fl;
    }
    while (ok && !lzmesh_stream_encode_done(ctx)) {
        size_t w = lzmesh_stream_encode_finish(ctx, win, dchunk);
        if (w == (size_t)-1) ok = 0;
        else {
            if (w) {
                if (olen + w > ocap) { ocap = (olen + w) * 2u + 65536u;
                    out = (uint8_t *)realloc(out, ocap); if (!out) ok = 0; }
                if (ok) { memcpy(out + olen, win, w); olen += w; }
            }
            if (w == 0 && !lzmesh_stream_encode_done(ctx)) ok = 0;
        }
    }
    CHECK(ok && lzmesh_stream_encode_error(ctx) == 0, "dsmax stream enc ok");
    CHECK(out && lzmesh_decoded_size(out, olen) == total,
          "dsmax decoded_size total=%zu", total);
    {
        uint8_t small[4096]; size_t r, i; int untouched = 1;
        memset(small, 0xA5, sizeof small);
        r = out ? lzmesh_decode(small, total, out, olen, NULL) : 999;
        for (i = 0; i < sizeof small; i++) if (small[i] != 0xA5) untouched = 0;
        CHECK(r == 0 && untouched, "dsmax decode refuse untouched r=%zu", r);
    }
    free(ctx); free(win); free(zbuf); free(out);
}
int main(void) {
    setenv("LZMESH_MT_WORKERS", "1", 1);
    setenv("LZMESH_R11_TIME", "1", 1); /* read-once knob: before first encode */
    apple_init();
    t_cls8();
    t_hex();
    t_gcd();
    t_h3();
    t_roll();
    t_dsmax_stream();
    printf("streamrep: %d pass %d fail\n", g_pass, g_fail);
    return g_fail ? 1 : 0;
}
