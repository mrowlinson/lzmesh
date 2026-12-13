/* SPDX-License-Identifier: 0BSD */
/* test_edges.c — EDGES items 1/2 durable gate (item3 cold-start lives
 * in test_edges_coldstart.c; item4 is a build-matrix procedure).
 *
 * Item1: guard-page dst_cap sweep (dst and src ending at a PROT_NONE
 * page, alignment offsets 0..15 with sentinels past dst_capacity):
 * encode returns are 0-or-decode-valid and never exceed capacity;
 * decode returns min(cap, decoded) with a correct prefix. Strict /
 * ex / legacy scratch at exactly the queried size, query-1, and
 * unaligned offsets 1..15. Scratch-overlap refusal (the former
 * crash/corrupt cases) at every buffer entry.
 * Item2: streaming feed invariance for feed {1B,4093B,random,all}
 * x out {1B,4KiB,large} byte-identical, plus stream ctx-overlap
 * ERR_ARG refusals. A fault in any guard case kills this binary,
 * which is the intended loud failure under make test. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <unistd.h>
#include "lzmesh.h"
#include "test_harness.h"

#define CHECK(cond, ...) do { \
    if (cond) { t_pass(__func__); } \
    else { char d_[256]; snprintf(d_, sizeof d_, __VA_ARGS__); \
           t_fail(__func__, d_); } \
} while (0)

static uint32_t xs(uint32_t *s)
{
    uint32_t x = *s; x ^= x << 13; x ^= x >> 17; x ^= x << 5; *s = x;
    return x;
}
/* kind 0 text, 1 rand, 2 dense4, 3 periodic65536, 4 zeros */
static uint8_t *gen(int kind, size_t n, uint32_t seed)
{
    uint8_t *p = (uint8_t *)malloc(n ? n : 1);
    uint32_t s = seed ? seed : 1u;
    size_t i;
    if (!p) return NULL;
    if (kind == 0) {
        static const char *W[] = { "the ", "lzmesh ", "guard ",
            "page ", "stream ", "window " };
        i = 0;
        while (i < n) {
            const char *w = W[xs(&s) % 6];
            size_t l = strlen(w), k;
            for (k = 0; k < l && i < n; k++) p[i++] = (uint8_t)w[k];
        }
    } else if (kind == 1) {
        for (i = 0; i < n; i++) p[i] = (uint8_t)(xs(&s) >> 24);
    } else if (kind == 2) {
        for (i = 0; i < n; i++) p[i] = (uint8_t)(xs(&s) % 4);
    } else if (kind == 3) {
        uint8_t blk[65536];
        for (size_t k = 0; k < sizeof blk; k++)
            blk[k] = (uint8_t)('a' + xs(&s) % 26);
        for (i = 0; i < n; i++) p[i] = blk[i % sizeof blk];
    } else {
        memset(p, 0, n);
    }
    return p;
}

static size_t PSZ;
typedef struct { uint8_t *base; uint8_t *guard; size_t maplen; } gmap_t;
static int gmap(gmap_t *g, size_t usable)
{
    size_t npages = (usable + PSZ - 1) / PSZ + 1;
    g->maplen = (npages + 1) * PSZ;
    g->base = (uint8_t *)mmap(NULL, g->maplen, PROT_READ | PROT_WRITE,
                              MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);
    if (g->base == MAP_FAILED) return -1;
    g->guard = g->base + npages * PSZ;
    if (mprotect(g->guard, PSZ, PROT_NONE) != 0) return -1;
    return 0;
}
static uint8_t *gend(gmap_t *g, size_t cap) { return g->guard - cap; }
static uint8_t *galign(gmap_t *g, size_t cap, int align, size_t *slack)
{
    uint8_t *p0 = g->guard - cap;
    size_t cur = (size_t)((uintptr_t)p0 & 15u);
    size_t delta = (cur - (size_t)align + 16u) & 15u;
    *slack = delta;
    return p0 - delta;
}
static int all_byte(const uint8_t *p, size_t n, uint8_t v)
{
    for (size_t i = 0; i < n; i++) if (p[i] != v) return 0;
    return 1;
}
static int dec_ok(const uint8_t *enc, size_t en, const uint8_t *src, size_t n)
{
    uint8_t *d = (uint8_t *)malloc(n ? n : 1);
    size_t r;
    int ok;
    if (!d) return 0;
    r = lzmesh_decode(d, n, enc, en, NULL);
    ok = (r == n && (n == 0 || !memcmp(d, src, n)));
    free(d);
    return ok;
}

typedef struct { int kind; size_t n; int lv; uint32_t seed; } celldef_t;
static const celldef_t CELLS[] = {
    { 0, 0, 0xE05, 11 }, { 0, 1, 0xE05, 12 }, { 0, 100, 0xE05, 13 },
    { 1, 4096, 0xE00, 14 }, { 0, 4096, 0xE09, 15 },
    { 2, 65536, 0xE05, 16 }, { 3, 262144, 0xE01, 17 },
    { 4, 65536, 0xE05, 18 }, { 1, 262144, 0xE05, 19 },
    { 0, 262144, 0xE09, 20 },
};
#define NCELL (sizeof(CELLS) / sizeof(CELLS[0]))

static void t_guard_caps(void)
{
    int bad = 0;
    for (size_t ci = 0; ci < NCELL; ci++) {
        const celldef_t *cd = &CELLS[ci];
        uint8_t *src = gen(cd->kind, cd->n, cd->seed);
        size_t rcap = cd->n + cd->n / 8 + 65536 + 4096;
        uint8_t *ref = (uint8_t *)malloc(rcap);
        size_t need;
        if (!src || !ref) { bad++; free(src); free(ref); continue; }
        need = lzmesh_encode(ref, rcap, src, cd->n, NULL, cd->lv);
        if (need == 0) { bad++; free(src); free(ref); continue; }
        static const int ecls[5] = { 0, 1, 2, 3, 4 };
        for (int k = 0; k < 5; k++) {
            int cls = ecls[k];
            size_t cap = cls == 0 ? 0 : cls == 1 ? 1 : cls == 2 ? need - 1
                       : cls == 3 ? need : need + 1;
            gmap_t gd, gs;
            uint8_t *dst;
            const uint8_t *sp;
            size_t ret;
            if (gmap(&gd, cap + PSZ) != 0) { bad++; continue; }
            dst = gend(&gd, cap);
            ret = lzmesh_encode(dst, cap, src, cd->n, NULL, cd->lv);
            if (ret > cap) bad++;
            if (cap == 0 && ret != 0) bad++;
            if (cap >= cd->n + 6 && ret == 0) bad++;
            if (ret > 0 && !dec_ok(dst, ret, src, cd->n)) bad++;
            munmap(gd.base, gd.maplen);
            /* decode caps */
            {
                size_t dcap = cls == 0 ? 0 : cls == 1 ? 1
                            : cls == 2 ? (cd->n ? cd->n - 1 : 0)
                            : cls == 3 ? cd->n : cd->n + 1;
                size_t want = cd->n == 0 ? 0 : dcap < cd->n ? dcap : cd->n;
                size_t dr;
                if (gmap(&gd, dcap + PSZ) != 0) { bad++; continue; }
                dst = gend(&gd, dcap);
                dr = lzmesh_decode(dst, dcap, ref, need, NULL);
                if (dr != want) bad++;
                if (dr > 0 && memcmp(dst, src, dr)) bad++;
                munmap(gd.base, gd.maplen);
            }
            /* src ending at guard (encode + decode), cap==need */
            if (gmap(&gs, cd->n + PSZ) != 0 || gmap(&gd, need + PSZ) != 0) {
                bad++;
                continue;
            }
            sp = gend(&gs, cd->n);
            memcpy((void *)sp, src, cd->n);
            dst = gend(&gd, need);
            ret = lzmesh_encode(dst, need, sp, cd->n, NULL, cd->lv);
            if (ret > need) bad++;
            if (ret > 0 && !dec_ok(dst, ret, src, cd->n)) bad++;
            munmap(gs.base, gs.maplen);
            munmap(gd.base, gd.maplen);
            if (gmap(&gs, need + PSZ) != 0 || gmap(&gd, cd->n + PSZ) != 0) {
                bad++;
                continue;
            }
            sp = gend(&gs, need);
            memcpy((void *)sp, ref, need);
            dst = gend(&gd, cd->n);
            ret = lzmesh_decode(dst, cd->n, sp, need, NULL);
            if (ret != cd->n || (cd->n && memcmp(dst, src, cd->n))) bad++;
            munmap(gs.base, gs.maplen);
            munmap(gd.base, gd.maplen);
            (void)cls;
        }
        free(src); free(ref);
    }
    CHECK(bad == 0, "guard caps bad=%d cells=%zu", bad, NCELL);
}

static void t_guard_align(void)
{
    int bad = 0;
    static const size_t sub[2] = { 5, 9 }; /* dense64k e05, text256k e09 */
    for (unsigned si = 0; si < 2; si++) {
        const celldef_t *cd = &CELLS[sub[si]];
        uint8_t *src = gen(cd->kind, cd->n, cd->seed);
        size_t rcap = cd->n + cd->n / 8 + 65536 + 4096;
        uint8_t *ref = (uint8_t *)malloc(rcap);
        size_t need;
        if (!src || !ref) { bad++; free(src); free(ref); continue; }
        need = lzmesh_encode(ref, rcap, src, cd->n, NULL, cd->lv);
        for (int ci2 = 0; ci2 < 3; ci2++) {
            size_t ecap = ci2 == 0 ? need - 1 : ci2 == 1 ? need : need + 1;
            size_t dcap = ci2 == 0 ? cd->n - 1 : ci2 == 1 ? cd->n : cd->n + 1;
            for (int al = 0; al < 16; al++) {
                gmap_t gd;
                size_t slack, ret;
                uint8_t *dst;
                if (gmap(&gd, ecap + PSZ) != 0) { bad++; continue; }
                dst = galign(&gd, ecap, al, &slack);
                if (slack) memset(dst + ecap, 0xA5, slack);
                ret = lzmesh_encode(dst, ecap, src, cd->n, NULL, cd->lv);
                if (ret > ecap) bad++;
                if (ret > 0 && !dec_ok(dst, ret, src, cd->n)) bad++;
                if (slack && !all_byte(dst + ecap, slack, 0xA5)) bad++;
                munmap(gd.base, gd.maplen);
                if (gmap(&gd, dcap + PSZ) != 0) { bad++; continue; }
                dst = galign(&gd, dcap, al, &slack);
                if (slack) memset(dst + dcap, 0xA5, slack);
                ret = lzmesh_decode(dst, dcap, ref, need, NULL);
                {
                    size_t want = dcap < cd->n ? dcap : cd->n;
                    if (ret != want) bad++;
                    if (ret > 0 && memcmp(dst, src, ret)) bad++;
                }
                if (slack && !all_byte(dst + dcap, slack, 0xA5)) bad++;
                munmap(gd.base, gd.maplen);
            }
        }
        free(src); free(ref);
    }
    CHECK(bad == 0, "guard align bad=%d", bad);
}

static void t_scratch_sizes(void)
{
    static const struct { int kind; size_t n; int lv; uint32_t seed; } SH[2] = {
        { 0, 200001, 0xE05, 31 }, { 1, 65536, 0xE09, 32 },
    };
    int bad = 0;
    for (unsigned si = 0; si < 2; si++) {
        size_t n = SH[si].n, lv = (size_t)SH[si].lv;
        size_t dcap = n + n / 8 + 65536 + 4096;
        uint8_t *src = gen(SH[si].kind, n, SH[si].seed);
        uint8_t *ref = (uint8_t *)malloc(dcap);
        uint8_t *got = (uint8_t *)malloc(dcap);
        uint8_t *dec = (uint8_t *)malloc(n);
        size_t refn, q, compat, dq, w;
        if (!src || !ref || !got || !dec) { bad++; continue; }
        refn = lzmesh_encode(ref, dcap, src, n, NULL, (int)lv);
        q = lzmesh_encode_scratch_size_ex(n, (int)lv, 0);
        compat = lzmesh_encode_scratch_size((int)lv);
        dq = lzmesh_decode_scratch_size();
        if (!refn || !q || !compat || !dq) { bad++; free(src); free(ref); free(got); free(dec); continue; }
        /* strict: q ok, q-1 refuses untouched, NULL refuses */
        {
            uint8_t *sc = (uint8_t *)malloc(q);
            memset(sc, 0xA5, q);
            w = lzmesh_encode_strict(got, dcap, src, n, (int)lv, sc, q, 0);
            if (w != refn || memcmp(got, ref, refn)) bad++;
            memset(got, 0x5A, dcap);
            w = lzmesh_encode_strict(got, dcap, src, n, (int)lv, sc, q - 1, 0);
            if (w != 0 || !all_byte(got, dcap, 0x5A)) bad++;
            w = lzmesh_encode_strict(got, dcap, src, n, (int)lv, NULL, 0, 0);
            if (w != 0 || !all_byte(got, dcap, 0x5A)) bad++;
            free(sc);
        }
        /* strict/ex/legacy unaligned offsets 1..15 */
        for (int off = 1; off < 16; off++) {
            uint8_t *raw = (uint8_t *)malloc(q + 64);
            uint8_t *sc = raw + off;
            w = lzmesh_encode_ex(got, dcap, src, n, (int)lv, sc, q, 0);
            if (w != refn || memcmp(got, ref, refn)) bad++;
            free(raw);
            {
                /* strict at exact q, unaligned: may refuse 0 (the
                 * alignment pad eats <16B of heap) but must never
                 * fault, corrupt, or return wrong bytes */
                uint8_t *raw5 = (uint8_t *)malloc(q + 64);
                size_t w5 = lzmesh_encode_strict(got, dcap, src, n,
                                                 (int)lv, raw5 + off, q, 0);
                if (w5 != 0 && (w5 != refn || memcmp(got, ref, refn))) bad++;
                free(raw5);
            }
            {
                uint8_t *raw2 = (uint8_t *)malloc(compat + 64);
                w = lzmesh_encode(got, dcap, src, n, raw2 + off, (int)lv);
                if (w != refn || memcmp(got, ref, refn)) bad++;
                free(raw2);
            }
            {
                uint8_t *raw3 = (uint8_t *)malloc(dq + 64);
                w = lzmesh_decode(dec, n, ref, refn, raw3 + off);
                if (w != n || memcmp(dec, src, n)) bad++;
                free(raw3);
            }
            {
                uint8_t *raw4 = (uint8_t *)malloc(dq + 64);
                w = lzmesh_decode_strict(dec, n, ref, refn, raw4 + off, dq);
                if (w != n || memcmp(dec, src, n)) bad++;
                free(raw4);
            }
        }
        /* ex q-1 ignored wholesale; decode strict q ok / q-1 refuses */
        {
            uint8_t *sc = (uint8_t *)malloc(q);
            w = lzmesh_encode_ex(got, dcap, src, n, (int)lv, sc, q - 1, 0);
            if (w != refn || memcmp(got, ref, refn)) bad++;
            free(sc);
        }
        {
            uint8_t *dsc = (uint8_t *)malloc(dq);
            w = lzmesh_decode_strict(dec, n, ref, refn, dsc, dq);
            if (w != n || memcmp(dec, src, n)) bad++;
            memset(dec, 0x5A, n);
            w = lzmesh_decode_strict(dec, n, ref, refn, dsc, dq - 1);
            if (w != 0 || !all_byte(dec, n, 0x5A)) bad++;
            free(dsc);
        }
        free(src); free(ref); free(got); free(dec);
    }
    CHECK(bad == 0, "scratch sizes/unaligned bad=%d", bad);
}

static void t_scratch_overlap(void)
{
    enum { N = 65536 };
    size_t dcap = (size_t)N + N / 8 + 65536 + 4096;
    uint8_t *src = gen(0, N, 41);
    uint8_t *ref = (uint8_t *)malloc(dcap);
    uint8_t *got = (uint8_t *)malloc(dcap);
    size_t refn, q, dq, w;
    int bad = 0;
    if (!src || !ref || !got) { CHECK(0, "alloc overlap"); return; }
    refn = lzmesh_encode(ref, dcap, src, N, NULL, 0xE05);
    q = lzmesh_encode_scratch_size_ex(N, 0xE05, 0);
    dq = lzmesh_decode_scratch_size();
    if (!refn || !q) { bad++; }
    /* strict scratch==src / ==dst: refuse 0, dst untouched */
    {
        uint8_t *big = (uint8_t *)malloc(q + N + 1024);
        memcpy(big, src, N);
        memset(got, 0x5A, dcap);
        w = lzmesh_encode_strict(got, dcap, big, N, 0xE05, big, q, 0);
        if (w != 0 || !all_byte(got, dcap, 0x5A)) bad++;
        w = lzmesh_encode_strict(big, dcap, src, N, 0xE05, big, q, 0);
        if (w != 0) bad++;
        free(big);
    }
    /* legacy encode scratch==dst (former crash) and ex scratch==src */
    {
        size_t compat = lzmesh_encode_scratch_size(0xE05);
        uint8_t *big = (uint8_t *)malloc(dcap + compat + 1024);
        w = lzmesh_encode(big, dcap, src, N, big, 0xE05);
        if (w != 0) bad++;
        free(big);
    }
    {
        uint8_t *big = (uint8_t *)malloc(q + N + 1024);
        memcpy(big, src, N);
        w = lzmesh_encode_ex(got, dcap, big, N, 0xE05, big, q, 0);
        if (w != 0) bad++;
        free(big);
    }
    /* decode scratch==dst / ==src */
    {
        uint8_t *big = (uint8_t *)malloc(dq + N + 1024);
        memcpy(big, ref, refn);
        w = lzmesh_decode(big, N, ref, refn, big);
        if (w != 0) bad++;
        w = lzmesh_decode_strict(big, N, ref, refn, big, dq);
        if (w != 0) bad++;
        memcpy(big, ref, refn);
        w = lzmesh_decode(got, N, big, refn, big);
        if (w != 0) bad++;
        free(big);
    }
    free(src); free(ref); free(got);
    CHECK(bad == 0, "scratch overlap refusals bad=%d", bad);
}

/* streaming: feed 0=all 1=1B 2=4093 3=random; compare to reference */
static uint8_t *stream_all(const uint8_t *src, size_t n, int lv, size_t W,
                           int feed, size_t dchunk, size_t *lenp, int *errp)
{
    size_t csz = lzmesh_stream_encode_ctx_size(lv, W, 0);
    lzmesh_stream_ctx_t *ctx = (lzmesh_stream_ctx_t *)malloc(csz ? csz : 1);
    uint8_t *win = (uint8_t *)malloc(dchunk ? dchunk : 1);
    uint8_t *out = NULL;
    size_t olen = 0, ocap = 0, off = 0;
    uint32_t rng = 0xFEED1234u;
    int err = 0;
    *errp = 0;
    if (!csz || !ctx || !win
        || !lzmesh_stream_encode_init(ctx, csz, lv, W, 0)) {
        *errp = -1; free(ctx); free(win); return NULL;
    }
    while (off < n && !err) {
        size_t take, cons = 0, w;
        if (feed == 0) take = n - off;
        else if (feed == 1) take = 1;
        else if (feed == 2) take = 4093;
        else take = (size_t)(xs(&rng) % 70000 + 1);
        if (take > n - off) take = n - off;
        w = lzmesh_stream_encode_update(ctx, win, dchunk, src + off, take, &cons);
        if (w == (size_t)-1) { err = lzmesh_stream_encode_error(ctx); break; }
        if (w + cons == 0) { err = -4; break; }
        if (w) {
            if (olen + w > ocap) {
                ocap = (olen + w) * 2 + 65536;
                out = (uint8_t *)realloc(out, ocap);
                if (!out) { err = -2; break; }
            }
            memcpy(out + olen, win, w); olen += w;
        }
        off += cons;
    }
    while (!err && !lzmesh_stream_encode_done(ctx)) {
        size_t w = lzmesh_stream_encode_finish(ctx, win, dchunk);
        if (w == (size_t)-1) { err = lzmesh_stream_encode_error(ctx); break; }
        if (w) {
            if (olen + w > ocap) {
                ocap = (olen + w) * 2 + 65536;
                out = (uint8_t *)realloc(out, ocap);
                if (!out) { err = -2; break; }
            }
            memcpy(out + olen, win, w); olen += w;
        }
        if (w == 0 && !lzmesh_stream_encode_done(ctx)) { err = -4; break; }
    }
    free(ctx); free(win);
    if (err) { *errp = err; free(out); return NULL; }
    *lenp = olen;
    return out;
}

static void t_stream_invariance(void)
{
    static const struct { int kind; size_t n; int lv; size_t W; uint32_t seed; } SC[3] = {
        { 0, 300000, 0xE05, 262144u, 51 },
        { 2, 262144, 0xE09, 262144u, 52 },
        { 3, 1048576, 0xE05, 1048576u, 53 },
    };
    static const size_t OUTS[3] = { 1, 4096, 1u << 20 };
    int bad = 0, combos = 0;
    for (unsigned ci = 0; ci < 3; ci++) {
        uint8_t *src = gen(SC[ci].kind, SC[ci].n, SC[ci].seed);
        size_t reflen = 0;
        int err = 0;
        uint8_t *ref;
        if (!src) { bad++; continue; }
        ref = stream_all(src, SC[ci].n, SC[ci].lv, SC[ci].W, 0, 1u << 20,
                         &reflen, &err);
        if (!ref || !dec_ok(ref, reflen, src, SC[ci].n)) bad++;
        for (int fk = 0; fk < 4; fk++) {
            /* 1B feed only on the <=300k cells (runtime bound) */
            if (fk == 1 && SC[ci].n > 300000) continue;
            for (int oi = 0; oi < 3; oi++) {
                size_t olen = 0;
                int e2 = 0;
                uint8_t *o;
                if (fk == 0 && oi == 2) continue;
                o = stream_all(src, SC[ci].n, SC[ci].lv, SC[ci].W, fk,
                               OUTS[oi], &olen, &e2);
                combos++;
                if (!o || olen != reflen || memcmp(o, ref, reflen)) bad++;
                free(o);
            }
        }
        free(ref); free(src);
    }
    CHECK(bad == 0, "stream invariance bad=%d combos=%d", bad, combos);
}

static void t_stream_overlap(void)
{
    size_t csz = lzmesh_stream_encode_ctx_size(0xE05, 262144u, 0);
    uint8_t *buf = (uint8_t *)malloc(csz + 65536);
    uint8_t *dst = (uint8_t *)malloc(65536);
    uint8_t inchunk[16];
    size_t cons = 0, w;
    lzmesh_stream_ctx_t *ctx = (lzmesh_stream_ctx_t *)buf;
    int bad = 0;
    memset(inchunk, 'x', sizeof inchunk);
    if (!csz || !buf || !dst) { CHECK(0, "alloc stream overlap"); return; }
    lzmesh_stream_encode_init(ctx, csz, 0xE05, 262144u, 0);
    w = lzmesh_stream_encode_update(ctx, buf + 64, 4096, inchunk, 16, &cons);
    if (w != (size_t)-1
        || lzmesh_stream_encode_error(ctx) != LZMESH_STREAM_ERR_ARG) bad++;
    free(buf); free(dst);
    buf = (uint8_t *)malloc(csz + 65536); dst = (uint8_t *)malloc(65536);
    ctx = (lzmesh_stream_ctx_t *)buf;
    lzmesh_stream_encode_init(ctx, csz, 0xE05, 262144u, 0);
    w = lzmesh_stream_encode_update(ctx, dst, 4096, dst, 16, &cons);
    if (w != (size_t)-1
        || lzmesh_stream_encode_error(ctx) != LZMESH_STREAM_ERR_ARG) bad++;
    free(buf); free(dst);
    buf = (uint8_t *)malloc(csz + 65536);
    ctx = (lzmesh_stream_ctx_t *)buf;
    lzmesh_stream_encode_init(ctx, csz, 0xE05, 262144u, 0);
    w = lzmesh_stream_encode_finish(ctx, buf + 32, 4096);
    if (w != (size_t)-1
        || lzmesh_stream_encode_error(ctx) != LZMESH_STREAM_ERR_ARG) bad++;
    free(buf);
    CHECK(bad == 0, "stream overlap refusals bad=%d", bad);
}

int main(void)
{
    PSZ = (size_t)sysconf(_SC_PAGESIZE);
    if (PSZ == 0) PSZ = 4096;
    t_guard_caps();
    t_guard_align();
    t_scratch_sizes();
    t_scratch_overlap();
    t_stream_invariance();
    t_stream_overlap();
    printf("edges: %d pass %d fail\n", g_pass, g_fail);
    return g_fail ? 1 : 0;
}
