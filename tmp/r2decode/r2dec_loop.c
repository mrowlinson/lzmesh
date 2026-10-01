/* r2dec_loop.c — R2-decode PMU looper: in-process port decode reps.
 * Mirror of P22 port_loop.c (encode-once, then N timed decode reps with
 * bytes check). Links port SOURCES directly (read-only w.r.t. port/).
 * Usage: ./r2dec_loop [-n reps] [-l 0159] file
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#include "lzmesh.h"

static uint64_t now_ns(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return (uint64_t)ts.tv_sec * 1000000000u + (uint64_t)ts.tv_nsec;
}

static int cmpu64(const void *a, const void *b) {
    uint64_t x = *(const uint64_t *)a, y = *(const uint64_t *)b;
    return (x > y) - (x < y);
}

int main(int argc, char **argv) {
    int reps = 300, level = 9, i, first = 1;
    for (i = 1; i < argc && argv[i][0] == '-'; i++) {
        if (!strcmp(argv[i], "-n") && i + 1 < argc) reps = atoi(argv[++i]);
        else if (!strcmp(argv[i], "-l") && i + 1 < argc) {
            level = atoi(argv[++i]);
            if (level != 0 && level != 1 && level != 5 && level != 9) {
                fprintf(stderr, "bad level %d\n", level);
                return 2;
            }
        } else { fprintf(stderr, "usage: %s [-n reps] [-l 0159] file\n", argv[0]); return 2; }
        first = i + 1;
    }
    if (reps < 1 || first >= argc) {
        fprintf(stderr, "usage: %s [-n reps] [-l 0159] file [encfile]\n", argv[0]);
        return 2;
    }
    const char *path = argv[first];
    const char *label = strrchr(path, '/');
    label = label ? label + 1 : path;
    FILE *f = fopen(path, "rb");
    if (!f) { perror("fopen"); return 2; }
    fseek(f, 0, SEEK_END);
    long n = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (n <= 0) { fprintf(stderr, "empty input\n"); return 2; }
    uint8_t *src = malloc((size_t)n);
    if (!src || fread(src, 1, (size_t)n, f) != (size_t)n) return 2;
    fclose(f);

    int algo = 0xE00 + level;
    size_t ecap = (size_t)n + 65536;
    uint8_t *enc = malloc(ecap);
    size_t dsz = lzmesh_decode_scratch_size();
    void *dscratch = malloc(dsz ? dsz : 1);
    uint8_t *dec = malloc((size_t)n + 64);
    size_t nb = 0;
    if (!enc || !dscratch || !dec) return 2;

    if (first + 1 < argc) {
        /* decode-only mode: pre-encoded bytes (no enc pollution in PMU). */
        FILE *ef = fopen(argv[first + 1], "rb");
        long m;
        if (!ef) { perror("fopen enc"); return 2; }
        fseek(ef, 0, SEEK_END);
        m = ftell(ef);
        fseek(ef, 0, SEEK_SET);
        if (m <= 0 || (size_t)m > ecap ||
            fread(enc, 1, (size_t)m, ef) != (size_t)m) return 2;
        fclose(ef);
        nb = (size_t)m;
    } else {
        size_t esz = lzmesh_encode_scratch_size(algo);
        void *escratch = malloc(esz ? esz : 1);
        if (!escratch) return 2;
        nb = lzmesh_encode(enc, ecap, src, (size_t)n, escratch, algo);
        free(escratch);
        if (!nb) { fprintf(stderr, "warmup encode failed\n"); return 1; }
    }
    /* warmup decode + bytes check */
    if (lzmesh_decode(dec, (size_t)n + 64, enc, nb, dscratch) != (size_t)n ||
        memcmp(dec, src, (size_t)n) != 0) {
        fprintf(stderr, "warmup decode mismatch\n");
        return 1;
    }
    uint64_t *ns = malloc((size_t)reps * sizeof *ns);
    if (!ns) return 2;
    for (i = 0; i < reps; i++) {
        uint64_t t0 = now_ns();
        size_t m = lzmesh_decode(dec, (size_t)n + 64, enc, nb, dscratch);
        ns[i] = now_ns() - t0;
        if (m != (size_t)n || memcmp(dec, src, (size_t)n) != 0) {
            fprintf(stderr, "rep %d decode mismatch (m=%zu)\n", i, m);
            return 1;
        }
        printf("%s\t%d\tdec\t%zu\t%ld\t%llu\n", label, level, nb, n,
               (unsigned long long)ns[i]);
    }
    qsort(ns, (size_t)reps, sizeof *ns, cmpu64);
    fprintf(stderr, "r2dec_loop: med=%llu min=%llu n=%d enc=%zu\n",
            (unsigned long long)ns[reps / 2], (unsigned long long)ns[0], reps, nb);
    return 0;
}
