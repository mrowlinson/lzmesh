/* census12.c — r12-memo Q1/Q2 census driver (1 enc/cell + counter dump).
 * links census-enc-h123.c (generated, excluded-regen) + stock dec.
 * usage: ./census12 raw level(e01..) ; bytes to stdout, C-lines to stderr.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "lzmesh.h"

void lzmesh_r12c_dump(void);

static uint8_t *slurp(const char *path, size_t *n_out) {
    FILE *f = fopen(path, "rb");
    uint8_t *b;
    long n;
    if (!f) return NULL;
    fseek(f, 0, SEEK_END);
    n = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (n <= 0) return NULL;
    b = malloc((size_t)n);
    if (!b || fread(b, 1, (size_t)n, f) != (size_t)n) { free(b); fclose(f); return NULL; }
    fclose(f);
    *n_out = (size_t)n;
    return b;
}

static uint64_t cksum(const uint8_t *b, size_t n) {
    uint64_t h = 1469598103934665603ull, i;
    for (i = 0; i < n; i++) { h ^= b[i]; h *= 1099511628211ull; }
    return h;
}

int main(int argc, char **argv) {
    size_t rn = 0, cap, ssz, m;
    uint8_t *raw, *out;
    void *scratch;
    int level;
    if (argc != 3) { fprintf(stderr, "usage: %s raw level\n", argv[0]); return 2; }
    raw = slurp(argv[1], &rn);
    if (!raw) return 2;
    level = (int)strtol(argv[2], NULL, 16);
    ssz = lzmesh_encode_scratch_size((unsigned)level);
    scratch = malloc(ssz ? ssz : 1);
    cap = rn + 65536;
    out = malloc(cap ? cap : 1);
    if (!scratch || !out) return 2;
    m = lzmesh_encode(out, cap, raw, rn, scratch, (unsigned)level);
    if (!m) { fprintf(stderr, "encode failed\n"); return 1; }
    if (fwrite(out, 1, m, stdout) != m) return 1;
    fprintf(stderr, "CBYTES m0=%zu ck=%llx\n", m, (unsigned long long)cksum(out, m));
    lzmesh_r12c_dump();
    return 0;
}
