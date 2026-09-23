/* test_roundtrip.c — root gate: encode/decode roundtrips per level.
 *
 * Written from scratch from port/include/lzmesh.h prose only.
 * Deterministic corpora, no files. Exits nonzero on any FAIL.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "lzmesh.h"

static int fails = 0;
static int passes = 0;

#define CHECK(cond, fmt, ...) do { \
    if (cond) { passes++; } \
    else { fails++; printf("FAIL " fmt "\n", ##__VA_ARGS__); } \
} while (0)

static const int levels[] = { 0xE00, 0xE01, 0xE05, 0xE09 };

#define MAXSRC (32u * 1024u)
#define MAXENC (MAXSRC + 4096u)
static uint8_t g_src[MAXSRC];
static uint8_t g_enc[MAXENC];
static uint8_t g_enc2[MAXENC];
static uint8_t g_dec[MAXSRC];

/* deterministic corpus fill; returns length */
static size_t fill_corpus(int id) {
    size_t len = 0;
    switch (id) {
    case 0: { /* short text */
        static const char s[] = "hello lzmesh roundtrip gate 0123456789";
        len = sizeof s - 1;
        memcpy(g_src, s, len);
        break;
    }
    case 1: /* 256B period */
        len = 256;
        for (size_t i = 0; i < len; i++) g_src[i] = (uint8_t)("ABCD"[i & 3]);
        break;
    case 2: /* 1KB fixed-seed xorshift */
        len = 1024;
        { uint32_t s = 0x12345678u;
          for (size_t i = 0; i < len; i++) {
              s ^= s << 13; s ^= s >> 17; s ^= s << 5;
              g_src[i] = (uint8_t)s;
          } }
        break;
    case 3: /* 4KB period */
        len = 4096;
        for (size_t i = 0; i < len; i++) g_src[i] = (uint8_t)("ABCD"[i & 3]);
        break;
    case 4: /* 32KB textlike */
        len = 32768;
        { static const char w[] = "the quick brown fox jumps over the lazy dog. ";
          size_t wl = sizeof w - 1;
          for (size_t i = 0; i < len; i++) g_src[i] = (uint8_t)w[i % wl];
        }
        break;
    default:
        break;
    }
    return len;
}

static void t_one(int lv, int corpus) {
    size_t len = fill_corpus(corpus);
    char tag[64];
    snprintf(tag, sizeof tag, "lv=0x%X corpus=%d len=%zu", (unsigned)lv, corpus, len);

    size_t n = lzmesh_encode(g_enc, sizeof g_enc, g_src, len, NULL, lv);
    CHECK(n > 0 && n < sizeof g_enc, "%s enc n=%zu", tag, n);
    if (!n) return;

    /* framing walker agrees with source length */
    CHECK(lzmesh_decoded_size(g_enc, n) == len, "%s dsz!=len", tag);

    /* NULL-scratch decode, exact destination */
    size_t m = lzmesh_decode(g_dec, len ? len : 1, g_enc, n, NULL);
    CHECK(m == len, "%s dec m=%zu", tag, m);
    CHECK(len == 0 || memcmp(g_dec, g_src, len) == 0, "%s bytes-diff", tag);

    /* caller scratch decode path */
    { size_t ss = lzmesh_decode_scratch_size();
      void *sbuf = malloc(ss ? ss : 1);
      if (sbuf) {
          size_t m2 = lzmesh_decode(g_dec, len ? len : 1, g_enc, n, sbuf);
          CHECK(m2 == len && (len == 0 || memcmp(g_dec, g_src, len) == 0),
                "%s scratch-dec-diff", tag);
          free(sbuf);
      } else {
          CHECK(0, "%s malloc-fail", tag);
      } }

    /* determinism: second encode identical (short corpora) */
    if (corpus <= 1) {
        size_t n2 = lzmesh_encode(g_enc2, sizeof g_enc2, g_src, len, NULL, lv);
        CHECK(n2 == n && memcmp(g_enc2, g_enc, n) == 0, "%s nondet", tag);
    }

    /* caller scratch encode path matches NULL-scratch bytes (short) */
    if (corpus == 0) {
        size_t es = lzmesh_encode_scratch_size(lv);
        void *ebuf = malloc(es ? es : 1);
        if (ebuf) {
            size_t n3 = lzmesh_encode(g_enc2, sizeof g_enc2, g_src, len, ebuf, lv);
            CHECK(n3 == n && memcmp(g_enc2, g_enc, n) == 0, "%s scratch-enc-diff", tag);
            free(ebuf);
        } else {
            CHECK(0, "%s malloc-fail", tag);
        }
    }

    /* truncation: half-size destination -> capacity + correct prefix */
    if (len >= 2) {
        size_t half = len / 2;
        size_t mt = lzmesh_decode(g_dec, half, g_enc, n, NULL);
        CHECK(mt == half, "%s trunc m=%zu want=%zu", tag, mt, half);
        CHECK(memcmp(g_dec, g_src, half) == 0, "%s trunc-prefix-diff", tag);
    }
}

int main(void) {
    for (size_t li = 0; li < sizeof levels / sizeof levels[0]; li++)
        for (int c = 0; c <= 4; c++)
            t_one(levels[li], c);
    printf("roundtrip: %d pass %d fail\n", passes, fails);
    return fails ? 1 : 0;
}
