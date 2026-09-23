/* poison2_probe.c — own harness, clean-room re-derived per 03 §7.3
 * build: xcrun clang -g -O0 -o poison2_probe poison2_probe.c -lcompression
 * usage:
 *   ./poison2_probe            baseline: 4 corpora, NULL scratch, print enc/match
 *   ./poison2_probe A5         alpha4-like only, explicit 64K scratch poisoned 0xA5
 *   ./poison2_probe 5A | 00    same with 0x5A / 0x00
 * corpora (own, deterministic):
 *   A64k    65536 x 'A'
 *   rand64k 65536 x xorshift32(seed 0x12345678) & 0xFF
 *   pat4k   4096 x "ABCD" repeated
 *   alpha4  65536 x 'A'+(xorshift32(seed 0x9E3779B9) & 3)
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

static uint8_t g_in[1<<16], g_enc[1<<17], g_dec[1<<16];
static uint8_t g_scratch[1<<16];

static uint32_t xs32(uint32_t *s) {
    uint32_t x = *s;
    x ^= x << 13; x ^= x >> 17; x ^= x << 5;
    *s = x;
    return x;
}

static void gen_A64k(uint8_t *b, size_t *n) {
    *n = 65536;
    memset(b, 'A', *n);
}
static void gen_rand64k(uint8_t *b, size_t *n) {
    *n = 65536;
    uint32_t s = 0x12345678u;
    for (size_t i = 0; i < *n; i++) b[i] = (uint8_t)(xs32(&s) & 0xFF);
}
static void gen_pat4k(uint8_t *b, size_t *n) {
    *n = 4096;
    static const uint8_t pat[4] = {'A','B','C','D'};
    for (size_t i = 0; i < *n; i++) b[i] = pat[i & 3];
}
static void gen_alpha4(uint8_t *b, size_t *n) {
    *n = 65536;
    uint32_t s = 0x9E3779B9u;
    for (size_t i = 0; i < *n; i++) b[i] = (uint8_t)('A' + (xs32(&s) & 3));
}

static size_t run_one(const char *name, void (*gen)(uint8_t*,size_t*),
                      uint8_t *scratch_or_null) {
    size_t n = 0;
    gen(g_in, &n);
    memset(g_enc, 0, sizeof g_enc);
    memset(g_dec, 0, sizeof g_dec);
    size_t e = compression_encode_buffer(g_enc, sizeof g_enc, g_in, n,
                                         NULL, COMPRESSION_LZMESH);
    size_t d = 0;
    int match = 0;
    if (e > 0) {
        d = compression_decode_buffer(g_dec, sizeof g_dec, g_enc, e,
                                      scratch_or_null, COMPRESSION_LZMESH);
        match = (d == n) && (memcmp(g_in, g_dec, n) == 0);
    }
    printf("%s n=%zu enc=%zu dec=%zu match=%d\n", name, n, e, d, match);
    return e;
}

int main(int argc, char **argv) {
    size_t ds = compression_decode_scratch_buffer_size(COMPRESSION_LZMESH);
    size_t es = compression_encode_scratch_buffer_size(COMPRESSION_LZMESH);
    printf("dec_scratch=%zu enc_scratch=%zu\n", ds, es);
    if (argc == 1) {
        run_one("A64k", gen_A64k, NULL);
        run_one("rand64k", gen_rand64k, NULL);
        run_one("pat4k", gen_pat4k, NULL);
        run_one("alpha4", gen_alpha4, NULL);
        return 0;
    }
    unsigned pv = 0;
    if (sscanf(argv[1], "%x", &pv) != 1 || pv > 0xFF) {
        fprintf(stderr, "bad poison '%s', want hex byte e.g. A5\n", argv[1]);
        return 2;
    }
    memset(g_scratch, (int)pv, sizeof g_scratch);
    /* alpha4-like only, explicit poisoned scratch */
    run_one("alpha4", gen_alpha4, g_scratch);
    return 0;
}
