/* boundsrc harness: own code. encodes low-entropy cells to drive
 * MshFilterMatch bound evaluations in Apple libcompression (host).
 * build: xcrun clang -g -O0 -o harness harness.c -lcompression */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

static uint64_t rng_state;
static uint64_t xrand(void) {
    uint64_t x = rng_state;
    x ^= x << 13; x ^= x >> 7; x ^= x << 17;
    rng_state = x;
    return x;
}

static uint8_t *gen_alpha(size_t n, unsigned alpha, uint64_t seed) {
    uint8_t *p = malloc(n);
    if (!p) { fprintf(stderr, "oom\n"); exit(1); }
    rng_state = seed;
    for (size_t i = 0; i < n; i++)
        p[i] = (uint8_t)(0x41 + (xrand() % alpha));
    return p;
}

static void run_one(const char *name, uint8_t *in, size_t n, compression_algorithm sel) {
    size_t enc_cap = n + 16;
    uint8_t *enc = malloc(enc_cap);
    uint8_t *dec = malloc(n ? n : 1);
    if (!enc || !dec) { fprintf(stderr, "oom2\n"); exit(1); }
    size_t e = compression_encode_buffer(enc, enc_cap, in, n, NULL, sel);
    size_t d = e ? compression_decode_buffer(dec, n, enc, e, NULL, COMPRESSION_LZMESH) : 0;
    int ok = (e > 0) && (d == n) && (n == 0 || memcmp(in, dec, n) == 0);
    printf("%s n=%zu sel=0x%x enc=%zu dec=%zu roundtrip=%d\n", name, n, (unsigned)sel, e, d, ok);
    if (e > 0) {
        printf("  head:");
        for (size_t i = 0; i < e && i < 12; i++) printf(" %02x", enc[i]);
        printf("\n");
    }
    free(enc); free(dec);
}

int main(int argc, char **argv) {
    const char *which = argc > 1 ? argv[1] : "all";
    printf("dec_scratch=%zu enc_scratch=%zu\n",
        compression_decode_scratch_buffer_size(COMPRESSION_LZMESH),
        compression_encode_scratch_buffer_size(COMPRESSION_LZMESH));
    /* keep total runtime modest under lldb logging: default cell = bin4m */
    if (!strcmp(which, "all") || !strcmp(which, "bin4m")) {
        uint8_t *p = gen_alpha(4 << 20, 2, 0x12345678);
        run_one("bin4m", p, 4 << 20, COMPRESSION_LZMESH);
        free(p);
    }
    if (!strcmp(which, "all") || !strcmp(which, "a4_2m")) {
        uint8_t *p = gen_alpha(2 << 20, 4, 0xabcdef01);
        run_one("a4_2m", p, 2 << 20, COMPRESSION_LZMESH);
        free(p);
    }
    if (!strcmp(which, "all") || !strcmp(which, "bin512k")) {
        uint8_t *p = gen_alpha(512 << 10, 2, 0x12345678);
        run_one("bin512k", p, 512 << 10, COMPRESSION_LZMESH);
        free(p);
    }
    return 0;
}
