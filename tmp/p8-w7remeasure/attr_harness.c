/* attr_harness.c — % attribution loop for P8-W7 remeasure (scratch/beds).
 * usage: attr_harness <input> <level-hex> <iters>
 * loops lzmesh_encode; same binary serves base (LZMESH_P7W7_FAST=0)
 * and W7 (default) via the P3-N1 hook precedent. sample(1) the pid.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include "lzmesh.h"

int main(int argc, char **argv) {
    const char *path;
    int level, iters, i;
    FILE *f;
    uint8_t *src, *dst;
    size_t n, cap, r;
    volatile size_t sink = 0;
    if (argc != 4) { fprintf(stderr, "usage: %s <in> <lvl> <iters>\n", argv[0]); return 2; }
    path = argv[1]; level = (int)strtol(argv[2], 0, 0); iters = atoi(argv[3]);
    f = fopen(path, "rb");
    if (!f) { perror("fopen"); return 1; }
    fseek(f, 0, SEEK_END); n = (size_t)ftell(f); fseek(f, 0, SEEK_SET);
    src = malloc(n ? n : 1); dst = NULL;
    cap = n * 4 + 1048576;
    dst = malloc(cap);
    if (!src || !dst) { fprintf(stderr, "oom\n"); return 1; }
    if (fread(src, 1, n, f) != n) { fprintf(stderr, "short read\n"); return 1; }
    fclose(f);
    for (i = 0; i < iters; i++) {
        r = lzmesh_encode(dst, cap, src, n, NULL, level);
        sink += r + dst[0];
    }
    printf("iters=%d sink=%zu last=%zu\n", iters, sink, r);
    return 0;
}
