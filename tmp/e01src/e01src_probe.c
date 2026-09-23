#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
#define E00 ((compression_algorithm)0xE00)
#define E01 ((compression_algorithm)0xE01)

static uint8_t in[1 << 20], enc[(1 << 20) + 1024], dec[1 << 20];

static uint32_t lcg = 0x12345678;
static uint32_t next_rand(void) { lcg = lcg * 1664525u + 1013904223u; return lcg >> 8; }

static void fill(const char *kind, size_t n) {
    if (!strcmp(kind, "zeros")) memset(in, 0, n);
    else if (!strcmp(kind, "A")) memset(in, 'A', n);
    else if (!strcmp(kind, "ab")) { for (size_t i = 0; i < n; i++) in[i] = (i & 1) ? 'B' : 'A'; }
    else if (!strcmp(kind, "text")) {
        const char *s = "the quick brown fox jumps over the lazy dog. ";
        size_t sl = strlen(s);
        for (size_t i = 0; i < n; i++) in[i] = (uint8_t)s[i % sl];
    } else if (!strcmp(kind, "br2")) {
        lcg = 0x12345678;
        for (size_t i = 0; i < n; i++) in[i] = (next_rand() & 1) ? 'B' : 'A';
    } else { fprintf(stderr, "bad kind %s\n", kind); exit(1); }
}

int main(int argc, char **argv) {
    /* usage: probe ALG KIND n [n2 ...]  (each n one encode) */
    if (argc < 4) { fprintf(stderr, "usage: probe E00|E01 kind n...\n"); return 1; }
    compression_algorithm alg = !strcmp(argv[1], "E00") ? E00 : E01;
    const char *kind = argv[2];
    for (int a = 3; a < argc; a++) {
        size_t n = (size_t)strtoul(argv[a], 0, 10);
        fill(kind, n);
        size_t e = compression_encode_buffer(enc, sizeof enc, in, n, NULL, alg);
        size_t d = compression_decode_buffer(dec, sizeof dec, enc, e, NULL, COMPRESSION_LZMESH);
        int match = (d == n && !memcmp(in, dec, n));
        printf("%s %s n=%zu enc=%zu tag=%02x dec=%zu match=%d\n",
               argv[1], kind, n, e, e ? enc[0] : 0, d, match);
        fflush(stdout);
    }
    return 0;
}
