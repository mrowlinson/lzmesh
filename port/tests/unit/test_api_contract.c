/* SPDX-License-Identifier: 0BSD */
/* test_api_contract.c — public API contract checks.
 *
 * Moved from tests/test_api_contract.c (cctests T3 consolidation;
 * port suite is now the single C gate) and converted to the shared
 * test_harness.h dialect. Written from scratch from
 * port/include/lzmesh.h prose only. Exits nonzero on any FAIL.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "lzmesh.h"
#include "test_harness.h"

/* CHECK(cond, fmt, ...) -> harness t_pass/t_fail under __func__. */
#define CHECK(cond, ...) do { \
    if (cond) { t_pass(__func__); } \
    else { char d_[256]; snprintf(d_, sizeof d_, __VA_ARGS__); \
           t_fail(__func__, d_); } \
} while (0)

static const uint8_t hello[] = "hello lzmesh api contract";
static const int full_levels[] = { 0xE00, 0xE01, 0xE05, 0xE09 };
static const int bare_levels[] = { 0, 1, 5, 9 };
static const int bad_levels[] = { 0xE02, 0xE0A, 0xFFFF, -1, 0x100 };

static void t_scratch_sizes(void) {
    CHECK(lzmesh_decode_scratch_size() > 0, "decode_scratch==0");
    for (size_t i = 0; i < sizeof full_levels / sizeof full_levels[0]; i++)
        CHECK(lzmesh_encode_scratch_size(full_levels[i]) > 0,
              "enc_scratch(0x%X)==0", (unsigned)full_levels[i]);
    for (size_t i = 0; i < sizeof bare_levels / sizeof bare_levels[0]; i++)
        CHECK(lzmesh_encode_scratch_size(bare_levels[i]) == 0,
              "enc_scratch(bare %d)!=0", bare_levels[i]);
    for (size_t i = 0; i < sizeof bad_levels / sizeof bad_levels[0]; i++)
        CHECK(lzmesh_encode_scratch_size(bad_levels[i]) == 0,
              "enc_scratch(0x%X)!=0", (unsigned)bad_levels[i]);
}

static void t_encode_rejects(void) {
    uint8_t dst[1024];
    for (size_t i = 0; i < sizeof bad_levels / sizeof bad_levels[0]; i++) {
        size_t n = lzmesh_encode(dst, sizeof dst, hello, sizeof hello - 1,
                                 NULL, bad_levels[i]);
        CHECK(n == 0, "enc level 0x%X returned %zu", (unsigned)bad_levels[i], n);
    }
    for (size_t i = 0; i < sizeof bare_levels / sizeof bare_levels[0]; i++) {
        size_t n = lzmesh_encode(dst, sizeof dst, hello, sizeof hello - 1,
                                 NULL, bare_levels[i]);
        CHECK(n == 0, "enc bare %d returned %zu", bare_levels[i], n);
    }
    /* undersized destination cannot hold framing -> 0, no crash */
    CHECK(lzmesh_encode(dst, 1, hello, sizeof hello - 1, NULL, 0xE00) == 0,
          "enc tiny-dst nonzero");
}

static void t_framing_walker(void) {
    uint8_t scratchpad[64];
    uint8_t one_ff = 0xFF;
    uint8_t junk[4] = { 0x01, 0x02, 0x03, 0x04 };
    /* empty input: no blocks, no end marker -> 0 */
    CHECK(lzmesh_decoded_size(scratchpad, 0) == 0, "dsz(len0)!=0");
    /* lone end marker / garbage: invalid framing -> 0, decode -> 0 */
    CHECK(lzmesh_decoded_size(&one_ff, 1) == 0, "dsz(1xFF)!=0");
    CHECK(lzmesh_decode(scratchpad, sizeof scratchpad, &one_ff, 1, NULL) == 0,
          "dec(1xFF)!=0");
    CHECK(lzmesh_decoded_size(junk, sizeof junk) == 0, "dsz(junk)!=0");
    CHECK(lzmesh_decode(scratchpad, sizeof scratchpad, junk, sizeof junk, NULL) == 0,
          "dec(junk)!=0");
}

static void t_empty_roundtrip(void) {
    uint8_t enc[64], dec[64];
    uint8_t one = 0;
    for (size_t i = 0; i < sizeof full_levels / sizeof full_levels[0]; i++) {
        int lv = full_levels[i];
        size_t n = lzmesh_encode(enc, sizeof enc, &one, 0, NULL, lv);
        CHECK(n > 0 && n < sizeof enc, "enc empty lv=0x%X n=%zu", (unsigned)lv, n);
        if (!n) continue;
        CHECK(lzmesh_decoded_size(enc, n) == 0, "dsz(empty,0x%X)!=0", (unsigned)lv);
        CHECK(lzmesh_decode(dec, sizeof dec, enc, n, NULL) == 0,
              "dec(empty,0x%X)!=0", (unsigned)lv);
    }
}

/* S4 (1.0.6): exact-size query + encode_ex paths. All paths must
 * produce byte-identical output to the NULL-scratch legacy call. */
static void fill_pattern(uint8_t *p, size_t n, uint32_t seed) {
    uint32_t s = seed ? seed : 1u;
    for (size_t i = 0; i < n; i++) {
        s ^= s << 13; s ^= s >> 17; s ^= s << 5;
        p[i] = (uint8_t)(((i / 4096u) & 3u) ? (s >> 24) : (uint8_t)('a' + (i % 23u)));
    }
}

static void t_scratch_ex(void) {
    static const size_t ns[] = { 0u, 1u, 4096u, 1048576u };
    for (size_t i = 0; i < sizeof full_levels / sizeof full_levels[0]; i++) {
        int lv = full_levels[i];
        for (size_t k = 0; k < sizeof ns / sizeof ns[0]; k++)
            CHECK(lzmesh_encode_scratch_size_ex(ns[k], lv, 0) > 0,
                  "scratch_ex(0x%X,n=%zu)==0", (unsigned)lv, ns[k]);
        /* monotone in the affine region (>=4MiB); below that the
         * e01 h6-gate transient (<=2MiB only) makes the exact bound
         * stepwise, so no monotonicity is promised there. */
        size_t q1 = lzmesh_encode_scratch_size_ex(4194304u, lv, 0);
        size_t q2 = lzmesh_encode_scratch_size_ex(16777216u, lv, 0);
        CHECK(q2 >= q1, "scratch_ex not monotone lv=0x%X", (unsigned)lv);
    }
    for (size_t i = 0; i < sizeof bad_levels / sizeof bad_levels[0]; i++)
        CHECK(lzmesh_encode_scratch_size_ex(4096u, bad_levels[i], 0) == 0,
              "scratch_ex(bad 0x%X)!=0", (unsigned)bad_levels[i]);
    for (size_t i = 0; i < sizeof bare_levels / sizeof bare_levels[0]; i++)
        CHECK(lzmesh_encode_scratch_size_ex(4096u, bare_levels[i], 0) == 0,
              "scratch_ex(bare %d)!=0", bare_levels[i]);
    /* worker cap never shrinks the bound at chunked sizes */
    for (size_t i = 0; i < sizeof full_levels / sizeof full_levels[0]; i++) {
        int lv = full_levels[i];
        size_t qw1 = lzmesh_encode_scratch_size_ex(16777216u, lv, 1);
        size_t qw8 = lzmesh_encode_scratch_size_ex(16777216u, lv, 8);
        CHECK(qw8 >= qw1, "scratch_ex workers lv=0x%X qw8<qw1", (unsigned)lv);
    }
}

static void t_encode_ex_paths(void) {
    enum { N = 200001 };
    uint8_t *src = (uint8_t *)malloc(N);
    size_t dcap = (size_t)N + N / 8u + 65536u;
    uint8_t *ref = (uint8_t *)malloc(dcap);
    uint8_t *got = (uint8_t *)malloc(dcap);
    CHECK(src && ref && got, "alloc");
    if (!src || !ref || !got) { free(src); free(ref); free(got); return; }
    fill_pattern(src, N, 0xC0FFEEu);
    for (size_t li = 0; li < sizeof full_levels / sizeof full_levels[0]; li++) {
        int lv = full_levels[li];
        size_t rn = lzmesh_encode(ref, dcap, src, N, NULL, lv);
        CHECK(rn > 0, "ref enc lv=0x%X", (unsigned)lv);
        if (!rn) continue;
        size_t q = lzmesh_encode_scratch_size_ex(N, lv, 0);
        CHECK(q > 0, "q lv=0x%X", (unsigned)lv);
        uint8_t *sc = (uint8_t *)malloc(q ? q : 1u);
        CHECK(sc != NULL, "scratch alloc");
        if (!sc) continue;
        /* NULL scratch, exact scratch (poisoned), undersized scratch */
        size_t gn = lzmesh_encode_ex(got, dcap, src, N, lv, NULL, 0, 0);
        CHECK(gn == rn && !memcmp(got, ref, rn), "ex null lv=0x%X", (unsigned)lv);
        memset(sc, 0xA5, q);
        gn = lzmesh_encode_ex(got, dcap, src, N, lv, sc, q, 0);
        CHECK(gn == rn && !memcmp(got, ref, rn), "ex exact lv=0x%X", (unsigned)lv);
        gn = lzmesh_encode_ex(got, dcap, src, N, lv, sc, q / 2u, 0);
        CHECK(gn == rn && !memcmp(got, ref, rn), "ex under lv=0x%X", (unsigned)lv);
        /* legacy call with compat scratch buffer: same bytes */
        size_t oc = lzmesh_encode_scratch_size(lv);
        uint8_t *osc = (uint8_t *)malloc(oc ? oc : 1u);
        CHECK(osc != NULL, "old scratch alloc");
        if (osc) {
            memset(osc, 0xA5, oc);
            gn = lzmesh_encode(got, dcap, src, N, osc, lv);
            CHECK(gn == rn && !memcmp(got, ref, rn), "old scratch lv=0x%X", (unsigned)lv);
            free(osc);
        }
        free(sc);
    }
    /* bad level rejects even with an exact-size scratch */
    {
        uint8_t one = 0;
        uint8_t buf[64];
        CHECK(lzmesh_encode_ex(buf, sizeof buf, &one, 1, 0xE02, NULL, 0, 0) == 0,
              "ex bad level nonzero");
        CHECK(lzmesh_encode_ex(buf, sizeof buf, &one, 0, 0xE05, NULL, 0, 0) == 1,
              "ex empty != 1");
    }
    free(src); free(ref); free(got);
}

static void t_encode_ex_workers(void) {
    const size_t n = 9000001u; /* above the 8MiB MT threshold */
    size_t dcap = n + n / 8u + 65536u;
    uint8_t *src = (uint8_t *)malloc(n);
    uint8_t *ref = (uint8_t *)malloc(dcap);
    uint8_t *got = (uint8_t *)malloc(dcap);
    CHECK(src && ref && got, "alloc workers");
    if (!src || !ref || !got) { free(src); free(ref); free(got); return; }
    fill_pattern(src, n, 0xBEEF1234u);
    static const int lvs[] = { 0xE01, 0xE05 };
    static const unsigned ws[] = { 0u, 1u, 2u, 8u };
    for (size_t li = 0; li < sizeof lvs / sizeof lvs[0]; li++) {
        int lv = lvs[li];
        size_t rn = lzmesh_encode(ref, dcap, src, n, NULL, lv);
        CHECK(rn > 0, "workers ref lv=0x%X", (unsigned)lv);
        if (!rn) continue;
        for (size_t wi = 0; wi < sizeof ws / sizeof ws[0]; wi++) {
            unsigned w = ws[wi];
            size_t q = lzmesh_encode_scratch_size_ex(n, lv, w);
            uint8_t *sc = (uint8_t *)malloc(q ? q : 1u);
            CHECK(sc != NULL, "workers scratch alloc");
            if (!sc) continue;
            size_t gn = lzmesh_encode_ex(got, dcap, src, n, lv, sc, q, w);
            CHECK(gn == rn && !memcmp(got, ref, rn),
                  "workers lv=0x%X w=%u", (unsigned)lv, w);
            free(sc);
        }
    }
    free(src); free(ref); free(got);
}

static void t_decode_scratch(void) {
    enum { N = 200001 };
    uint8_t *src = (uint8_t *)malloc(N);
    size_t dcap = (size_t)N + N / 8u + 65536u;
    uint8_t *enc = (uint8_t *)malloc(dcap);
    uint8_t *dec = (uint8_t *)malloc(N);
    uint8_t *sc = (uint8_t *)malloc(lzmesh_decode_scratch_size());
    CHECK(src && enc && dec && sc, "alloc dec");
    if (!src || !enc || !dec || !sc) {
        free(src); free(enc); free(dec); free(sc); return;
    }
    fill_pattern(src, N, 0xDEC0DEu);
    size_t en = lzmesh_encode_ex(enc, dcap, src, N, 0xE05, NULL, 0, 0);
    CHECK(en > 0, "dec enc");
    if (en) {
        size_t dn = lzmesh_decode(dec, N, enc, en, NULL);
        CHECK(dn == (size_t)N && !memcmp(dec, src, N), "dec null roundtrip");
        memset(sc, 0xA5, lzmesh_decode_scratch_size());
        memset(dec, 0, N);
        dn = lzmesh_decode(dec, N, enc, en, sc);
        CHECK(dn == (size_t)N && !memcmp(dec, src, N), "dec scratch roundtrip");
        /* poisoned undersized-ish compat buffer reuse: second decode */
        dn = lzmesh_decode(dec, N, enc, en, sc);
        CHECK(dn == (size_t)N && !memcmp(dec, src, N), "dec scratch reuse");
    }
    free(src); free(enc); free(dec); free(sc);
}

/* CCFIX2: caller scratch REUSE across encodes (the perfRAM10 S4
 * heap-overflow repro). The h3_split TLS memo caches buffers that
 * may be carved from the caller workspace; retaining them across
 * a re-activated (same-address, new-generation) workspace made
 * the publish-path free insert still-live blocks into the new
 * free list (MT crash / whole-stream byte drift). Every reuse
 * below must stay byte-identical to the NULL-scratch reference
 * and roundtrip. Covers compat scratch x3 (MT chunked 16MiB),
 * exact ex scratch x2, and undersized ex scratch (ignored). */
static void t_scratch_reuse_mt(void) {
    const size_t n = 16777216u; /* 16MiB: MT chunked path */
    size_t dcap = n + n / 8u + 65536u;
    uint8_t *src = (uint8_t *)malloc(n);
    uint8_t *src2 = (uint8_t *)malloc(n);
    uint8_t *ref = (uint8_t *)malloc(dcap);
    uint8_t *got = (uint8_t *)malloc(dcap);
    uint8_t *dec = (uint8_t *)malloc(n);
    CHECK(src && src2 && ref && got && dec, "alloc reuse");
    if (!src || !src2 || !ref || !got || !dec) {
        free(src); free(src2); free(ref); free(got); free(dec); return;
    }
    fill_pattern(src, n, 0xCCF120u);
    fill_pattern(src2, n, 0x5EEDBEEFu);
    static const int lvs[] = { 0xE01, 0xE05 };
    for (size_t li = 0; li < sizeof lvs / sizeof lvs[0]; li++) {
        int lv = lvs[li];
        size_t rn = lzmesh_encode(ref, dcap, src, n, NULL, lv);
        CHECK(rn > 0, "reuse ref lv=0x%X", (unsigned)lv);
        if (!rn) continue;
        /* compat-size scratch buffer reused for 3 MT encodes */
        size_t oc = lzmesh_encode_scratch_size(lv);
        uint8_t *osc = (uint8_t *)malloc(oc ? oc : 1u);
        CHECK(osc != NULL, "reuse compat alloc");
        if (osc) {
            for (int rep = 0; rep < 3; rep++) {
                size_t gn = lzmesh_encode(got, dcap, src, n, osc, lv);
                CHECK(gn == rn && !memcmp(got, ref, rn),
                      "reuse compat lv=0x%X rep=%d", (unsigned)lv, rep);
            }
            /* interleave a different input on the same buffer,
             * then the original must still byte-match */
            size_t an = lzmesh_encode(got, dcap, src2, n, osc, lv);
            CHECK(an > 0, "reuse compat other lv=0x%X", (unsigned)lv);
            size_t gn = lzmesh_encode(got, dcap, src, n, osc, lv);
            CHECK(gn == rn && !memcmp(got, ref, rn),
                  "reuse compat interleave lv=0x%X", (unsigned)lv);
            if (gn) {
                size_t dn = lzmesh_decode(dec, n, got, gn, NULL);
                CHECK(dn == n && !memcmp(dec, src, n),
                      "reuse compat decode lv=0x%X", (unsigned)lv);
            }
            free(osc);
        }
        /* exact ex scratch reused twice (MT) */
        size_t q = lzmesh_encode_scratch_size_ex(n, lv, 0);
        uint8_t *sc = (uint8_t *)malloc(q ? q : 1u);
        CHECK(sc != NULL && q > 0, "reuse ex alloc lv=0x%X", (unsigned)lv);
        if (sc) {
            for (int rep = 0; rep < 2; rep++) {
                size_t gn = lzmesh_encode_ex(got, dcap, src, n, lv,
                                             sc, q, 0);
                CHECK(gn == rn && !memcmp(got, ref, rn),
                      "reuse ex lv=0x%X rep=%d", (unsigned)lv, rep);
            }
            /* undersized ex scratch (compat-size < ex need at
             * 16MiB): ignored wholesale, internal allocation */
            size_t gn = lzmesh_encode_ex(got, dcap, src, n, lv,
                                         sc, oc, 0);
            CHECK(gn == rn && !memcmp(got, ref, rn),
                  "reuse ex-under lv=0x%X", (unsigned)lv);
            free(sc);
        }
    }
    free(src); free(src2); free(ref); free(got); free(dec);
}

int main(void) {
    t_scratch_sizes();
    t_encode_rejects();
    t_framing_walker();
    t_empty_roundtrip();
    t_scratch_ex();
    t_encode_ex_paths();
    t_encode_ex_workers();
    t_decode_scratch();
    t_scratch_reuse_mt();
    printf("api_contract: %d pass %d fail\n", g_pass, g_fail);
    return g_fail ? 1 : 0;
}
