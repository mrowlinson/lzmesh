/* probe_main.c — 1 encode per (input, level, mode), dump memo counters. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include "lzmesh.h"
void lzmesh_p8prb_dump(const char *tag);
static void one(const char *path, int level, const char *tag) {
    FILE *f = fopen(path, "rb");
    uint8_t *src, *dst;
    size_t n, cap, r;
    if (!f) { perror(path); exit(1); }
    fseek(f, 0, SEEK_END); n = (size_t)ftell(f); fseek(f, 0, SEEK_SET);
    src = malloc(n ? n : 1); cap = n * 4 + 1048576; dst = malloc(cap);
    if (fread(src, 1, n, f) != n) { fprintf(stderr, "short\n"); exit(1); }
    fclose(f);
    r = lzmesh_encode(dst, cap, src, n, NULL, level);
    printf("  out=%zu\n", r);
    lzmesh_p8prb_dump(tag);
    free(src); free(dst);
}
int main(int argc, char **argv) {
    int level;
    if (argc != 3) { fprintf(stderr, "usage: %s <lvl> <mode>\n", argv[0]); return 2; }
    level = (int)strtol(argv[1], 0, 0);
    printf("== %s ==\n", argv[2]);
    one("ownedheavy.bin", level, "ownedheavy");
    one("../../port/bench/corpus/text-256k.bin", level, "text");
    one("../../port/bench/corpus/mixed-128k.bin", level, "mixed");
    one("../../port/bench/corpus/zeros-64k.bin", level, "zeros");
    return 0;
}
