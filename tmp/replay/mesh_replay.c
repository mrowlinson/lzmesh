/* mesh_replay.c — clean-room black-box probe harness (own work).
 * Build: xcrun clang -g -O0 -o mesh_replay mesh_replay.c -lcompression
 * Subcommands:
 *   enc <infile> <outfile> [level]   encode with 0xE00|0xE01|0xE05|0xE09 (default 0xE05)
 *   dec <infile> <outfile> [cap]      decode; cap=0/absent => big buffer; prints ret
 *   scratch                          print decode/encode scratch sizes for 0xE05
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

static uint8_t *read_file(const char *p, size_t *n) {
    FILE *f = fopen(p, "rb");
    if (!f) { perror(p); exit(1); }
    fseek(f, 0, SEEK_END);
    long s = ftell(f);
    fseek(f, 0, SEEK_SET);
    uint8_t *b = malloc(s > 0 ? (size_t)s : 1);
    if (s > 0 && fread(b, 1, (size_t)s, f) != (size_t)s) { perror("fread"); exit(1); }
    fclose(f);
    *n = (size_t)(s > 0 ? s : 0);
    return b;
}

static void write_file(const char *p, const uint8_t *b, size_t n) {
    FILE *f = fopen(p, "wb");
    if (!f) { perror(p); exit(1); }
    if (n && fwrite(b, 1, n, f) != n) { perror("fwrite"); exit(1); }
    fclose(f);
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: enc|dec|scratch ...\n"); return 2; }
    if (!strcmp(argv[1], "scratch")) {
        printf("dec_scratch=%zu enc_scratch=%zu\n",
               compression_decode_scratch_buffer_size(COMPRESSION_LZMESH),
               compression_encode_scratch_buffer_size(COMPRESSION_LZMESH));
        return 0;
    }
    if (!strcmp(argv[1], "enc")) {
        if (argc < 4) { fprintf(stderr, "usage: enc in out [level]\n"); return 2; }
        size_t n = 0;
        uint8_t *in = read_file(argv[2], &n);
        int lv = argc > 4 ? atoi(argv[4]) : 5;
        compression_algorithm a = (compression_algorithm)(0xE00 + lv);
        size_t cap = n + 1024 + n / 100;
        if (cap < 64) cap = 64;
        uint8_t *out = malloc(cap);
        size_t e = compression_encode_buffer(out, cap, in, n, NULL, a);
        printf("in=%zu enc=%zu level=%d\n", n, e, lv);
        if (e) write_file(argv[3], out, e);
        return 0;
    }
    if (!strcmp(argv[1], "dec")) {
        if (argc < 4) { fprintf(stderr, "usage: dec in out [cap]\n"); return 2; }
        size_t n = 0;
        uint8_t *in = read_file(argv[2], &n);
        size_t cap = argc > 4 ? (size_t)strtoull(argv[4], 0, 0) : (1 << 26);
        if (cap == 0) cap = (1 << 26);
        uint8_t *out = malloc(cap ? cap : 1);
        /* fill with sentinel to detect write extent */
        memset(out, 0xEE, cap);
        size_t d = compression_decode_buffer(out, cap, in, n, NULL, COMPRESSION_LZMESH);
        printf("src=%zu cap=%zu ret=%zu\n", n, cap, d);
        if (d && d <= cap) write_file(argv[3], out, d);
        return 0;
    }
    fprintf(stderr, "unknown subcommand\n");
    return 2;
}
