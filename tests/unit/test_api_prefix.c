/* SPDX-License-Identifier: 0BSD */
/*
 * test_api_prefix.c — header migration prefix (B4): with
 * LZMESH_API_PREFIX defined, every public symbol renames through
 * lzmesh.h. White-box like the other src-including tests: both
 * library bodies are included in this TU under the prefix, so
 * the ak_* definitions must satisfy the ak_* declarations (a
 * missed rename in the header breaks the link, not just a pin).
 * Exercises each renamed symbol once. Exit 0 iff zero FAILs.
 */
#define LZMESH_API_PREFIX ak_
#include "../../src/lzmesh_enc.c"
#include "../../src/lzmesh_dec.c"
#include "test_harness.h"

static int rt_one(int level, const uint8_t *src, size_t n)
{
    size_t cap = n + n / 8u + 65536u;
    uint8_t *enc = (uint8_t *)malloc(cap);
    uint8_t *dec = (uint8_t *)malloc(n ? n : 1);
    size_t e, d;
    int ok;
    if (!enc || !dec) { free(enc); free(dec); return 0; }
    e = ak_lzmesh_encode(enc, cap, src, n, NULL, level);
    d = e ? ak_lzmesh_decode(dec, n, enc, e, NULL) : 0;
    ok = e > 0 && d == n && !memcmp(dec, src, n) &&
         ak_lzmesh_decoded_size(enc, e) == n;
    free(enc); free(dec);
    return ok;
}

int main(void)
{
    static const int LV[4] = { 0xE00, 0xE01, 0xE05, 0xE09 };
    const char *msg = "prefixed ak_ symbols roundtrip check 0123456789";
    size_t n = strlen(msg);
    uint8_t src[4096], enc[8192], dec[8192], enc2[8192];
    size_t i, e, dn, q, w;
    uint8_t *sc;
    for (i = 0; i < sizeof(src); i++)
        src[i] = (uint8_t)("the quick brown fox "[i % 20u]);

    for (i = 0; i < 4; i++) {
        if (rt_one(LV[i], (const uint8_t *)msg, n))
            t_pass("prefix roundtrip msg");
        else
            t_fail("prefix roundtrip msg", "level mismatch");
        if (rt_one(LV[i], src, sizeof(src)))
            t_pass("prefix roundtrip text4k");
        else
            t_fail("prefix roundtrip text4k", "level mismatch");
    }
    if (ak_lzmesh_encode_scratch_size(0xE05) > 0 &&
        ak_lzmesh_encode_scratch_size(5) == 0 &&
        ak_lzmesh_decode_scratch_size() == 65536)
        t_pass("prefix scratch queries");
    else
        t_fail("prefix scratch queries", "compat/decode size wrong");

    q = ak_lzmesh_encode_scratch_size_ex(n, 0xE05, 0);
    e = ak_lzmesh_encode(enc, sizeof(enc), (const uint8_t *)msg, n,
                         NULL, 0xE05);
    sc = (uint8_t *)malloc(q ? q : 1);
    w = (sc && e) ? ak_lzmesh_encode_ex(enc2, sizeof(enc2),
                                        (const uint8_t *)msg, n, 0xE05,
                                        sc, q, 3) : 0;
    if (q > 0 && e && w == e && !memcmp(enc2, enc, e))
        t_pass("prefix encode_ex ident");
    else
        t_fail("prefix encode_ex ident", "ex mismatch");
    memset(enc2, 0, sizeof(enc2));
    w = (sc && e) ? ak_lzmesh_encode_strict(enc2, sizeof(enc2),
                                            (const uint8_t *)msg, n,
                                            0xE05, sc, q, 0) : 0;
    if (w == e && !memcmp(enc2, enc, e))
        t_pass("prefix encode_strict ident");
    else
        t_fail("prefix encode_strict ident", "strict mismatch");
    if (sc && e) {
        size_t dq = ak_lzmesh_decode_scratch_size();
        uint8_t *dsc = (uint8_t *)malloc(dq);
        dn = dsc ? ak_lzmesh_decode_strict(dec, sizeof(dec), enc, e,
                                           dsc, dq) : 0;
        if (dn == n && !memcmp(dec, msg, n))
            t_pass("prefix decode_strict");
        else
            t_fail("prefix decode_strict", "mismatch");
        free(dsc);
    } else {
        t_fail("prefix decode_strict", "setup");
    }
    free(sc);

    /* streaming symbols under the prefix */
    {
        size_t csz = ak_lzmesh_stream_encode_ctx_size(0xE05, 262144u, 0);
        uint8_t *ctxb = (uint8_t *)malloc(csz ? csz : 1);
        ak_lzmesh_stream_ctx_t *ctx =
            (ak_lzmesh_stream_ctx_t *)ctxb;
        size_t olen = 0, off = 0, cons = 0, fw;
        int ok = csz > 0 && ctxb &&
                 ak_lzmesh_stream_encode_init(ctx, csz, 0xE05,
                                              262144u, 0) == 1;
        while (ok && off < sizeof(src)) {
            size_t w2 = ak_lzmesh_stream_encode_update(
                ctx, enc + olen, sizeof(enc) - olen, src + off,
                sizeof(src) - off, &cons);
            if (w2 == (size_t)-1 || w2 + cons == 0) { ok = 0; break; }
            olen += w2; off += cons;
        }
        while (ok && !ak_lzmesh_stream_encode_done(ctx)) {
            fw = ak_lzmesh_stream_encode_finish(ctx, enc + olen,
                                                sizeof(enc) - olen);
            if (fw == (size_t)-1 || fw == 0) { ok = 0; break; }
            olen += fw;
        }
        dn = (ok && olen)
             ? ak_lzmesh_decode(dec, sizeof(dec), enc, olen, NULL) : 0;
        if (ok && dn == sizeof(src) && !memcmp(dec, src, sizeof(src)) &&
            ak_lzmesh_stream_encode_error(ctx) == 0 &&
            ak_lzmesh_stream_encode_pending(ctx) == 0)
            t_pass("prefix stream roundtrip");
        else
            t_fail("prefix stream roundtrip", "mismatch");
        free(ctxb);
    }
    printf("---\napi-prefix: pass=%d fail=%d\n", g_pass, g_fail);
    return g_fail ? 1 : 0;
}
