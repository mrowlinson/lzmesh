/* SPDX-License-Identifier: 0BSD */
/*
 * test_incsnap.c -- RAMINCSNAP R9+R10 regression.
 *
 * R9 caps retained per-block probe-memo lanes (p16_mblk in
 * h3_multi loop 1 and the traw_mb twin in u37_build) at a budget;
 * evicted blocks take the stock re-probe path in loop 2. R10 sizes
 * the S2 snap-retry esc2 scratch buffer by a first-pass measure
 * need instead of n+n/8+64K (a zero measure allocates nothing).
 * Both must be byte-identical to the uncapped encoder.
 *
 * This binary forces the maximal-eviction arm
 * (LZMESH_INCSNAP_BUDGET=0, set before the first encode; the knob
 * is read once at first use) and checks length+FNV pins harvested
 * from the pre-R9/R10 encoder on the same generated buffers, plus
 * decode roundtrip and call-order invariance over reused buffers.
 * Black-box: links the library; pins are the oracle.
 */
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

static uint32_t xs(uint32_t *s) {
    uint32_t x = *s; x ^= x << 13; x ^= x >> 17; x ^= x << 5; *s = x;
    return x;
}

static uint64_t fnv64(const uint8_t *p, size_t n) {
    uint64_t h = 1469598103934665603ull;
    size_t i;
    for (i = 0; i < n; i++) { h ^= p[i]; h *= 1099511628211ull; }
    return h;
}

/* kind: 0 inc(random), 1 words, 2 dense4, 3 mixed(words|inc), 4 runs */
static uint8_t *gen(int kind, size_t n, uint32_t seed) {
    static const char *W[] = { "the ", "quick ", "brown ", "fox ",
        "lzmesh ", "token ", "\n", "compression ", "stream " };
    uint8_t *p = (uint8_t *)malloc(n ? n : 1);
    uint32_t s = seed ? seed : 1u;
    size_t i;
    if (!p) return NULL;
    if (kind == 0) {
        for (i = 0; i < n; i++) p[i] = (uint8_t)(xs(&s) >> 24);
    } else if (kind == 1) {
        i = 0;
        while (i < n) {
            const char *w = W[xs(&s) % 9];
            size_t l = strlen(w), k;
            for (k = 0; k < l && i < n; k++) p[i++] = (uint8_t)w[k];
        }
    } else if (kind == 2) {
        uint8_t pool[64][4];
        int a, b;
        for (a = 0; a < 64; a++)
            for (b = 0; b < 4; b++) pool[a][b] = (uint8_t)(xs(&s) >> 24);
        i = 0;
        while (i < n) {
            const uint8_t *e = pool[xs(&s) % 64];
            int k;
            for (k = 0; k < 4 && i < n; k++) p[i++] = e[k];
        }
    } else if (kind == 3) {
        uint8_t *a = gen(1, n / 2, seed);
        uint8_t *b = gen(0, n - n / 2, seed + 1u);
        if (a && b) { memcpy(p, a, n / 2); memcpy(p + n / 2, b, n - n / 2); }
        free(a); free(b);
    } else {
        i = 0;
        while (i < n) {
            uint8_t v = (uint8_t)(xs(&s) >> 24);
            size_t run = 1u + xs(&s) % 70000u, k;
            for (k = 0; k < run && i < n; k++) p[i++] = v;
        }
    }
    return p;
}

typedef struct {
    const char *name;
    int kind;
    size_t n;
    int level; /* full form */
    unsigned workers;
    size_t plen;
    uint64_t fnv;
} pin_cell;

/* Pins harvested from the pre-change encoder (fresh process per
 * cell, MAX budget = uncapped) on these exact generators.
 * PDISC re-pin: words1m-e05 AUTO-mirrors (hit8 0.99, distinct 23)
 * 164729 -> 150452 (smaller; =0 reproduces the old pin; dense4 and
 * mixed cells stock under AUTO and are unchanged).
 * P9FLIP re-pin: words2m-e09 AUTO-mirrors (same clause-1 signal)
 * 328502 -> 325552 (smaller; MIRROR9=0 reproduces the old pin
 * byte-exact, =1 == AUTO; Apple e09 329735, bound never over).
 * PSKIP3 re-pin: mixed2m-e05 fnv only (len 1214102 unchanged,
 * <= Apple 1214305; BUDGET=0 and uncapped both produce the new
 * bytes, verified; all other pins byte-identical). */
static const pin_cell PINS[] = {
    { "inc256k-e05", 0, 262144u, 0xE05, 1, 262150, 0x403a8cf1283912b3ull },
    { "inc1m-e05", 0, 1048576u, 0xE05, 1, 1048582, 0x7e0eec573f6927f4ull },
    { "inc4m-e05", 0, 4194304u, 0xE05, 1, 4194310, 0x1d73e2fae1d7043eull },
    { "inc1m-e09", 0, 1048576u, 0xE09, 1, 1048582, 0x7e0eec573f6927f4ull },
    { "inc1m-e01", 0, 1048576u, 0xE01, 1, 1048582, 0x7e0eec573f6927f4ull },
    { "inc4m-e05w8", 0, 4194304u, 0xE05, 8, 4194310, 0x1d73e2fae1d7043eull },
    { "words1m-e05", 1, 1048576u, 0xE05, 1, 150452, 0x60555415c4855162ull },
    { "words2m-e09", 1, 2097152u, 0xE09, 1, 325552, 0x9af63e11cd4de066ull },
    { "dense4-1m-e05", 2, 1048576u, 0xE05, 1, 240453, 0x921e7768de4e55b0ull },
    { "dense4-1m-e09", 2, 1048576u, 0xE09, 1, 237644, 0x81dccd47c3f1f1edull },
    { "mixed2m-e05", 3, 2097152u, 0xE05, 1, 1214102, 0xd61eea813a3a0cdbull },
    { "runs1m-e05", 4, 1048576u, 0xE05, 1, 211, 0xf4af450735d6ba39ull },
};

static uint8_t *buf_dst, *buf_dec;
static size_t cap_dst;

static size_t do_enc(const uint8_t *src, size_t n, int level,
                     unsigned workers, uint64_t *fnv_out) {
    size_t plen = lzmesh_encode_ex(buf_dst, cap_dst, src, n, level,
                                   NULL, 0, workers);
    if (fnv_out != NULL)
        *fnv_out = plen ? fnv64(buf_dst, plen) : 0;
    return plen;
}

static void test_pins(void) {
    size_t ci;
    for (ci = 0; ci < sizeof PINS / sizeof PINS[0]; ci++) {
        const pin_cell *c = &PINS[ci];
        uint8_t *src = gen(c->kind, c->n, 777u);
        uint64_t f = 0;
        size_t plen;
        int rt;
        if (!src) { t_fail(c->name, "oom-gen"); continue; }
        plen = do_enc(src, c->n, c->level, c->workers, &f);
        rt = (plen > 0
              && lzmesh_decode(buf_dec, c->n, buf_dst, plen, NULL) == c->n
              && memcmp(buf_dec, src, c->n) == 0);
        if (plen == c->plen && f == c->fnv && rt)
            t_pass(c->name);
        else {
            char d_[256];
            snprintf(d_, sizeof d_,
                     "got plen=%zu fnv=%016llx rt=%d want plen=%zu fnv=%016llx",
                     plen, (unsigned long long)f, rt, c->plen,
                     (unsigned long long)c->fnv);
            t_fail(c->name, d_);
        }
        free(src);
    }
}

/* Call-order invariance: reused src/dst buffers, unrelated encodes
 * and a decode between repeats must not change target bytes
 * (eviction is call-scoped; no stale memo may leak across calls). */
static void test_sequence(void) {
    uint8_t *target = gen(0, 1048576u, 4242u); /* inc 1MiB */
    uint8_t *other = gen(1, 1048576u, 999u);   /* words 1MiB */
    uint64_t f1 = 0, f2 = 0;
    size_t n1, n2;
    if (!target || !other) { t_fail("seq-oom", "alloc"); goto done; }
    n1 = do_enc(target, 1048576u, 0xE05, 1, &f1);
    (void)do_enc(other, 1048576u, 0xE09, 1, NULL);
    (void)do_enc(other, 1048576u, 0xE01, 8, NULL);
    (void)lzmesh_decode(buf_dec, 1048576u, buf_dst, n1, NULL);
    n2 = do_enc(target, 1048576u, 0xE05, 1, &f2);
    CHECK(n1 > 0 && n1 == n2 && f1 == f2, "n1=%zu n2=%zu f1=%016llx f2=%016llx",
          n1, n2, (unsigned long long)f1, (unsigned long long)f2);
    /* Overwrite the reused src buffer in place (batch pattern):
     * encoding different bytes at the same address must match the
     * fresh-buffer result for those bytes. */
    {
        uint8_t *alt = gen(1, 1048576u, 31337u);
        uint64_t fa = 0, fb = 0;
        size_t na, nb;
        if (!alt) { t_fail("seq-overwrite-oom", "alloc"); goto done; }
        na = do_enc(alt, 1048576u, 0xE05, 1, &fa);
        memcpy(target, alt, 1048576u);
        nb = do_enc(target, 1048576u, 0xE05, 1, &fb);
        CHECK(na == nb && fa == fb, "na=%zu nb=%zu fa=%016llx fb=%016llx",
              na, nb, (unsigned long long)fa, (unsigned long long)fb);
        free(alt);
    }
done:
    free(target);
    free(other);
}

int main(void) {
    /* MUST be first: the budget knob is read once at first use. */
    setenv("LZMESH_INCSNAP_BUDGET", "0", 1);
    cap_dst = (size_t)32 << 20;
    buf_dst = (uint8_t *)malloc(cap_dst);
    buf_dec = (uint8_t *)malloc((size_t)8 << 20);
    if (!buf_dst || !buf_dec) { t_fail("alloc", "oom"); return 1; }
    test_pins();
    test_sequence();
    free(buf_dst);
    free(buf_dec);
    printf("INCSNAP pass=%d fail=%d\n", g_pass, g_fail);
    return g_fail ? 1 : 0;
}
