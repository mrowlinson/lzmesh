/* pmu_loop.c — PMU/timing loop driver (bed-only COPY rig, never port/).
 * usage: pmu_loop <corpus> <level-hex> <reps>
 * loads once, scratch once, encodes N times, rolling checksum out. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include "lzmesh.h"

int main(int argc, char **argv) {
    const char *path = argv[1];
    int level = (int)strtol(argv[2], 0, 0);
    long reps = strtol(argv[3], 0, 0);
    FILE *f = fopen(path, "rb");
    uint8_t *src, *dst;
    size_t n = 0, cap = 1 << 20, r, sc, csum = 0;
    void *scr;
    long i;
    if (!f || reps <= 0) { fprintf(stderr, "usage: pmu_loop f lvl reps\n"); return 1; }
    src = malloc(cap); dst = malloc(cap + 65536);
    if (!src || !dst) return 1;
    while ((r = fread(src + n, 1, cap - n, f)) > 0) n += r;
    fclose(f);
    sc = lzmesh_encode_scratch_size(level);
    scr = malloc(sc ? sc : 1);
    if (!scr) return 1;
    for (i = 0; i < reps; i++) {
        size_t w = lzmesh_encode(dst, n + 65536, src, n, scr, level);
        csum = csum * 1315423911u + w + dst[0] + (n > 0 ? dst[w > 0 ? w - 1 : 0] : 0);
    }
    printf("reps %ld n %zu csum %zu\n", reps, n, csum);
    return 0;
}
