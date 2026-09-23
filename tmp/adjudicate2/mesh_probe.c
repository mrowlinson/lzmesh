/* mesh_probe.c — cleanroom black-box probe (own harness, from scratch)
 * build: xcrun clang -g -O0 -o mesh_probe mesh_probe.c -lcompression
 * usage:
 *   ./mesh_probe enc <infile> <outfile>   encode with 0xE05, print stats
 *   ./mesh_probe dec <infile> <outfile> <cap> decode, print stats
 *   ./mesh_probe sizes                     print scratch sizes
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

static void *xread(const char *path, size_t *out_n) {
    FILE *f = fopen(path, "rb");
    if (!f) { perror(path); exit(1); }
    fseek(f, 0, SEEK_END);
    long n = ftell(f);
    fseek(f, 0, SEEK_SET);
    uint8_t *b = malloc(n ? n : 1);
    if (n && fread(b, 1, n, f) != (size_t)n) { perror("fread"); exit(1); }
    fclose(f);
    *out_n = n;
    return b;
}
static void xwrite(const char *path, void *b, size_t n) {
    FILE *f = fopen(path, "wb");
    if (!f) { perror(path); exit(1); }
    if (n && fwrite(b, 1, n, f) != n) { perror("fwrite"); exit(1); }
    fclose(f);
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: enc|dec|sizes\n"); return 2; }
    if (!strcmp(argv[1], "sizes")) {
        printf("dec_scratch=%zu enc_scratch=%zu\n",
            compression_decode_scratch_buffer_size(COMPRESSION_LZMESH),
            compression_encode_scratch_buffer_size(COMPRESSION_LZMESH));
        return 0;
    }
    if (!strcmp(argv[1], "enc")) {
        if (argc != 4) { fprintf(stderr, "usage: enc <in> <out>\n"); return 2; }
        size_t n; uint8_t *in = xread(argv[2], &n);
        size_t cap = n + 1024 + 64;
        if (cap < 64) cap = 64;
        uint8_t *enc = malloc(cap);
        size_t e = compression_encode_buffer(enc, cap, in, n, NULL, COMPRESSION_LZMESH);
        printf("in=%zu enc=%zu\n", n, e);
        if (e) xwrite(argv[3], enc, e);
        /* roundtrip check with exact cap */
        uint8_t *dec = malloc(n ? n : 1);
        memset(dec, 0xCC, n ? n : 1);
        size_t d = 0;
        if (e) d = compression_decode_buffer(dec, n, enc, e, NULL, COMPRESSION_LZMESH);
        int match = (d == n && (n == 0 || memcmp(in, dec, n) == 0));
        printf("dec=%zu match=%d\n", d, match);
        return 0;
    }
    if (!strcmp(argv[1], "dec")) {
        if (argc != 5) { fprintf(stderr, "usage: dec <enc> <out> <cap>\n"); return 2; }
        size_t n; uint8_t *enc = xread(argv[2], &n);
        size_t cap = strtoul(argv[4], NULL, 10);
        uint8_t *dec = malloc(cap ? cap : 1);
        memset(dec, 0xCC, cap ? cap : 1);
        size_t d = compression_decode_buffer(dec, cap, enc, n, NULL, COMPRESSION_LZMESH);
        printf("enc=%zu cap=%zu dec=%zu\n", n, cap, d);
        if (d && d <= cap) xwrite(argv[3], dec, d);
        /* dump first 16 decoded bytes hex for quick check */
        printf("dec_head=");
        for (size_t i = 0; i < d && i < 16; i++) printf("%02x", dec[i]);
        printf("\n");
        return 0;
    }
    fprintf(stderr, "unknown cmd\n");
    return 2;
}
