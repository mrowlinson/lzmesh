/* dec_loop.c — r4-memo: in-process port decode loop (PMU triangulation).
 * Decode-only; links port SOURCES read-only. Verifies bytes every rep.
 * Usage: ./dec_loop -n reps -l 0159 blob raw
 * (level selects framing only for label; decode is level-free.)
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

static uint8_t *slurp(const char *path, size_t *n_out) {
    FILE *f = fopen(path, "rb");
    uint8_t *b;
    long n;
    if (!f) { perror("fopen"); return NULL; }
    fseek(f, 0, SEEK_END);
    n = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (n <= 0) return NULL;
    b = malloc((size_t)n);
    if (!b || fread(b, 1, (size_t)n, f) != (size_t)n) {
        free(b);
        fclose(f);
        return NULL;
    }
    fclose(f);
    *n_out = (size_t)n;
    return b;
}

int main(int argc, char **argv) {
    int reps = 7, level = 9, i, first = 1;
    for (i = 1; i < argc && argv[i][0] == '-'; i++) {
        if (!strcmp(argv[i], "-n") && i + 1 < argc) reps = atoi(argv[++i]);
        else if (!strcmp(argv[i], "-l") && i + 1 < argc) {
            level = atoi(argv[++i]);
            if (level != 0 && level != 1 && level != 5 && level != 9) {
                fprintf(stderr, "bad level %d\n", level);
                return 2;
            }
        } else {
            fprintf(stderr, "usage: %s -n reps -l 0159 blob raw\n",
                    argv[0]);
            return 2;
        }
        first = i + 1;
    }
    if (reps < 1 || first + 1 >= argc) {
        fprintf(stderr, "usage: %s -n reps -l 0159 blob raw\n", argv[0]);
        return 2;
    }
    size_t bn = 0, rn = 0;
    uint8_t *blob = slurp(argv[first], &bn);
    uint8_t *raw = slurp(argv[first + 1], &rn);
    if (!blob || !raw) return 2;
    const char *label = strrchr(argv[first + 1], '/');
    label = label ? label + 1 : argv[first + 1];
    size_t ssz = lzmesh_decode_scratch_size();
    void *scratch = malloc(ssz ? ssz : 1);
    uint8_t *out = malloc(rn ? rn : 1);
    if (!scratch || !out) return 2;
    size_t m0 = lzmesh_decode(out, rn, blob, bn, scratch);
    if (!m0 || m0 != rn || memcmp(out, raw, rn)) {
        fprintf(stderr, "warmup failed (m=%zu rn=%zu)\n", m0, rn);
        return 1;
    }
    int quiet = getenv("DEC_LOOP_QUIET") != NULL;
    for (i = 0; i < reps; i++) {
        uint64_t t0 = now_ns();
        size_t m = lzmesh_decode(out, rn, blob, bn, scratch);
        uint64_t dt = now_ns() - t0;
        if (!m || m != rn || memcmp(out, raw, rn)) {
            fprintf(stderr, "rep %d mismatch\n", i);
            return 1;
        }
        if (!quiet || i == reps - 1)
            printf("%s\t%d\tdec\t%zu\t%zu\t%llu\n", label, level,
                   bn, m, (unsigned long long)dt);
    }
    fprintf(stderr, "dec_loop: n=%d blob=%zu raw=%zu\n", reps, bn, rn);
    return 0;
}
