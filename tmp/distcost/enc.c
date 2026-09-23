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
    if (!f) { perror(path); exit(1); }
    fseek(f, 0, SEEK_END);
    long n = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (n < 0) n = 0;
    uint8_t *b = malloc(n > 0 ? (size_t)n : 1);
    if (n > 0 && fread(b, 1, (size_t)n, f) != (size_t)n) { perror("fread"); exit(1); }
    fclose(f);
    *out_n = (size_t)n;
    return b;
}

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr, "usage: %s infile outfile [algo_hex] [op enc|dec]\n", argv[0]);
        return 2;
    }
    const char *infile = argv[1];
    const char *outfile = argv[2];
    unsigned algo = 0xE05;
    if (argc >= 4) algo = (unsigned)strtoul(argv[3], NULL, 0);
    const char *op = argc >= 5 ? argv[4] : "enc";

    size_t in_n = 0;
    uint8_t *in = read_file(infile, &in_n);

    if (strcmp(op, "enc") == 0) {
        size_t cap = in_n + 1024 + in_n / 100;
        if (cap < 64) cap = 64;
        uint8_t *out = malloc(cap);
        size_t e = compression_encode_buffer(out, cap, in, in_n, NULL, (compression_algorithm)algo);
        if (e == 0) {
            // retry with bigger buffer in case of expansion edge
            cap = in_n + 65536 + 1024;
            out = realloc(out, cap);
            e = compression_encode_buffer(out, cap, in, in_n, NULL, (compression_algorithm)algo);
        }
        fprintf(stderr, "enc in=%zu out=%zu algo=0x%x\n", in_n, e, algo);
        FILE *f = fopen(outfile, "wb");
        if (!f) { perror(outfile); return 1; }
        if (e > 0) fwrite(out, 1, e, f);
        fclose(f);
        free(out);
    } else {
        // decode: need out capacity; use 64MB cap
        size_t cap = 64 * 1024 * 1024;
        uint8_t *out = malloc(cap);
        size_t d = compression_decode_buffer(out, cap, in, in_n, NULL, (compression_algorithm)algo);
        fprintf(stderr, "dec in=%zu out=%zu algo=0x%x\n", in_n, d, algo);
        FILE *f = fopen(outfile, "wb");
        if (!f) { perror(outfile); return 1; }
        if (d > 0) fwrite(out, 1, d, f);
        fclose(f);
        free(out);
    }
    free(in);
    return 0;
}
