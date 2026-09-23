/* entropycurves enc harness — own code, lives in tmp/re/entropycurves only.
 * build: xcrun clang -O2 -o enc enc.c -lcompression
 * usage: ./enc <algo_hex> <input_path> [encoded_out_path]
 * prints: algo=0x%x src=%zu enc=%zu dec=%zu match=%d enc_scratch=%zu dec_scratch=%zu
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

static void *read_file(const char *path, size_t *out_n) {
    FILE *f = fopen(path, "rb");
    if (!f) { perror("fopen input"); exit(3); }
    fseek(f, 0, SEEK_END);
    long n = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (n < 0) { perror("ftell"); exit(3); }
    uint8_t *b = malloc((size_t)n > 0 ? (size_t)n : 1);
    if (!b) { perror("malloc"); exit(3); }
    if (n > 0 && fread(b, 1, (size_t)n, f) != (size_t)n) { perror("fread"); exit(3); }
    fclose(f);
    *out_n = (size_t)n;
    return b;
}

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr, "usage: %s <algo_hex> <input> [enc_out]\n", argv[0]);
        return 4;
    }
    unsigned long algo_ul = strtoul(argv[1], NULL, 0);
    compression_algorithm algo = (compression_algorithm)algo_ul;
    size_t src_n = 0;
    uint8_t *src = read_file(argv[2], &src_n);

    size_t enc_cap = src_n + 1048576; /* 1MB slack over worst case */
    if (enc_cap < 1048576) enc_cap = 1048576;
    uint8_t *enc = malloc(enc_cap);
    if (!enc) { perror("malloc enc"); return 3; }

    size_t e = compression_encode_buffer(enc, enc_cap, src, src_n, NULL, algo);

    size_t d = 0;
    int match = 0;
    if (e > 0 && src_n > 0) {
        uint8_t *dec = malloc(src_n);
        if (!dec) { perror("malloc dec"); return 3; }
        d = compression_decode_buffer(dec, src_n, enc, e, NULL, algo);
        match = (d == src_n && memcmp(src, dec, src_n) == 0);
        free(dec);
    } else if (e > 0 && src_n == 0) {
        /* empty input: decode into 1-byte buffer, expect 0 bytes */
        uint8_t one = 0;
        d = compression_decode_buffer(&one, 0, enc, e, NULL, algo);
        match = (d == 0);
    }

    if (argc >= 4 && e > 0) {
        FILE *f = fopen(argv[3], "wb");
        if (!f) { perror("fopen output"); return 3; }
        if (fwrite(enc, 1, e, f) != e) { perror("fwrite"); return 3; }
        fclose(f);
    }

    size_t es = 0, ds = 0;
    /* scratch queries may return 0 for unknown algos; record as-is */
    es = compression_encode_scratch_buffer_size(algo);
    ds = compression_decode_scratch_buffer_size(algo);

    printf("algo=0x%lx src=%zu enc=%zu dec=%zu match=%d enc_scratch=%zu dec_scratch=%zu\n",
           algo_ul, src_n, e, d, match, es, ds);

    free(src);
    free(enc);
    if (e == 0) return 1;
    return match ? 0 : 2;
}
