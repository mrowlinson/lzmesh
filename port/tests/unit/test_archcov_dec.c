/* SPDX-License-Identifier: 0BSD */
/*
 * test_archcov_dec.c — archcov lane decoder-coverage pins.
 *
 * (1) Hand-built COMP streams (all-RAW modes, sb=0 dists, valid lane
 *     index) exercising grouped-slot edges: valid decode, grouped
 *     lit-escape C16 reject (len count truncated), eq CAPLEG stop
 *     (ds landed by a lit copy before a pending match), grouped
 *     match-escape C16 reject (sel=7 tokens, len count 0), and margin
 *     lane-false paths (lane-index fields shrinking lane_cby[1]/[4]
 *     below the 72B/40B margin proofs; decode result unchanged).
 * (2) API-entry edges: oversize (>0x7FFFFFFF) size/cap gates, NULL
 *     dst/src with nonzero sizes, range-wrapping scratch overlap,
 *     strict dst==scratch overlap — all must return 0 untouched.
 * (3) Corpus pins: decode selected fuzz/corpus seeds at a fixed
 *     1MiB cap and compare the return value recorded at lane time
 *     (valid streams return their decoded size; crafted rejects 0;
 *     END+trailing returns the block total per S4.8).
 * Exit 0 iff zero FAILs.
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

static void put16le(uint8_t *p, uint32_t v) { p[0] = (uint8_t)v; p[1] = (uint8_t)(v >> 8); }
static void put32le(uint8_t *p, uint32_t v) {
    p[0] = (uint8_t)v; p[1] = (uint8_t)(v >> 8);
    p[2] = (uint8_t)(v >> 16); p[3] = (uint8_t)(v >> 24);
}

/* Hand stream: ntok tokens; normal tok byte 0xE7 (lit escape run3,
 * sel=4 new-dist, len_f=7 -> mlen 9) or, when matchesc, the first 8
 * tok bytes are 0x3F (lit0, sel=7, len_f=7 -> match escape) and the
 * footer len count is forced to 0. Dist symbols are 0x00 (sb=0, d=1).
 * Fields (7 lane lengths) default to all-zero; ib=7, bs_len=100. */
static uint8_t *build_hand(size_t ntok, int len_override, uint32_t ds_override,
                           const uint32_t *fields, int matchesc, size_t *out_n) {
    size_t litn = 1, i;
    for (i = 0; i < ntok; i++) {
        uint32_t lit_f = (matchesc && i < 8) ? 0 : 3;
        litn += lit_f == 3 ? 3 : lit_f;
    }
    size_t lenn_br = matchesc ? (ntok - 8) : ntok;
    size_t lenn_field = matchesc ? 0 : (len_override >= 0 ? (size_t)len_override : ntok);
    size_t br_len = litn + ntok + lenn_br + ntok;
    size_t bo = 9 + br_len, bs_len = 100, fo = bo + bs_len;
    size_t total = fo + 10 + 1;
    uint8_t *b = (uint8_t *)calloc(total, 1);
    if (!b) return NULL;
    b[0] = 0x01;
    put32le(b + 1, ds_override ? ds_override : (uint32_t)(1 + ntok * 12));
    put16le(b + 5, (uint32_t)bo);
    put16le(b + 7, (uint32_t)fo);
    uint8_t *p = b + 9;
    for (i = 0; i < litn; i++) *p++ = (uint8_t)(i * 7 + 3);
    for (i = 0; i < ntok; i++) *p++ = (matchesc && i < 8) ? 0x3F : 0xE7;
    p += lenn_br; /* len bytes are zero */
    p += ntok;    /* dist bytes are zero (dsym 0x00) */
    /* lane index at b+bo+payload, fields LSB-first ib=7, index_size 7 */
    {
        size_t payload = bs_len - 7, fi;
        uint8_t *idx = b + bo + payload;
        static const uint32_t zero7[7] = {0, 0, 0, 0, 0, 0, 0};
        const uint32_t *f = fields ? fields : zero7;
        for (fi = 0; fi < 7; fi++)
            for (uint32_t bit = 0; bit < 7; bit++) {
                size_t bi = fi * 7 + bit;
                if ((f[fi] >> bit) & 1u) idx[bi >> 3] |= (uint8_t)(1u << (bi & 7));
            }
        idx[6] = (uint8_t)((idx[6] & 7) | (7u << 3));
    }
    p = b + fo;
    put16le(p + 0, 0);
    put16le(p + 2, (uint32_t)ntok);
    put16le(p + 4, (uint32_t)lenn_field);
    put16le(p + 6, (uint32_t)litn);
    put16le(p + 8, (uint32_t)ntok);
    b[total - 1] = 0xFF;
    *out_n = total;
    return b;
}

static uint8_t *g_dst;
static size_t dec_cap(const uint8_t *b, size_t n, size_t cap) {
    return lzmesh_decode(g_dst, cap, b, n, NULL);
}

static void test_hand(void) {
    size_t n = 0;
    uint8_t *b = build_hand(1000, -1, 0, NULL, 0, &n);
    CHECK(b && dec_cap(b, n, 12001) == 12001, "hand valid full=%zu", b ? dec_cap(b, n, 12001) : 0);
    CHECK(b && dec_cap(b, n, 6000) == 6000, "hand valid cap-prefix");
    free(b);
    b = build_hand(1000, 1, 0, NULL, 0, &n);
    CHECK(b && dec_cap(b, n, 12001) == 0, "hand grp lit-escape c16");
    free(b);
    b = build_hand(1000, -1, 11992, NULL, 0, &n);
    CHECK(b && dec_cap(b, n, 11992) == 11992, "hand capleg stop");
    free(b);
    b = build_hand(1000, -1, 20000, NULL, 1, &n);
    CHECK(b && dec_cap(b, n, 20000) == 0, "hand grp match-escape c16");
    free(b);
    {
        static const uint32_t f_lane1[7] = {40, 0, 0, 0, 0, 0, 0};
        static const uint32_t f_lane4[7] = {0, 0, 0, 40, 0, 0, 0};
        static const uint32_t f_lane4_40[7] = {0, 0, 0, 70, 0, 0, 0};
        b = build_hand(1000, -1, 0, f_lane1, 0, &n);
        CHECK(b && dec_cap(b, n, 12001) == 12001, "hand margin lane1-false decodes");
        free(b);
        b = build_hand(1000, -1, 0, f_lane4, 0, &n);
        CHECK(b && dec_cap(b, n, 12001) == 12001, "hand margin lane4-false decodes");
        free(b);
        b = build_hand(1000, -1, 0, f_lane4_40, 0, &n);
        CHECK(b && dec_cap(b, n, 12001) == 12001, "hand margin40 lane4-false decodes");
        free(b);
    }
}

static void test_api_edges(void) {
    uint8_t buf[64] = {0};
    uint8_t dst[64] = {0};
    uint8_t *scr = (uint8_t *)malloc(65536);
    CHECK(scr != NULL, "edge scratch alloc");
    if (!scr) return;
    CHECK(lzmesh_decode(dst, 10, buf, 10, (void *)(uintptr_t)(size_t)-4096) == 0,
          "edge scratch range wrap");
    CHECK(lzmesh_decode((uint8_t *)(uintptr_t)(size_t)-4096, 8192, buf, 10, scr) == 0,
          "edge dst range wrap");
    CHECK(lzmesh_decode(dst, 10, (const uint8_t *)(uintptr_t)(size_t)-4096, 8192, scr) == 0,
          "edge src range wrap");
    CHECK(lzmesh_decode(NULL, 10, buf, 10, scr) == 0, "edge NULL dst overlap-side");
    CHECK(lzmesh_decode(dst, 10, buf, 0, scr) == 0, "edge src_size 0 with scratch");
    CHECK(lzmesh_decode(dst, 10, NULL, 10, scr) == 0, "edge NULL src");
    CHECK(lzmesh_decode(dst, (size_t)0x80000000u, buf, 10, NULL) == 0, "edge cap>DS_MAX");
    CHECK(lzmesh_decode(dst, 10, buf, (size_t)0x80000000u, NULL) == 0, "edge size>DS_MAX");
    CHECK(lzmesh_decoded_size(buf, (size_t)0x80000000u) == 0, "edge walker size>DS_MAX");
    CHECK(lzmesh_decode_strict(scr, 65536, buf, 10, scr, 65536) == 0,
          "edge strict dst==scratch overlap");
    free(scr);
}

struct pin { const char *file; size_t want; };
static const struct pin PINS[] = {
	{ "a0175-c0000-hdr-ds0.bin", 0 },
	{ "a0178-c0003-hdr-bo0.bin", 0 },
	{ "a0184-c0009-anycomp-tok0.bin", 0 },
	{ "a0196-c0022-anycomp-scratchceil.bin", 0 },
	{ "a0200-c0026-huf-tok0.bin", 0 },
	{ "a0213-c0039-huf-scratchceil.bin", 0 },
	{ "a0222-c0048-lane-ib0.bin", 0 },
	{ "a0225-c0051-noend-st-t1-wmin-f1-e01.bin.bin", 0 },
	{ "a0226-c0052-trail-st-t1-wmin-f1-e01.bin.bin", 480 },
	{ "a0367-c0004-b1v3-bo10-C7.bin", 0 },
	{ "a0368-c0005-b1v3-bo10-lvalFF.bin", 0 },
	{ "a0379-c0017-mcesc-st-t3-wmax-f-0.bin", 0 },
	{ "a0381-c0019-mcesc-st-t3-wmax-f-6.bin", 0 },
	{ "a0383-c0021-mcesc-st-t3-wmax-f-11.bin", 0 },
	{ "a0391-c0000-c13v4-EF.bin", 0 },
	{ "a0432-z-b1-litmode2.bin", 0 },
	{ "a0450-z-b1-cnt3.bin", 0 },
	{ "a0451-z-b1-tokmode.bin", 0 },
	{ "a0452-z-rawdsmax.bin", 0 },
	{ "c0003-hand-capleg.bin", 11992 },
	{ "s0159-c0000-hand-base.bin", 12001 },
	{ "s0160-c0001-hand-grpc16.bin", 0 },
	{ "s0164-c0005-hand-margin-lane1.bin", 12001 },
	{ "s0170-c0011-hand-margin-lane1-big.bin", 12001 },
	{ "s0173-c0000-hand2-matchesc.bin", 0 },
	{ "s0174-c0001-hand2-matchesc1.bin", 0 },
	{ "a0231-c0002-b1-bo10.bin", 0 },
	{ "a0287-c0079-lanetrunc8-v-sa16-n100-.bin", 0 },
	{ "a0324-c16385-scatter-sa64-16385-e05.bin", 16385 },
	{ "a0361-c65538-scatter-sa16-65538-e09.bin", 65538 },
	{ "a0398-c0007-grpc16-len10-v-sa16-n1000-e05.bin", 0 },
	{ "a0438-c0015-cbump-v-sa4-n1000-e01.-60000.bin", 0 },
	{ "s0021-f00752.bin", 0 },
	{ "s0058-f03639.bin", 0 },
	{ "s0095-f07132.bin", 0 },
	{ "s0132-f08818.bin", 0 },
	{ "s0171-c0012-countbump-lit60000.bin", 0 },
	{ "s0000-st-t1-wmin-f1-e01.bin", 480 },
	{ "s0001-st-t1-wmin-f7-e05.bin", 480 },
	{ "s0002-st-t2-wmin-f1-e05.bin", 5000 },
	{ "s0003-st-t2-wmin-f4096-e09.bin", 5000 },
	{ "s0004-st-t3-wmax-f64k-e05.bin", 610000 },
	{ "s0005-st-t3-wmin-f1-e01.bin", 610000 },
	{ "s0006-st-t3-wmin-fseg-e05.bin", 610000 },
	{ "s0007-st-t4-wmin-f1000-e09.bin", 200000 }
};

static uint8_t *load_corpus(const char *name, size_t *out_n) {
    static const char *roots[] = {
        "fuzz/corpus/", "port/fuzz/corpus/", "../fuzz/corpus/",
        "tests/unit/../../fuzz/corpus/", "port/tests/unit/../../fuzz/corpus/"
    };
    char path[512];
    for (size_t r = 0; r < sizeof(roots) / sizeof(roots[0]); r++) {
        snprintf(path, sizeof(path), "%s%s", roots[r], name);
        FILE *f = fopen(path, "rb");
        if (!f) continue;
        fseek(f, 0, SEEK_END);
        long n = ftell(f);
        fseek(f, 0, SEEK_SET);
        uint8_t *b = (uint8_t *)malloc(n ? (size_t)n : 1);
        if (!b) { fclose(f); return NULL; }
        if (n > 0 && fread(b, 1, (size_t)n, f) != (size_t)n) { /* short read: size is file size */ }
        fclose(f);
        *out_n = (size_t)n;
        return b;
    }
    return NULL;
}

static void test_corpus_pins(void) {
    uint8_t *dst = (uint8_t *)malloc((size_t)1 << 20);
    CHECK(dst != NULL, "pin dst alloc");
    if (!dst) return;
    for (size_t i = 0; i < sizeof(PINS) / sizeof(PINS[0]); i++) {
        size_t n = 0;
        uint8_t *b = load_corpus(PINS[i].file, &n);
        if (!b) {
            t_fail("pin-load", PINS[i].file);
            continue;
        }
        size_t r = lzmesh_decode(dst, (size_t)1 << 20, b, n, NULL);
        if (r == PINS[i].want) t_pass("pin");
        else {
            char d_[256];
            snprintf(d_, sizeof d_, "%s got=%zu want=%zu", PINS[i].file, r, PINS[i].want);
            t_fail("pin", d_);
        }
        free(b);
    }
    free(dst);
}

int main(void) {
    g_dst = (uint8_t *)malloc((size_t)1 << 20);
    if (!g_dst) { printf("FAIL  alloc\n"); return 1; }
    test_hand();
    test_api_edges();
    test_corpus_pins();
    free(g_dst);
    printf("archcov_dec: %d pass %d fail\n", g_pass, g_fail);
    return g_fail ? 1 : 0;
}
