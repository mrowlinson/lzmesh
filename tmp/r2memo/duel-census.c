/* duel-census.c -- encode duel census CLI over instrumented enc_duel.c copy.
 * Usage: duel-census <label> <level0|1|5|9> <input-file> <out-file>
 * Prints R2D counters to stdout; writes encoded bytes for byte-gate. */
#include <stdio.h>
#include <stdlib.h>
#include "lzmesh.h"

void r2d_reset(void);
void r2d_dump(const char *label);

static unsigned char *slurp(const char *path, size_t *n) {
    FILE *f = fopen(path, "rb");
    unsigned char *b;
    long s;
    if (!f) return 0;
    fseek(f, 0, SEEK_END); s = ftell(f); fseek(f, 0, SEEK_SET);
    if (s < 0) { fclose(f); return 0; }
    b = (unsigned char *)malloc((size_t)s ? (size_t)s : 1);
    if (s > 0 && fread(b, 1, (size_t)s, f) != (size_t)s) { fclose(f); free(b); return 0; }
    fclose(f); *n = (size_t)s;
    return b;
}

int main(int argc, char **argv) {
    unsigned char *src, *dst, *scratch;
    size_t n, cap;
    size_t got, ssz;
    FILE *f;
    int level;
    if (argc != 5) { fprintf(stderr, "usage: %s label level infile outfile\n", argv[0]); return 2; }
    level = atoi(argv[2]);
    src = slurp(argv[3], &n);
    if (!src) { fprintf(stderr, "slurp fail %s\n", argv[3]); return 1; }
    cap = n + 1024;
    dst = (unsigned char *)malloc(cap);
    ssz = lzmesh_encode_scratch_size(0xE00 + level);
    scratch = ssz ? (unsigned char *)malloc(ssz) : 0;
    if (!dst) return 1;
    r2d_reset();
    got = lzmesh_encode(dst, cap, src, n, scratch, 0xE00 + level);
    r2d_dump(argv[1]);
    printf("R2D %s in=%lu out=%lu\n", argv[1], (unsigned long)n, (unsigned long)got);
    f = fopen(argv[4], "wb");
    if (f) { if (got) fwrite(dst, 1, got, f); fclose(f); }
    return got ? 0 : 1;
}
