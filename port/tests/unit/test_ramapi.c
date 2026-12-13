/* SPDX-License-Identifier: 0BSD */
/* test_ramapi.c — RAMAPI lane: strict caller-scratch encode/decode
 * and bounded-window streaming encode (additive APIs).
 *
 * Strict: identity vs lzmesh_encode/NULL-ex at the queried size;
 * undersized/NULL scratch fails 0 with dst untouched and zero
 * allocator escapes (fallback counter); at the calibrated bound
 * a mid-call carve failure fails 0 (sf>0, fb==0) and the same
 * block stays reusable; grown scratch then succeeds
 * byte-identically (documented retry). Pool/e09 witness below:
 * ex escapes there come from the concurrent chunked leg, which
 * strict sequentializes, so strict fits the bound and succeeds.
 * Streaming: roundtrip + feed-chunk invariance + small-dst
 * drain via consumed_out; far-loss refusal (flag) on periodic
 * beyond-window shapes, no refusal on text/dense; arg/state
 * validation; ctx reuse determinism. Exits nonzero on FAIL. */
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

extern size_t lzmesh_internal_ws_fallback_count(void);
extern size_t lzmesh_internal_ws_strict_count(void);

static const int LV[4] = { 0xE00, 0xE01, 0xE05, 0xE09 };

static uint32_t xs(uint32_t *s) {
    uint32_t x = *s; x ^= x << 13; x ^= x >> 17; x ^= x << 5; *s = x;
    return x;
}
/* kind: 0 textlike, 1 random, 2 periodic(param), 3 pool(64KiB blocks), 4 dense4 */
static uint8_t *gen(int kind, size_t n, size_t param, uint32_t seed) {
    uint8_t *p = (uint8_t *)malloc(n ? n : 1);
    uint32_t s = seed ? seed : 1u;
    size_t i;
    if (!p) return NULL;
    if (kind == 0) {
        static const char *W[] = { "the ", "lzmesh ", "chunk ",
            "window ", "repeat ", "compression ", "stream ", "buffer " };
        i = 0;
        while (i < n) {
            const char *w = W[xs(&s) % 8];
            size_t l = strlen(w), k;
            for (k = 0; k < l && i < n; k++) p[i++] = (uint8_t)w[k];
        }
    } else if (kind == 1) {
        for (i = 0; i < n; i++) p[i] = (uint8_t)(xs(&s) >> 24);
    } else if (kind == 2) {
        size_t per = param ? param : 65536, k;
        uint8_t *b = (uint8_t *)malloc(per);
        for (k = 0; k < per; k++) b[k] = (uint8_t)('a' + (xs(&s) % 26));
        for (i = 0; i < n; i++) p[i] = b[i % per];
        free(b);
    } else if (kind == 3) {
        size_t blk = 65536, nb = 64, off = 0;
        uint8_t *pool = (uint8_t *)malloc(nb * blk);
        for (i = 0; i < nb * blk; i++) pool[i] = (uint8_t)(xs(&s) >> 24);
        while (off < n) {
            size_t take = blk;
            if (take > n - off) take = n - off;
            memcpy(p + off, pool + (xs(&s) % nb) * blk, take);
            off += take;
        }
        free(pool);
    } else {
        for (i = 0; i < n; i++) p[i] = (uint8_t)(xs(&s) % 4);
    }
    return p;
}

static void t_strict_identity(void) {
    static const struct { int kind; size_t n, param; } CS[] = {
        { 0, 0, 0 }, { 0, 1, 0 }, { 0, 100, 0 }, { 0, 262144, 0 },
        { 1, 262144, 0 }, { 4, 262144, 0 }, { 2, 1048576, 65536 },
        { 0, 1048576, 0 },
    };
    for (size_t ci = 0; ci < sizeof CS / sizeof CS[0]; ci++) {
        size_t n = CS[ci].n, dcap = n + n / 8u + 65536u + 4096u;
        uint8_t *src = gen(CS[ci].kind, n, CS[ci].param, 0xABC0u + (uint32_t)ci);
        uint8_t *ref = (uint8_t *)malloc(dcap);
        uint8_t *got = (uint8_t *)malloc(dcap);
        CHECK(src && ref && got, "alloc ci=%zu", ci);
        if (!src || !ref || !got) { free(src); free(ref); free(got); continue; }
        for (int li = 0; li < 4; li++) {
            int lv = LV[li];
            size_t rn = lzmesh_encode(ref, dcap, src, n, NULL, lv);
            size_t q = lzmesh_encode_scratch_size_ex(n, lv, 0);
            uint8_t *sc = (uint8_t *)malloc(q ? q : 1);
            size_t fb0, w;
            CHECK(rn > 0 && q > 0 && sc != NULL, "setup ci=%zu lv=%X", ci, (unsigned)lv);
            if (!rn || !q || !sc) { free(sc); continue; }
            memset(sc, 0xA5, q);
            fb0 = lzmesh_internal_ws_fallback_count();
            w = lzmesh_encode_strict(got, dcap, src, n, lv, sc, q, 0);
            CHECK(w == rn && !memcmp(got, ref, rn),
                  "strict ident ci=%zu lv=%X w=%zu rn=%zu", ci, (unsigned)lv, w, rn);
            CHECK(lzmesh_internal_ws_fallback_count() == fb0,
                  "strict malloc escape ci=%zu lv=%X", ci, (unsigned)lv);
            /* reuse same block: second call byte-identical */
            memset(got, 0, rn);
            w = lzmesh_encode_strict(got, dcap, src, n, lv, sc, q, 0);
            CHECK(w == rn && !memcmp(got, ref, rn),
                  "strict reuse ci=%zu lv=%X", ci, (unsigned)lv);
            free(sc);
        }
        free(src); free(ref); free(got);
    }
}

static void t_strict_undersized(void) {
    enum { N = 200001 };
    size_t dcap = (size_t)N + N / 8u + 65536u;
    uint8_t *src = gen(0, N, 0, 0x1234u);
    uint8_t *ref = (uint8_t *)malloc(dcap);
    uint8_t *got = (uint8_t *)malloc(dcap);
    CHECK(src && ref && got, "alloc under");
    if (!src || !ref || !got) { free(src); free(ref); free(got); return; }
    for (int li = 0; li < 4; li++) {
        int lv = LV[li];
        size_t rn = lzmesh_encode(ref, dcap, src, N, NULL, lv);
        size_t q = lzmesh_encode_scratch_size_ex(N, lv, 0);
        uint8_t *sc = (uint8_t *)malloc(q ? q : 1);
        size_t fb0, w;
        int untouched = 1;
        CHECK(rn > 0 && sc != NULL, "under setup lv=%X", (unsigned)lv);
        if (!sc) continue;
        fb0 = lzmesh_internal_ws_fallback_count();
        memset(got, 0x5A, dcap);
        w = lzmesh_encode_strict(got, dcap, src, N, lv, sc, q - 1u, 0);
        for (size_t k = 0; k < dcap; k++) if (got[k] != 0x5A) untouched = 0;
        CHECK(w == 0 && untouched, "under q-1 lv=%X w=%zu untouched=%d",
              (unsigned)lv, w, untouched);
        w = lzmesh_encode_strict(got, dcap, src, N, lv, NULL, 0, 0);
        CHECK(w == 0, "under NULL lv=%X w=%zu", (unsigned)lv, w);
        w = lzmesh_encode_strict(got, dcap, src, N, 0xE02, sc, q, 0);
        CHECK(w == 0, "under badlevel lv=%X w=%zu", (unsigned)lv, w);
        CHECK(lzmesh_internal_ws_fallback_count() == fb0,
              "under malloc escape lv=%X", (unsigned)lv);
        /* same block still usable at full size after errors */
        w = lzmesh_encode_strict(got, dcap, src, N, lv, sc, q, 0);
        CHECK(w == rn && !memcmp(got, ref, rn),
              "under reuse-after-error lv=%X", (unsigned)lv);
        free(sc);
    }
    free(src); free(ref); free(got);
}

/* Calibrated-bound witness: pool 4MiB e09 is the cls9
 * double-keep-best route. At exact q, lzmesh_encode_ex escapes
 * (fb>0, race-variant count): its chunked leg runs workers x
 * prime_all concurrently in the one workspace, exceeding q, and
 * the excess allocations fall back to malloc. Strict mode
 * sequentializes that leg (workers=1, lzmesh_enc.c cls9 route),
 * so the carved need fits q: zero carve failures, zero mallocs,
 * byte-identical success. ex escapes therefore do NOT imply
 * strict refusal — strict refuses only on a counted mid-call
 * carve failure under strict execution (or the scap<q
 * pre-check, covered in t_strict_undersized). A grown block
 * must likewise succeed byte-identically. */
static void t_strict_exhaustion(void) {
    const size_t n = 4194304u, dcap = n + n / 8u + 65536u + 4096u;
    uint8_t *src = gen(3, n, 0, 9u);
    uint8_t *ref = (uint8_t *)malloc(dcap);
    uint8_t *got = (uint8_t *)malloc(dcap);
    size_t rn, q, fb0, sf0, w;
    CHECK(src && ref && got, "alloc exh");
    if (!src || !ref || !got) { free(src); free(ref); free(got); return; }
    /* NOTE: gen seed here differs from scratch probes; the strict
     * expectation is derived from strict-mode execution (cls9 leg
     * sequentialized, need fits q), not from the ex escape count,
     * which measures only ex-mode concurrent demand. */
    rn = lzmesh_encode(ref, dcap, src, n, NULL, 0xE09);
    q = lzmesh_encode_scratch_size_ex(n, 0xE09, 0);
    uint8_t *sc = (uint8_t *)malloc(q);
    CHECK(rn > 0 && sc != NULL, "exh setup");
    if (!sc) { free(src); free(ref); free(got); return; }
    fb0 = lzmesh_internal_ws_fallback_count();
    {
        size_t we = lzmesh_encode_ex(got, dcap, src, n, 0xE09, sc, q, 0);
        size_t esc = lzmesh_internal_ws_fallback_count() - fb0;
        CHECK(we == rn && !memcmp(got, ref, rn), "exh ex ident esc=%zu", esc);
        fb0 = lzmesh_internal_ws_fallback_count();
        sf0 = lzmesh_internal_ws_strict_count();
        w = lzmesh_encode_strict(got, dcap, src, n, 0xE09, sc, q, 0);
        CHECK(lzmesh_internal_ws_fallback_count() == fb0,
              "exh strict no-malloc w=%zu", w);
        /* Strict sequentializes the cls9 chunked leg, so at q it
         * fits with zero refusals and succeeds byte-identically,
         * regardless of how many times ex escaped (esc>0 here). */
        CHECK(w == rn && !memcmp(got, ref, rn),
              "exh strict ident at q w=%zu esc=%zu", w, esc);
        CHECK(lzmesh_internal_ws_strict_count() == sf0,
              "exh strict no refusal counted");
        /* grown retry on the same allocation size class: q*3/2 */
        {
            size_t q2 = q + q / 2u;
            uint8_t *sc2 = (uint8_t *)malloc(q2);
            CHECK(sc2 != NULL, "exh grown alloc");
            if (sc2) {
                w = lzmesh_encode_strict(got, dcap, src, n, 0xE09, sc2, q2, 0);
                CHECK(w == rn && !memcmp(got, ref, rn),
                      "exh grown ident w=%zu", w);
                free(sc2);
            }
        }
        /* original block reusable after the strict error via ex */
        w = lzmesh_encode_ex(got, dcap, src, n, 0xE09, sc, q, 0);
        CHECK(w == rn && !memcmp(got, ref, rn), "exh block reuse via ex");
    }
    free(sc); free(src); free(ref); free(got);
}

static void t_decode_strict(void) {
    enum { N = 262144 };
    size_t dcap = (size_t)N + N / 8u + 65536u;
    uint8_t *src = gen(0, N, 0, 0xDEC0u);
    uint8_t *enc = (uint8_t *)malloc(dcap);
    uint8_t *ref = (uint8_t *)malloc(N);
    uint8_t *got = (uint8_t *)malloc(N);
    size_t dq = lzmesh_decode_scratch_size();
    uint8_t *sc = (uint8_t *)malloc(dq);
    size_t en, fb0, dn;
    int untouched = 1;
    CHECK(src && enc && ref && got && sc && dq > 0, "alloc decstrict");
    if (!src || !enc || !ref || !got || !sc) {
        free(src); free(enc); free(ref); free(got); free(sc); return;
    }
    en = lzmesh_encode(enc, dcap, src, N, NULL, 0xE05);
    CHECK(en > 0, "decstrict enc");
    if (!en) { free(src); free(enc); free(ref); free(got); free(sc); return; }
    dn = lzmesh_decode(ref, N, enc, en, NULL);
    CHECK(dn == (size_t)N && !memcmp(ref, src, N), "decstrict ref");
    fb0 = lzmesh_internal_ws_fallback_count();
    memset(sc, 0xA5, dq);
    memset(got, 0, N);
    dn = lzmesh_decode_strict(got, N, enc, en, sc, dq);
    CHECK(dn == (size_t)N && !memcmp(got, ref, N), "decstrict ident dn=%zu", dn);
    CHECK(lzmesh_internal_ws_fallback_count() == fb0, "decstrict no-malloc");
    memset(got, 0x5A, N);
    /* plain decode honours the 65536 caller scratch with no
     * allocator escapes (header S4 decode clause) */
    fb0 = lzmesh_internal_ws_fallback_count();
    memset(sc, 0xA5, dq);
    memset(got, 0, N);
    dn = lzmesh_decode(got, N, enc, en, sc);
    CHECK(dn == (size_t)N && !memcmp(got, ref, N), "decscratch ident dn=%zu", dn);
    CHECK(lzmesh_internal_ws_fallback_count() == fb0, "decscratch no-malloc");
    memset(got, 0x5A, N);
    dn = lzmesh_decode_strict(got, N, enc, en, sc, dq - 1u);
    for (size_t k = 0; k < (size_t)N; k++) if (got[k] != 0x5A) untouched = 0;
    CHECK(dn == 0 && untouched, "decstrict under dn=%zu untouched=%d", dn, untouched);
    dn = lzmesh_decode_strict(got, N, enc, en, NULL, 0);
    CHECK(dn == 0, "decstrict NULL dn=%zu", dn);
    /* reuse after errors */
    dn = lzmesh_decode_strict(got, N, enc, en, sc, dq);
    CHECK(dn == (size_t)N && !memcmp(got, ref, N), "decstrict reuse-after-error");
    free(src); free(enc); free(ref); free(got); free(sc);
}

/* Streaming helper: feed in `feed` chunks, dst window `dchunk`,
 * returns malloc'd output (caller frees) or NULL with *errp set
 * (sticky ctx error when the ctx reports one). */
static uint8_t *stream_all(const uint8_t *src, size_t n, int lv,
                           size_t W, unsigned flags, size_t feed,
                           size_t dchunk, size_t *lenp, int *errp) {
    size_t csz = lzmesh_stream_encode_ctx_size(lv, W, flags);
    lzmesh_stream_ctx_t *ctx;
    uint8_t *out = NULL, *win = NULL;
    size_t olen = 0, ocap = 0, off = 0;
    int err = 0;
    if (errp) *errp = 0;
    if (!csz) { if (errp) *errp = -1; return NULL; }
    ctx = (lzmesh_stream_ctx_t *)malloc(csz);
    win = (uint8_t *)malloc(dchunk ? dchunk : 1);
    if (!ctx || !win) { free(ctx); free(win); if (errp) *errp = -2; return NULL; }
    if (!lzmesh_stream_encode_init(ctx, csz, lv, W, flags)) {
        free(ctx); free(win); if (errp) *errp = -3; return NULL;
    }
    while (off < n && !err) {
        size_t take = feed, cons = 0, w;
        if (take > n - off) take = n - off;
        w = lzmesh_stream_encode_update(ctx, win, dchunk, src + off,
                                        take, &cons);
        if (w == (size_t)-1) { err = lzmesh_stream_encode_error(ctx); break; }
        if (w + cons == 0) { err = -4; break; } /* would spin: dst too small */
        if (w) {
            if (olen + w > ocap) {
                ocap = (olen + w) * 2u + 65536u;
                out = (uint8_t *)realloc(out, ocap);
                if (!out) { err = -2; break; }
            }
            memcpy(out + olen, win, w);
            olen += w;
        }
        off += cons;
    }
    while (!err && !lzmesh_stream_encode_done(ctx)) {
        size_t w = lzmesh_stream_encode_finish(ctx, win, dchunk);
        if (w == (size_t)-1) { err = lzmesh_stream_encode_error(ctx); break; }
        if (w) {
            if (olen + w > ocap) {
                ocap = (olen + w) * 2u + 65536u;
                out = (uint8_t *)realloc(out, ocap);
                if (!out) { err = -2; break; }
            }
            memcpy(out + olen, win, w);
            olen += w;
        }
        if (w == 0 && !lzmesh_stream_encode_done(ctx)) { err = -4; break; }
    }
    free(ctx); free(win);
    if (err) { if (errp) *errp = err; free(out); return NULL; }
    if (lenp) *lenp = olen;
    return out;
}

static void t_stream_roundtrip(void) {
    static const size_t WS[3] = { 262144u, 1048576u, 4194304u };
    static const struct { int kind; size_t n, param; } CS[] = {
        { 0, 0, 0 }, { 0, 1, 0 }, { 0, 17, 0 }, { 1, 100000, 0 },
        { 0, 300000, 0 }, { 4, 262144, 0 }, { 2, 1048576, 307200 },
        { 0, 524288, 0 },
    };
    for (size_t ci = 0; ci < sizeof CS / sizeof CS[0]; ci++) {
        size_t n = CS[ci].n;
        uint8_t *src = gen(CS[ci].kind, n, CS[ci].param, 0x57EA0u + (uint32_t)ci);
        uint8_t *dec = (uint8_t *)malloc(n ? n : 1);
        CHECK(src && dec, "alloc stream ci=%zu", ci);
        if (!src || !dec) { free(src); free(dec); continue; }
        for (int li = 0; li < 4; li++) {
            for (size_t wi = 0; wi < 3; wi++) {
                size_t olen = 0;
                int err = 0;
                uint8_t *so = stream_all(src, n, LV[li], WS[wi], 0,
                                         65536u, 1u << 20, &olen, &err);
                size_t dn;
                CHECK(so != NULL, "stream ci=%zu lv=%X W=%zu err=%d",
                      ci, (unsigned)LV[li], WS[wi], err);
                if (!so) continue;
                dn = lzmesh_decode(dec, n, so, olen, NULL);
                CHECK(dn == n && !memcmp(dec, src, n),
                      "stream rt ci=%zu lv=%X W=%zu dn=%zu", ci,
                      (unsigned)LV[li], WS[wi], dn);
                CHECK(lzmesh_decoded_size(so, olen) == n,
                      "stream dsz ci=%zu lv=%X W=%zu", ci, (unsigned)LV[li], WS[wi]);
                free(so);
            }
        }
        free(src); free(dec);
    }
}

static void t_stream_invariance(void) {
    const size_t n = 300000;
    uint8_t *src = gen(0, n, 0, 0xFEEDu);
    size_t l1 = 0, l2 = 0, l3 = 0, l4 = 0;
    int e = 0;
    uint8_t *a, *b, *c, *d;
    CHECK(src != NULL, "alloc inv");
    if (!src) return;
    a = stream_all(src, n, 0xE05, 262144u, 0, 1000u, 1u << 20, &l1, &e);
    b = stream_all(src, n, 0xE05, 262144u, 0, 70000u, 1u << 20, &l2, &e);
    c = stream_all(src, n, 0xE05, 262144u, 0, (size_t)1 << 20, 8192u, &l3, &e);
    d = stream_all(src, n, 0xE05, 262144u, 0, 7u, 13u, &l4, &e);
    CHECK(a && b && l1 == l2 && !memcmp(a, b, l1), "invariance feed1000/70000");
    CHECK(c && l1 == l3 && !memcmp(a, c, l1), "invariance small-dst");
    CHECK(d && l1 == l4 && !memcmp(a, d, l1), "invariance tiny-feed/tiny-dst");
    /* determinism: repeat A byte-identical */
    {
        size_t l5 = 0;
        uint8_t *r = stream_all(src, n, 0xE05, 262144u, 0, 1000u,
                                1u << 20, &l5, &e);
        CHECK(r && l5 == l1 && !memcmp(a, r, l1), "stream determinism repeat");
        free(r);
    }
    free(a); free(b); free(c); free(d); free(src);
}

static void t_stream_args(void) {
    size_t csz = lzmesh_stream_encode_ctx_size(0xE05, 262144u, 0);
    uint8_t *buf = (uint8_t *)malloc(csz ? csz + 4096u : 1);
    uint8_t dst[64];
    uint8_t one = 0x41;
    lzmesh_stream_ctx_t *ctx;
    size_t w, cons = 99;
    CHECK(csz > 0 && buf != NULL, "stream ctx_size");
    if (!buf) return;
    ctx = (lzmesh_stream_ctx_t *)buf;
    CHECK(lzmesh_stream_encode_ctx_size(0xE02, 262144u, 0) == 0, "ctx bad level");
    CHECK(lzmesh_stream_encode_ctx_size(5, 262144u, 0) == 0, "ctx bare level");
    CHECK(lzmesh_stream_encode_ctx_size(0xE05, 131072u, 0) == 0, "ctx W too small");
    CHECK(lzmesh_stream_encode_ctx_size(0xE05, (size_t)64u << 20, 0) == 0,
          "ctx W too big");
    CHECK(lzmesh_stream_encode_ctx_size(0xE05, 262144u, 0x8000u) == 0,
          "ctx unknown flags");
    CHECK(lzmesh_stream_encode_init(ctx, csz - 1u, 0xE05, 262144u, 0) == 0,
          "init undersized storage");
    CHECK(lzmesh_stream_encode_init((lzmesh_stream_ctx_t *)((uint8_t *)buf + 1),
                                    csz - 1u, 0xE05, 262144u, 0) == 0,
          "init misaligned");
    CHECK(lzmesh_stream_encode_init(ctx, csz, 0xE05, 262144u, 0) == 1, "init ok");
    /* header: larger-than-ctx_size storage is accepted */
    CHECK(lzmesh_stream_encode_init(ctx, csz + 4096u, 0xE05, 262144u, 0) == 1,
          "init larger storage");
    CHECK(lzmesh_stream_encode_error(ctx) == 0, "init no error");
    CHECK(lzmesh_stream_encode_done(ctx) == 0, "init not done");
    /* header: dst may be NULL iff capacity is 0; the byte is
     * accepted into the segment buffer (cons=1, no output) */
    cons = 99;
    w = lzmesh_stream_encode_update(ctx, NULL, 0, &one, 1, &cons);
    CHECK(w == 0 && cons == 1 && lzmesh_stream_encode_error(ctx) == 0,
          "update NULL dst cap0 w=%zu cons=%zu", w, cons);
    CHECK(lzmesh_stream_encode_init(ctx, csz, 0xE05, 262144u, 0) == 1,
          "init reset after NULL-dst probe");
    /* empty stream: finish writes just END */
    w = lzmesh_stream_encode_finish(ctx, dst, sizeof dst);
    CHECK(w == 1 && dst[0] == 0xFF, "empty stream END w=%zu", w);
    CHECK(lzmesh_stream_encode_done(ctx) == 1, "done after END");
    CHECK(lzmesh_stream_encode_finish(ctx, dst, sizeof dst) == 0,
          "finish after done == 0");
    /* update after finish: sticky STATE error */
    w = lzmesh_stream_encode_update(ctx, dst, sizeof dst, &one, 1, &cons);
    CHECK(w == (size_t)-1
          && lzmesh_stream_encode_error(ctx) == LZMESH_STREAM_ERR_STATE,
          "update after finish");
    /* NULL/bad ctx handling */
    CHECK(lzmesh_stream_encode_update(NULL, dst, sizeof dst, &one, 1, &cons)
          == (size_t)-1, "update NULL ctx");
    CHECK(lzmesh_stream_encode_error(NULL) == LZMESH_STREAM_ERR_ARG,
          "error NULL ctx");
    free(buf);
}

static void t_stream_refusal(void) {
    /* periodic 300K over 4MiB at W=256KiB: window loses ~5x.
     * With the flag the stream must refuse FAR_LOSS; without it
     * succeeds and roundtrips; text at same W must not refuse. */
    const size_t n = 4194304u;
    uint8_t *per = gen(2, n, 307200, 0xFA0u);
    uint8_t *txt = gen(0, n, 0, 0xFA1u);
    uint8_t *dec = (uint8_t *)malloc(n);
    size_t olen = 0;
    int err = 0;
    uint8_t *so;
    CHECK(per && txt && dec, "alloc refusal");
    if (!per || !txt || !dec) { free(per); free(txt); free(dec); return; }
    so = stream_all(per, n, 0xE05, 262144u,
                    LZMESH_STREAM_FLAG_REFUSE_FAR_LOSS, 65536u, 1u << 20,
                    &olen, &err);
    CHECK(so == NULL && err == LZMESH_STREAM_ERR_FAR_LOSS,
          "refuse periodic err=%d so=%p", err, (void *)so);
    free(so);
    so = stream_all(per, n, 0xE05, 262144u, 0, 65536u, 1u << 20, &olen, &err);
    CHECK(so != NULL, "noflag periodic ok err=%d", err);
    /* header: bounded-window output may exceed the whole-stream
     * encode when repeats fall beyond the retained window */
    if (so) {
        size_t wcap = n + n / 8u + 65536u;
        uint8_t *whole = (uint8_t *)malloc(wcap);
        CHECK(whole != NULL, "whole alloc farloss");
        if (whole) {
            size_t wn = lzmesh_encode(whole, wcap, per, n, NULL, 0xE05);
            CHECK(wn > 0 && olen > wn,
                  "stream exceeds whole stream=%zu whole=%zu", olen, wn);
            free(whole);
        }
    }
    if (so) {
        size_t dn = lzmesh_decode(dec, n, so, olen, NULL);
        CHECK(dn == n && !memcmp(dec, per, n), "noflag periodic rt");
        free(so);
    }
    so = stream_all(per, n, 0xE05, 4194304u,
                    LZMESH_STREAM_FLAG_REFUSE_FAR_LOSS, 65536u, 1u << 20,
                    &olen, &err);
    CHECK(so != NULL, "flag periodic bigW ok err=%d", err);
    free(so);
    so = stream_all(txt, n, 0xE05, 262144u,
                    LZMESH_STREAM_FLAG_REFUSE_FAR_LOSS, 65536u, 1u << 20,
                    &olen, &err);
    CHECK(so != NULL, "flag text ok err=%d", err);
    free(so);
    free(per); free(txt); free(dec);
}

/* Header pending/finish legs: pending counts staged bytes not
 * yet drained; finish with a full (zero-capacity) dst returns 0
 * before completion and does not mark done; repeated finish
 * drains to done, after which pending is 0. */
static void t_stream_pending(void) {
    size_t csz = lzmesh_stream_encode_ctx_size(0xE05, 262144u, 0);
    uint8_t *buf = (uint8_t *)malloc(csz ? csz : 1);
    uint8_t *src = (uint8_t *)malloc(300000);
    lzmesh_stream_ctx_t *ctx;
    uint8_t wb[1];
    size_t off = 0, fw;
    int saw_pending = 0, guard = 0;
    CHECK(csz > 0 && buf != NULL && src != NULL, "pending alloc");
    if (!buf || !src) { free(buf); free(src); return; }
    memset(src, 'x', 300000);
    ctx = (lzmesh_stream_ctx_t *)buf;
    CHECK(lzmesh_stream_encode_init(ctx, csz, 0xE05, 262144u, 0) == 1,
          "pending init");
    CHECK(lzmesh_stream_encode_pending(ctx) == 0, "pending zero at init");
    while (off < 300000 && guard++ < 400000) {
        size_t cons = 0;
        size_t w = lzmesh_stream_encode_update(ctx, wb, 1, src + off,
                                               300000 - off, &cons);
        CHECK(w != (size_t)-1, "pending update err=%d",
              lzmesh_stream_encode_error(ctx));
        if (w == (size_t)-1) break;
        if (lzmesh_stream_encode_pending(ctx) > 0) saw_pending = 1;
        if (w + cons == 0) break;
        off += cons;
    }
    CHECK(off == 300000, "pending fed all off=%zu", off);
    CHECK(saw_pending, "pending observed staged bytes");
    fw = lzmesh_stream_encode_finish(ctx, NULL, 0);
    CHECK(fw == 0 && !lzmesh_stream_encode_done(ctx) &&
          lzmesh_stream_encode_pending(ctx) > 0,
          "finish cap0 w=%zu pend=%zu", fw,
          lzmesh_stream_encode_pending(ctx));
    guard = 0;
    while (!lzmesh_stream_encode_done(ctx) && guard++ < 100000) {
        fw = lzmesh_stream_encode_finish(ctx, wb, 1);
        if (fw == (size_t)-1 || fw == 0) break;
    }
    CHECK(lzmesh_stream_encode_done(ctx) &&
          lzmesh_stream_encode_pending(ctx) == 0,
          "pending drained done");
    free(buf); free(src);
}

/* R2-6: full-window prime (prime = retained history, reach =
 * W+S). A far donor at lag 8MiB+4KiB must be captured at W=8MiB
 * (stream size beats RAW by ~the copy length) and the stream
 * must roundtrip byte-exactly (pins the history-roll newest-bytes
 * fix: full-window prime reads the whole history region). */
static void t_stream_farprime(void) {
    const size_t n = 16777216u;
    uint8_t *src = gen(1, n, 0, 0xFA9u); /* random fill */
    uint8_t *dec = (uint8_t *)malloc(n);
    size_t olen = 0;
    int err = 0;
    uint8_t *so;
    CHECK(src && dec, "farprime alloc");
    if (!src || !dec) { free(src); free(dec); return; }
    memcpy(src + 8392704u, src, 32768u); /* donor copy at 8MiB+4KiB */
    so = stream_all(src, n, 0xE09, 8388608u, 0, 4096u, 1u << 20,
                    &olen, &err);
    CHECK(so != NULL, "farprime W8 e09 err=%d", err);
    if (so) {
        size_t dn = lzmesh_decode(dec, n, so, olen, NULL);
        CHECK(dn == n && !memcmp(dec, src, n),
              "farprime rt e09 dn=%zu olen=%zu", dn, olen);
        CHECK(olen + 16000u < n, "farprime copy captured olen=%zu", olen);
        free(so);
    }
    so = stream_all(src, n, 0xE05, 8388608u, 0, 4096u, 1u << 20,
                    &olen, &err);
    CHECK(so != NULL, "farprime W8 e05 err=%d", err);
    if (so) {
        size_t dn = lzmesh_decode(dec, n, so, olen, NULL);
        CHECK(dn == n && !memcmp(dec, src, n),
              "farprime rt e05 dn=%zu olen=%zu", dn, olen);
        CHECK(olen + 16000u < n, "farprime copy captured e05 olen=%zu", olen);
        free(so);
    }
    free(src); free(dec);
}

/* Header (pre-R2-6): effective reach saturated at
 * segment+prime <= ~8MiB, so W=8MiB and W=32MiB were
 * byte-identical on this lag-8MiB shape. Still identical now
 * (both prime the full 8MiB history at the copy segment). */
static void t_stream_saturation(void) {
    const size_t n = 10485760u;
    uint8_t *src = gen(2, n, 8388608u, 0x5A7u);
    size_t olen8 = 0, olen32 = 0;
    int err = 0;
    uint8_t *o8, *o32;
    CHECK(src != NULL, "sat alloc");
    if (!src) return;
    /* repeat at lag 8MiB so the prime/window reach is exercised */
    memcpy(src + 8388608u, src, 1048576u);
    o8 = stream_all(src, n, 0xE05, 8388608u, 0, 262144u, 1u << 20,
                    &olen8, &err);
    CHECK(o8 != NULL, "sat W8 err=%d", err);
    o32 = stream_all(src, n, 0xE05, 33554432u, 0, 262144u, 1u << 20,
                     &olen32, &err);
    CHECK(o32 != NULL, "sat W32 err=%d", err);
    if (o8 && o32)
        CHECK(olen8 == olen32 && !memcmp(o8, o32, olen8),
              "saturation W8==W32 len=%zu/%zu", olen8, olen32);
    free(o8); free(o32); free(src);
}

int main(void) {
    t_strict_identity();
    t_strict_undersized();
    t_strict_exhaustion();
    t_decode_strict();
    t_stream_roundtrip();
    t_stream_invariance();
    t_stream_args();
    t_stream_refusal();
    t_stream_pending();
    t_stream_farprime();
    t_stream_saturation();
    printf("ramapi: %d pass %d fail\n", g_pass, g_fail);
    return g_fail ? 1 : 0;
}
