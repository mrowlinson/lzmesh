/* enc_probe.c — xbld4 fresh harness. Usage: enc_probe <in> <out> <selhex> [scratch 0=NULL|1=explicit] */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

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
    if (argc < 4) { fprintf(stderr, "usage: %s <in> <out> <selhex> [scratch]\n", argv[0]); return 2; }
    size_t n = 0;
    uint8_t *in = slurp(argv[1], &n);
    unsigned sel = 0;
    if (sscanf(argv[3], "%x", &sel) != 1) { fprintf(stderr, "bad sel\n"); return 2; }
    int want_scratch = (argc > 4) ? atoi(argv[4]) : 0;
    size_t dstcap = n + 1024;
    if (dstcap < 64) dstcap = 64;
    uint8_t *dst = malloc(dstcap);
    if (!dst) { perror("malloc dst"); return 2; }
    uint8_t *scratch = NULL;
    if (want_scratch) {
        size_t ssz = compression_encode_scratch_buffer_size((compression_algorithm)sel);
        scratch = malloc(ssz + 1);
        if (!scratch) { perror("malloc scratch"); return 2; }
    }
    size_t r = compression_encode_buffer(dst, dstcap, in ? in : (uint8_t *)"", n,
                                         scratch, (compression_algorithm)sel);
    fprintf(stderr, "enc in=%zu sel=0x%x scratch=%s ret=%zu\n", n, sel, want_scratch ? "explicit" : "null", r);
    if (r > 0) {
        emit(argv[2], dst, r);
    } else {
        emit(argv[2], dst, 0);
    }
    return 0;
}
