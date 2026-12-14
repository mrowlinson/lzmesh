/* SPDX-License-Identifier: 0BSD */
/* test_dsmax.c — DSMAX items 2/11/12 regression pins.
 *
 * Item2: per-block ds gate boundary (exact 0x7FFFFFFF accepted as
 * prefix, +1/U32MAX rejected untouched), no sum gate in decode,
 * decoded_size u64 sums past 2^32 exact, per-chunk gate in walker.
 * Item11: zero dst_capacity touches neither dst nor scratch on
 * all five buffer entries (Apple parity); adjacent and zero-len
 * scratch ranges accepted; overlapping scratch refused untouched;
 * undersized encode_ex scratch ignored (bytes == legacy).
 * Scratch-size saturation pins live in test_api_contract.
 * Exits nonzero on any FAIL. */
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

static void wr32(uint8_t *p, uint32_t v) { memcpy(p, &v, 4); }
static void wr16(uint8_t *p, uint16_t v) { memcpy(p, &v, 2); }
static size_t put_raw(uint8_t *s, size_t off, uint32_t ds, size_t lb) {
    s[off] = 0x00; wr32(s + off + 1, ds);
    for (size_t i = 0; i < lb; i++) s[off + 5 + i] = (uint8_t)(0x30 + (i & 0x3f));
    return off + 5 + lb;
}
static size_t put_comp9(uint8_t *s, size_t off, uint32_t ds) {
    s[off] = 0x01; wr32(s + off + 1, ds); wr16(s + off + 5, 9); wr16(s + off + 7, 9);
    memset(s + off + 9, 0, 10);
    return off + 19;
}
static int all_byte(const uint8_t *p, size_t n, uint8_t v) {
    for (size_t i = 0; i < n; i++) if (p[i] != v) return 0;
    return 1;
}

static void t_ds_gate(void) {
    uint8_t s[128], dst[128];
    size_t n, r;
    /* ds == DS_MAX exact: prefix accepted (cap-stop), bytes correct */
    n = put_raw(s, 0, 0x7FFFFFFFu, 64); s[n++] = 0xFF;
    memset(dst, 0xA5, sizeof dst);
    r = lzmesh_decode(dst, 64, s, n, NULL);
    CHECK(r == 64 && !memcmp(dst, s + 5, 64), "dsMAX prefix r=%zu", r);
    /* ds == DS_MAX+1 and U32MAX: reject 0, dst untouched */
    for (int k = 0; k < 2; k++) {
        uint32_t ds = k == 0 ? 0x80000000u : 0xFFFFFFFFu;
        n = put_raw(s, 0, ds, 64); s[n++] = 0xFF;
        memset(dst, 0xA5, sizeof dst);
        r = lzmesh_decode(dst, 64, s, n, NULL);
        CHECK(r == 0 && all_byte(dst, sizeof dst, 0xA5),
              "ds>MAX k=%d r=%zu", k, r);
    }
    /* ds == 0 rejects untouched */
    n = put_raw(s, 0, 0, 0); s[n++] = 0xFF;
    memset(dst, 0xA5, sizeof dst);
    r = lzmesh_decode(dst, 64, s, n, NULL);
    CHECK(r == 0 && all_byte(dst, sizeof dst, 0xA5), "ds0 r=%zu", r);
    /* two-chunk sum past DS_MAX: decode cap-stops on first chunk */
    n = put_raw(s, 0, 0x7FFFFFFFu, 64);
    n = put_raw(s, n, 0x7FFFFFFFu, 0); s[n++] = 0xFF;
    memset(dst, 0xA5, sizeof dst);
    r = lzmesh_decode(dst, 64, s, n, NULL);
    CHECK(r == 64 && !memcmp(dst, s + 5, 64), "sum>MAX capstop r=%zu", r);
}

static void t_dsz_sums(void) {
    uint8_t s[128]; size_t n;
    n = put_comp9(s, 0, 0x7FFFFFFFu); s[n++] = 0xFF;
    CHECK(lzmesh_decoded_size(s, n) == (size_t)2147483647ull, "dsz compMAX");
    n = put_comp9(s, 0, 0x7FFFFFFFu); n = put_comp9(s, n, 0x7FFFFFFFu); s[n++] = 0xFF;
    CHECK(lzmesh_decoded_size(s, n) == (size_t)4294967294ull, "dsz 2xMAX");
    n = put_comp9(s, 0, 0x7FFFFFFFu); n = put_comp9(s, n, 0x7FFFFFFFu);
    n = put_comp9(s, n, 18u); s[n++] = 0xFF;
    CHECK(lzmesh_decoded_size(s, n) == (size_t)4294967312ull, "dsz 2^32+16");
    n = put_comp9(s, 0, 0x80000000u); s[n++] = 0xFF;
    CHECK(lzmesh_decoded_size(s, n) == 0, "dsz compMAXp1!=0");
    n = put_raw(s, 0, 0x7FFFFFFFu, 64); s[n++] = 0xFF;
    CHECK(lzmesh_decoded_size(s, n) == 0, "dsz rawMAX trunc!=0");
}

static void t_zero_cap_notouch(void) {
    enum { N = 64 };
    uint8_t src[N], enc[4096];
    size_t en;
    for (int i = 0; i < N; i++) src[i] = (uint8_t)(0x40 + (i & 0x1f));
    en = lzmesh_encode(enc, sizeof enc, src, N, NULL, 0xE05);
    CHECK(en > 0, "zero-cap setup en=%zu", en);
    if (!en) return;
    /* legacy encode: scratch==dst buffer, cap 0 -> ret 0, untouched */
    {
        size_t compat = lzmesh_encode_scratch_size(0xE05);
        uint8_t *b = malloc(compat);
        size_t r;
        memset(b, 0xA5, compat);
        r = lzmesh_encode(b, 0, src, N, b, 0xE05);
        CHECK(r == 0 && all_byte(b, compat, 0xA5), "enc leg cap0 r=%zu", r);
        free(b);
    }
    /* encode_ex exact scratch==dst, cap 0 */
    {
        size_t need = lzmesh_encode_scratch_size_ex(N, 0xE05, 0);
        uint8_t *b = malloc(need);
        size_t r;
        memset(b, 0xA5, need);
        r = lzmesh_encode_ex(b, 0, src, N, 0xE05, b, need, 0);
        CHECK(r == 0 && all_byte(b, need, 0xA5), "enc ex cap0 r=%zu", r);
        /* encode_strict same geometry */
        r = lzmesh_encode_strict(b, 0, src, N, 0xE05, b, need, 0);
        CHECK(r == 0 && all_byte(b, need, 0xA5), "enc strict cap0 r=%zu", r);
        free(b);
    }
    /* legacy decode: scratch==dst, cap 0 */
    {
        size_t dq = lzmesh_decode_scratch_size();
        uint8_t *b = malloc(dq);
        size_t r;
        memset(b, 0xA5, dq);
        r = lzmesh_decode(b, 0, enc, en, b);
        CHECK(r == 0 && all_byte(b, dq, 0xA5), "dec leg cap0 r=%zu", r);
        r = lzmesh_decode_strict(b, 0, enc, en, b, dq);
        CHECK(r == 0 && all_byte(b, dq, 0xA5), "dec strict cap0 r=%zu", r);
        free(b);
    }
    /* separately-owned scratch at cap 0: also untouched + ret 0 */
    {
        uint8_t dst[128], sc[256];
        size_t r;
        memset(dst, 0xA5, sizeof dst); memset(sc, 0x5A, sizeof sc);
        r = lzmesh_decode(dst, 0, enc, en, sc);
        CHECK(r == 0 && all_byte(dst, sizeof dst, 0xA5)
              && all_byte(sc, sizeof sc, 0x5A), "dec cap0 sep r=%zu", r);
        r = lzmesh_encode(dst, 0, src, N, sc, 0xE05);
        CHECK(r == 0 && all_byte(dst, sizeof dst, 0xA5)
              && all_byte(sc, sizeof sc, 0x5A), "enc cap0 sep r=%zu", r);
    }
}

static void t_overlap_pins(void) {
    enum { N = 64 };
    uint8_t *arena = malloc((size_t)16 << 20);
    uint8_t *src = arena, *dst = arena + ((size_t)8 << 20);
    uint8_t ref[4096], got[4096];
    size_t rn, r;
    int i;
    CHECK(arena != NULL, "overlap alloc");
    if (!arena) return;
    for (i = 0; i < N; i++) src[i] = (uint8_t)(0x40 + (i & 0x1f));
    rn = lzmesh_encode(ref, sizeof ref, src, N, NULL, 0xE05);
    CHECK(rn > 0, "overlap setup rn=%zu", rn);
    if (!rn) { free(arena); return; }
    /* adjacent scratch (starts at src end): accepted, bytes == NULL-scratch */
    {
        size_t compat = lzmesh_encode_scratch_size(0xE05);
        memset(got, 0xA5, sizeof got);
        r = lzmesh_encode(got, sizeof got, src, N, src + N, 0xE05);
        CHECK(r == rn && !memcmp(got, ref, rn), "adj scrXsrc enc r=%zu", r);
        (void)compat;
    }
    /* zero-len src with scratch==src: accepted (empty encode ret 1).
       The accepted call may carve its workspace header over the
       scratch bytes, so save/restore the pattern around it. */
    {
        uint8_t one[8], save[N];
        memcpy(save, src, N);
        r = lzmesh_encode(one, sizeof one, src, 0, src, 0xE05);
        CHECK(r == 1 && one[0] == 0xFF, "zero scrXsrc enc r=%zu", r);
        memcpy(src, save, N);
    }
    /* overlapping scratch (==src): refused 0, dst untouched */
    {
        memset(got, 0xA5, sizeof got);
        r = lzmesh_encode(got, sizeof got, src, N, src, 0xE05);
        CHECK(r == 0 && all_byte(got, sizeof got, 0xA5), "ovl scrXsrc enc r=%zu", r);
        memset(got, 0xA5, sizeof got);
        r = lzmesh_decode(got, N, ref, rn, (void *)ref);
        CHECK(r == 0 && all_byte(got, sizeof got, 0xA5), "ovl scrXsrc dec r=%zu", r);
        /* adjacent decode scratch: accepted, correct bytes */
        {
            uint8_t *big = malloc(rn + 70000);
            memcpy(big, ref, rn);
            memset(got, 0xA5, sizeof got);
            r = lzmesh_decode(got, N, big, rn, big + rn);
            CHECK(r == (size_t)N && !memcmp(got, src, N), "adj scrXsrc dec r=%zu", r);
            free(big);
        }
    }
    /* undersized encode_ex scratch==src: ignored wholesale, bytes == ref */
    {
        size_t need = lzmesh_encode_scratch_size_ex(N, 0xE05, 0);
        memset(got, 0xA5, sizeof got);
        r = lzmesh_encode_ex(got, sizeof got, src, N, 0xE05, src, need - 1, 0);
        CHECK(r == rn && !memcmp(got, ref, rn), "exunder scrXsrc r=%zu", r);
    }
    /* NULL dst with cap>0: ret 0, no fault (all entries) */
    CHECK(lzmesh_encode(NULL, 512, src, N, NULL, 0xE05) == 0, "enc nulldst");
    CHECK(lzmesh_decode(NULL, 512, ref, rn, NULL) == 0, "dec nulldst");
    (void)dst;
    free(arena);
}

int main(void) {
    t_ds_gate();
    t_dsz_sums();
    t_zero_cap_notouch();
    t_overlap_pins();
    printf("---\ndsmax: pass=%d fail=%d\n", g_pass, g_fail);
    return g_fail ? 1 : 0;
}
