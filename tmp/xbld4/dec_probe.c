/* dec_probe.c — xbld4 fresh harness. Usage: dec_probe <enc> <out> <cap> [scratch 0|1] */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

static uint8_t *slurp(const char *p, size_t *n) {
    if (strcmp(p, "-") == 0) {
        size_t cap = 1 << 16, len = 0;
        uint8_t *b = malloc(cap);
        if (!b) { perror("malloc"); exit(2); }
        size_t r;
        while ((r = fread(b + len, 1, cap - len, stdin)) > 0) {
            len += r;
            if (len == cap) { cap *= 2; b = realloc(b, cap); if (!b) { perror("realloc"); exit(2); } }
        }
        *n = len;
        return b;
    }
    FILE *f = fopen(p, "rb");
    if (!f) { perror("fopen in"); exit(2); }
    fseek(f, 0, SEEK_END);
    long s = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (s < 0) s = 0;
    uint8_t *b = malloc((size_t)s + 1);
    if (!b) { perror("malloc"); exit(2); }
    if (s > 0 && fread(b, 1, (size_t)s, f) != (size_t)s) { perror("fread"); exit(2); }
    fclose(f);
    *n = (size_t)s;
    return b;
}

static void emit(const char *p, uint8_t *b, size_t n) {
    if (strcmp(p, "-") == 0) {
        if (n > 0 && fwrite(b, 1, n, stdout) != n) { perror("fwrite stdout"); exit(2); }
        return;
    }
    FILE *f = fopen(p, "wb");
    if (!f) { perror("fopen out"); exit(2); }
    if (n > 0 && fwrite(b, 1, n, f) != n) { perror("fwrite"); exit(2); }
    fclose(f);
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: %s <enc> <out> <cap> [scratch]\n", argv[0]); return 2; }
    size_t n = 0;
    uint8_t *enc = slurp(argv[1], &n);
    const char *outp = argv[2];
    size_t cap = strtoull(argv[3], NULL, 10);
    int want_scratch = (argc > 4) ? atoi(argv[4]) : 0;
    uint8_t *dst = malloc(cap + 1);
    if (!dst) { perror("malloc dst"); return 2; }
    memset(dst, 0xA5, cap);
    uint8_t *scratch = NULL;
    if (want_scratch) {
        size_t ssz = compression_decode_scratch_buffer_size(COMPRESSION_LZMESH);
        scratch = malloc(ssz + 1);
        if (!scratch) { perror("malloc scratch"); return 2; }
    }
    size_t r = compression_decode_buffer(dst, cap, n ? enc : (uint8_t *)"", n,
                                         scratch, COMPRESSION_LZMESH);
    fprintf(stderr, "dec enclen=%zu cap=%zu scratch=%s ret=%zu\n", n, cap, want_scratch ? "explicit" : "null", r);
    if (r > 0 && r <= cap) {
        emit(outp, dst, r);
    } else {
        emit(outp, dst, 0);
    }
    return 0;
}
