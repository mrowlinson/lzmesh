/* enc_loop.c — r12-l0: in-process port encode loop (PMU triangulation).
 * Encode-only; links port SOURCES read-only. Verifies bytes every rep.
 * Usage: ./enc_loop -n reps -l 0159 raw
 * Matrix shape: bench cap n+65536 (V2-stream path).
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#include "lzmesh.h"

extern void R19_reset(void);
extern void R19_report(void);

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

static uint64_t cksum(const uint8_t *b, size_t n) {
    uint64_t h = 1469598103934665603ull;
    size_t i;
    for (i = 0; i < n; i++) { h ^= b[i]; h *= 1099511628211ull; }
    return h;
}

int main(int argc, char **argv) {
    int reps = 7, level = 0, i, first = 1;
    for (i = 1; i < argc && argv[i][0] == '-'; i++) {
        if (!strcmp(argv[i], "-n") && i + 1 < argc) reps = atoi(argv[++i]);
        else if (!strcmp(argv[i], "-l") && i + 1 < argc) {
            level = atoi(argv[++i]);
            if (level != 0 && level != 1 && level != 5 && level != 9) {
                fprintf(stderr, "bad level %d\n", level);
                return 2;
            }
        } else {
            fprintf(stderr, "usage: %s -n reps -l 0159 raw\n", argv[0]);
            return 2;
        }
        first = i + 1;
    }
    if (reps < 1 || first >= argc) {
        fprintf(stderr, "usage: %s -n reps -l 0159 raw\n", argv[0]);
        return 2;
    }
    size_t rn = 0;
    uint8_t *raw = slurp(argv[first], &rn);
    if (!raw) return 2;
    const char *label = strrchr(argv[first], '/');
    label = label ? label + 1 : argv[first];
    size_t ssz = lzmesh_encode_scratch_size(0xE00 + level);
    void *scratch = malloc(ssz ? ssz : 1);
    size_t cap = rn + 65536;
    uint8_t *out = malloc(cap ? cap : 1);
    uint8_t *ref = malloc(cap ? cap : 1);
    if (!scratch || !out || !ref) return 2;
    int apilevel = 0xE00 + level;
    R19_reset();
    size_t m0 = lzmesh_encode(out, cap, raw, rn, scratch, apilevel);
    if (!m0) { fprintf(stderr, "warmup failed\n"); return 1; }
    memcpy(ref, out, m0);
    uint64_t href = cksum(ref, m0);
    int quiet = getenv("ENC_LOOP_QUIET") != NULL;
    uint64_t ttot = 0;
    for (i = 0; i < reps; i++) {
        uint64_t t0 = now_ns();
        R19_reset();
        size_t m = lzmesh_encode(out, cap, raw, rn, scratch, apilevel);
        uint64_t dt = now_ns() - t0;
        if (!m || m != m0 || memcmp(out, ref, m)) {
            fprintf(stderr, "rep %d MISMATCH (m=%zu m0=%zu)\n", i, m, m0);
            return 1;
        }
        ttot += dt;
        if (!quiet)
            printf("rep=%d ns=%llu mibs=%.2f\n", i,
                   (unsigned long long)dt,
                   (double)rn / (double)dt * 1000.0);
    }
    R19_report();
    printf("cell=%s L%d reps=%d m0=%zu ck=%llx med-ns~%llu\n", label, level,
           reps, m0, (unsigned long long)href,
           (unsigned long long)(ttot / (uint64_t)reps));
    return 0;
}
