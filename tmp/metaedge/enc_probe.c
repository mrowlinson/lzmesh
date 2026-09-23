/* metaedge enc_probe.c — own harness, clean-room black-box only.
 * Build: xcrun clang -g -O2 -o enc_probe enc_probe.c -lcompression
 * Subcommands:
 *   ./enc_probe scratch                      -> print scratch sizes for 0xE05
 *   ./enc_probe enc <in> <out>               -> encode file, print sizes
 *   ./enc_probe dec <enc> <cap>              -> decode, cap=dst capacity, print ret
 *   ./enc_probe roundtrip <in>               -> encode in-mem, decode, print match
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

static uint8_t *read_file(const char *path, size_t *out_n) {
    FILE *f = fopen(path, "rb");
    if (!f) { perror(path); return NULL; }
    fseek(f, 0, SEEK_END);
    long n = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (n < 0) n = 0;
    uint8_t *b = (uint8_t*)malloc((size_t)n > 0 ? (size_t)n : 1);
    if (!b) { fclose(f); return NULL; }
    size_t r = fread(b, 1, (size_t)n, f);
    fclose(f);
    *out_n = r;
    return b;
}

static int write_file(const char *path, uint8_t *b, size_t n) {
    FILE *f = fopen(path, "wb");
    if (!f) { perror(path); return -1; }
    size_t w = fwrite(b, 1, n, f);
    fclose(f);
    return (w == n) ? 0 : -1;
}

int main(int argc, char **argv) {
    if (argc < 2) {
        fprintf(stderr, "usage: %s scratch|enc|dec|roundtrip ...\n", argv[0]);
        return 2;
    }
    if (strcmp(argv[1], "scratch") == 0) {
        size_t ds = compression_decode_scratch_buffer_size(COMPRESSION_LZMESH);
        size_t es = compression_encode_scratch_buffer_size(COMPRESSION_LZMESH);
        printf("dec_scratch=%zu enc_scratch=%zu\n", ds, es);
        return 0;
    } else if (strcmp(argv[1], "enc") == 0) {
        if (argc < 4) { fprintf(stderr, "usage: enc <in> <out>\n"); return 2; }
        size_t in_n = 0;
        uint8_t *in = read_file(argv[2], &in_n);
        if (!in) return 1;
        size_t cap = in_n + 1024 + 16;
        if (cap < 64) cap = 64;
        uint8_t *out = (uint8_t*)malloc(cap);
        if (!out) return 1;
        size_t e = compression_encode_buffer(out, cap, in, in_n, NULL, COMPRESSION_LZMESH);
        printf("in=%zu enc=%zu\n", in_n, e);
        if (e > 0) {
            if (write_file(argv[3], out, e) != 0) return 1;
        } else {
            /* still write empty to mark failure */
            FILE *f = fopen(argv[3], "wb");
            if (f) fclose(f);
        }
        free(in); free(out);
        return 0;
    } else if (strcmp(argv[1], "dec") == 0) {
        if (argc < 4) { fprintf(stderr, "usage: dec <enc> <cap> [out]\n"); return 2; }
        size_t enc_n = 0;
        uint8_t *enc = read_file(argv[2], &enc_n);
        if (!enc) return 1;
        size_t cap = (size_t)strtoull(argv[3], NULL, 10);
        if (cap == 0) cap = 1;
        uint8_t *dst = (uint8_t*)malloc(cap);
        if (!dst) return 1;
        memset(dst, 0xCC, cap);
        size_t d = compression_decode_buffer(dst, cap, enc, enc_n, NULL, COMPRESSION_LZMESH);
        printf("enc=%zu cap=%zu dec=%zu\n", enc_n, cap, d);
        if (argc >= 5 && d > 0) {
            if (write_file(argv[4], dst, d) != 0) return 1;
        }
        free(enc); free(dst);
        return 0;
    } else if (strcmp(argv[1], "roundtrip") == 0) {
        if (argc < 3) { fprintf(stderr, "usage: roundtrip <in>\n"); return 2; }
        size_t in_n = 0;
        uint8_t *in = read_file(argv[2], &in_n);
        if (!in) return 1;
        size_t ecap = in_n + 1024 + 16;
        if (ecap < 64) ecap = 64;
        uint8_t *enc = (uint8_t*)malloc(ecap);
        uint8_t *dec = (uint8_t*)malloc(in_n > 0 ? in_n : 1);
        if (!enc || !dec) return 1;
        size_t e = compression_encode_buffer(enc, ecap, in, in_n, NULL, COMPRESSION_LZMESH);
        size_t d = 0;
        int match = 0;
        if (e > 0 && in_n > 0) {
            d = compression_decode_buffer(dec, in_n, enc, e, NULL, COMPRESSION_LZMESH);
            match = (d == in_n && memcmp(in, dec, in_n) == 0);
        } else if (e > 0 && in_n == 0) {
            /* empty input: decode with cap 1? expect 0 bytes? just try cap 16 */
            uint8_t tmp[16];
            d = compression_decode_buffer(tmp, sizeof tmp, enc, e, NULL, COMPRESSION_LZMESH);
            match = (d == 0);
        }
        printf("in=%zu enc=%zu dec=%zu match=%d\n", in_n, e, d, match);
        free(in); free(enc); free(dec);
        return 0;
    } else {
        fprintf(stderr, "unknown subcommand %s\n", argv[1]);
        return 2;
    }
}
