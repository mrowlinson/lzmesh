/* census-dec.c -- decode census CLI over instrumented dec_census.c copy.
 * Usage: census-dec <label> <encoded-file> <out-file>
 * Prints R2C counters to stdout; writes decoded bytes for byte-gate. */
#include <stdio.h>
#include <stdlib.h>
#include "lzmesh.h"

void r2c_reset(void);
void r2c_dump(const char *label);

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
    unsigned char *enc, *dec;
    size_t enclen, cap;
    size_t got;
    FILE *f;
    if (argc != 4) { fprintf(stderr, "usage: %s label enc out\n", argv[0]); return 2; }
    enc = slurp(argv[2], &enclen);
    if (!enc) { fprintf(stderr, "slurp fail %s\n", argv[2]); return 1; }
    cap = lzmesh_decoded_size(enc, enclen);
    if (cap == 0) cap = enclen * 10 + 1024;
    dec = (unsigned char *)malloc(cap);
    if (!dec) return 1;
    r2c_reset();
    got = lzmesh_decode(dec, cap, enc, enclen, 0);
    r2c_dump(argv[1]);
    printf("R2C %s enclen=%lu got=%lu\n", argv[1], (unsigned long)enclen, (unsigned long)got);
    f = fopen(argv[3], "wb");
    if (f) { if (got) fwrite(dec, 1, got, f); fclose(f); }
    return got ? 0 : 1;
}
