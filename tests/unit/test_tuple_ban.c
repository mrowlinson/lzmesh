/* SPDX-License-Identifier: 0BSD */
/*
 * test_tuple_ban.c — parity2 B2 pin: the encoder never emits the 3
 * ours-only COMP footer mode tuples (lit,tok,len,dist) 0002, 0100,
 * 2201 (absent from all 3992 Apple streams in the holdout2 inventory;
 * suppression is default-on in lzmesh_enc.c, compile-time macro
 * LZMESH_BAN_OURS_ONLY_TUPLES). Walks the public-API encoded stream
 * framing block by block over assorted shapes x levels, asserts no
 * banned tuple appears in any COMP footer, and roundtrips exactly.
 * Exit 0 iff zero FAILs.
 *
 * detectors 3a positive control: the mixed-segments shape below
 * (seed 21) EMITS tuple 0100 at e01/e05/e09 when built with
 * -DLZMESH_BAN_OURS_ONLY_TUPLES=0, so this file fails against a
 * ban-off library (verified) — the pin cannot pass vacuously if
 * the suppression regresses. The original six shapes emit no
 * banned tuple even with the ban off (verified, detectors lane).
 *
 * Population restriction (opus r6 scoping, parent-verified): this
 * scanner covers CORE-LEG shapes only (all shapes here are large).
 * The trivial leg bypasses the suppressor by construction and
 * Apple itself emits tuple 0100 there (modes word 8, e.g. the
 * 26-byte Apple-identical EXP_X1_A20_B12 stream pinned in
 * test_m25_shaper12.c; 0100 trivial-leg ban was reverted on that
 * evidence). Core-leg and trivial-leg 0100 share the identical
 * modes word, so streams are indistinguishable by the word alone;
 * do not feed trivial-leg outputs to this scanner.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "lzmesh.h"
#include "test_harness.h"

static const int LEVELS[] = { 0xE00, 0xE01, 0xE05, 0xE09 };

static int banned_tuple(unsigned modes) {
    unsigned l = modes & 7u, t = (modes >> 3) & 7u;
    unsigned n = (modes >> 6) & 7u, d = (modes >> 9) & 7u;
    return (l == 0u && t == 0u && n == 0u && d == 2u)
        || (l == 0u && t == 1u && n == 0u && d == 0u)
        || (l == 2u && t == 2u && n == 0u && d == 1u);
}

/* Returns number of banned blocks, or -1 on framing walk failure. */
static int scan_tuples(const uint8_t *enc, size_t w) {
    size_t pos = 0;
    int bad = 0;
    while (pos < w) {
        uint8_t tag = enc[pos];
        if (tag == 0xffu) {
            pos++;
            break;
        }
        if (tag == 0x00u) { /* RAW: tag + u32 ds + payload */
            uint32_t ds;
            if (pos + 5u > w)
                return -1;
            ds = (uint32_t)enc[pos + 1u] | ((uint32_t)enc[pos + 2u] << 8)
               | ((uint32_t)enc[pos + 3u] << 16)
               | ((uint32_t)enc[pos + 4u] << 24);
            pos += 5u + (size_t)ds;
        } else if (tag == 0x01u) { /* COMP: tag + u32 ds + u16 bo/fo */
            uint32_t fo;
            unsigned modes;
            if (pos + 9u > w)
                return -1;
            fo = (uint32_t)enc[pos + 7u] | ((uint32_t)enc[pos + 8u] << 8);
            if (pos + (size_t)fo + 10u > w)
                return -1;
            modes = (unsigned)enc[pos + fo]
                  | ((unsigned)enc[pos + fo + 1u] << 8);
            if (banned_tuple(modes))
                bad++;
            pos += (size_t)fo + 10u;
        } else {
            return -1;
        }
    }
    return (pos == w) ? bad : -1;
}

static void shape_one(const uint8_t *src, size_t n, const char *tag) {
    char name[160], detail[192];
    size_t cap = n + n / 8u + 4096u;
    uint8_t *enc = malloc(cap);
    uint8_t *dec = malloc(n ? n : 1);
    int li;
    if (!enc || !dec) {
        t_fail("tupleban oom", tag);
        free(enc);
        free(dec);
        return;
    }
    for (li = 0; li < 4; li++) {
        size_t w = lzmesh_encode(enc, cap, src, n, NULL, LEVELS[li]);
        int bad;
        snprintf(name, sizeof name, "tupleban L%x %s n=%lu",
                 LEVELS[li], tag, (unsigned long)n);
        if (w == 0u) {
            t_fail(name, "encode returned 0");
            continue;
        }
        bad = scan_tuples(enc, w);
        if (bad != 0) {
            snprintf(detail, sizeof detail,
                     "banned-tuples=%d w=%lu", bad, (unsigned long)w);
            t_fail(name, detail);
            continue;
        }
        if (lzmesh_decoded_size(enc, w) != n
            || lzmesh_decode(dec, n, enc, w, NULL) != n
            || memcmp(dec, src, n) != 0) {
            t_fail(name, "roundtrip mismatch");
            continue;
        }
        t_pass(name);
    }
    free(enc);
    free(dec);
}

/* splitmix64 step (detectors 3a shape generator; own state, pinned). */
static uint64_t tb_rnd(uint64_t *st) {
    uint64_t z = (*st += 0x9E3779B97F4A7C15ull);
    z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ull;
    z = (z ^ (z >> 27)) * 0x94D049BB133111EBull;
    return z ^ (z >> 31);
}

int main(void) {
    static const char words[] =
        "the quick brown fox jumps over the lazy dog; "
        "pack my box with five dozen liquor jugs. ";
    uint8_t *buf;
    size_t n, i;
    uint32_t s = 0x12345678u;

    /* zeros */
    n = 1u << 20;
    buf = calloc(n, 1);
    shape_one(buf, n, "zeros1m");
    free(buf);

    /* periodic small period */
    n = 1u << 20;
    buf = malloc(n);
    for (i = 0; i < n; i++)
        buf[i] = (uint8_t)("abcde"[i % 5u]);
    shape_one(buf, n, "period5-1m");
    free(buf);

    /* text-like word soup */
    n = 1u << 20;
    buf = malloc(n);
    for (i = 0; i < n; i++)
        buf[i] = (uint8_t)words[i % (sizeof words - 1)];
    shape_one(buf, n, "words1m");
    free(buf);

    /* pseudorandom */
    n = 1u << 20;
    buf = malloc(n);
    for (i = 0; i < n; i++) {
        s ^= s << 13; s ^= s >> 17; s ^= s << 5;
        buf[i] = (uint8_t)(s >> 24);
    }
    shape_one(buf, n, "rand1m");
    free(buf);

    /* ramp + runs (dist-HUF friendly) */
    n = 1u << 20;
    buf = malloc(n);
    for (i = 0; i < n; i++)
        buf[i] = (uint8_t)((i / 977u) ^ (i & 0xffu));
    shape_one(buf, n, "ramp1m");
    free(buf);

    /* two-token shapes at block boundaries */
    n = 300000u;
    buf = malloc(n);
    for (i = 0; i < n; i++)
        buf[i] = (uint8_t)((i % 2u) ? 0x41u : 0x42u);
    shape_one(buf, n, "ab300k");
    free(buf);

    /* detectors 3a: mixed-segments shape (standalone generator;
     * emits 0100 at e01/e05/e09 with the ban off — see header). */
    {
        uint64_t rs = 0xB5297A4Dull + 21ull * 7919ull + (1u << 20);
        size_t off = 0;
        n = 1u << 20;
        buf = malloc(n);
        if (!buf) {
            t_fail("tupleban oom", "mixedseg");
        } else {
            while (off < n) {
                size_t seg, j;
                unsigned kind;
                uint64_t z;
                seg = 4096u + (unsigned)(tb_rnd(&rs) % 262144u);
                if (seg > n - off)
                    seg = n - off;
                kind = (unsigned)(tb_rnd(&rs) % 4u);
                if (kind == 0u) {
                    memset(buf + off, 0, seg);
                } else if (kind == 1u) {
                    for (j = 0; j < seg; j++)
                        buf[off + j] = (uint8_t)(tb_rnd(&rs) >> 56);
                } else if (kind == 2u) {
                    static const char w2[] =
                        "lzmesh encode decode buffer window the quick "
                        "brown fox. ";
                    for (j = 0; j < seg; j++)
                        buf[off + j] =
                            (uint8_t)w2[j % (sizeof w2 - 1)];
                } else {
                    z = tb_rnd(&rs);
                    memset(buf + off, (int)(z & 0xffu), seg);
                }
                off += seg;
            }
            shape_one(buf, n, "mixedseg1m-s21");
            free(buf);
        }
    }

    printf("---\ntupleban: pass=%d fail=%d xfail=%d\n",
           g_pass, g_fail, g_xfail);
    return g_fail ? 1 : 0;
}
