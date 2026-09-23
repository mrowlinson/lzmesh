/* suffix_probe.c — own black-box harness, live host codec only.
 * build: clang -g -O0 -o suffix_probe suffix_probe.c -lcompression
 * usage: ./suffix_probe <infile> <outfile> [selector-hex]
 * prints: in_len enc_len dec_len match dec_scratch enc_scratch
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

static uint8_t *read_all(const char *path, size_t *out_n) {
    FILE *f = fopen(path, "rb");
    if (!f) { perror(path); exit(1); }
    fseek(f, 0, SEEK_END);
    long n = ftell(f);
    fseek(f, 0, SEEK_SET);
    uint8_t *b = malloc(n > 0 ? (size_t)n : 1);
    if (n > 0 && fread(b, 1, (size_t)n, f) != (size_t)n) { perror("fread"); exit(1); }
    fclose(f);
    *out_n = (size_t)n;
    return b;
}

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr, "usage: %s <infile> <outfile> [selector-hex]\n", argv[0]);
        return 2;
    }
    unsigned sel = 0xE05;
    if (argc >= 4) sel = (unsigned)strtoul(argv[3], NULL, 0);
    size_t n = 0;
    uint8_t *in = read_all(argv[1], &n);
    size_t enc_cap = n + 1024 + n / 100;
    if (enc_cap < 64) enc_cap = 64;
    uint8_t *enc = malloc(enc_cap);
    size_t e = compression_encode_buffer(enc, enc_cap, in, n, NULL, (compression_algorithm)sel);
    /* retry with bigger buffer if 0 and input nonempty (possible expansion) */
    if (e == 0 && n > 0) {
        size_t bigger = n * 2 + 1024;
        uint8_t *enc2 = malloc(bigger);
        size_t e2 = compression_encode_buffer(enc2, bigger, in, n, NULL, (compression_algorithm)sel);
        if (e2 != 0) { free(enc); enc = enc2; enc_cap = bigger; e = e2; }
        else free(enc2);
    }
    FILE *f = fopen(argv[2], "wb");
    if (!f) { perror(argv[2]); return 1; }
    if (e > 0) fwrite(enc, 1, e, f);
    fclose(f);
    uint8_t *dec = malloc(n > 0 ? n : 1);
    size_t d = 0;
    int match = 0;
    if (e > 0 && n > 0)
        d = compression_decode_buffer(dec, n, enc, e, NULL, (compression_algorithm)sel);
    else if (e > 0 && n == 0)
        d = compression_decode_buffer(dec, 0, enc, e, NULL, (compression_algorithm)sel);
    if (n == 0) match = (e == 1 && enc[0] == 0xFF);
    else match = (d == n && memcmp(in, dec, n) == 0);
    size_t ds = compression_decode_scratch_buffer_size((compression_algorithm)sel);
    size_t es = compression_encode_scratch_buffer_size((compression_algorithm)sel);
    printf("in=%zu enc=%zu dec=%zu match=%d dec_scratch=%zu enc_scratch=%zu sel=0x%x\n",
           n, e, d, match, ds, es, sel);
    return 0;
}
