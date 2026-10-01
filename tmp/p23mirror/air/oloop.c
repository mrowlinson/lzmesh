/* orc_loop.c — P22-PMU: in-process Apple-oracle encode loop (PMU attribution).
 * Mirrors bench.c rep loop for the oracle side: dlopen system
 * libcompression, compression_encode_buffer(0xE09), N timed reps over the
 * same input file, bytes-identical check every rep. TSV to stdout:
 *   file  level  op  in_bytes  out_bytes  ns
 * Usage: ./orc_loop [-n reps] [-l 0159] file
 * Scratch-only (tmp/p22pmu); uses Apple PUBLIC buffer API only.
 */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

typedef size_t (*encode_fn)(uint8_t *, size_t, const uint8_t *, size_t,
                            void *, int);
typedef size_t (*scratch_fn)(int);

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
    int reps = 7, level = 9, i, first = 1;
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
        fprintf(stderr, "usage: %s [-n reps] [-l 0159] file\n", argv[0]);
        return 2;
    }
    const char *lib0 = getenv("ORACLE_LIB");
    if (!lib0) lib0 = "/usr/lib/libcompression.dylib";
    void *h0 = dlopen(lib0, RTLD_NOW);
    if (!h0) { fprintf(stderr, "dlopen %s failed\n", lib0); return 2; }
    encode_fn E0 = (encode_fn)dlsym(h0, "compression_encode_buffer");
    scratch_fn SZ0 = (scratch_fn)dlsym(h0, "compression_encode_scratch_buffer_size");
    if (!E0 || !SZ0) { fprintf(stderr, "dlsym failed\n"); return 2; }
    int algo0 = 0xE00 + level;
    size_t ssz0 = SZ0(algo0);
    void *scratch0 = malloc(ssz0 ? ssz0 : 1);
    if (!scratch0 && ssz0) return 2;
    /* P23: multi-file loop (run_gated.sh passes all corpus files at once). */
    int fi;
    for (fi = first; fi < argc; fi++) {
    const char *path = argv[fi];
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

    encode_fn E = E0; int algo = algo0; void *scratch = scratch0;
    size_t cap = (size_t)n + 65536;
    uint8_t *out = malloc(cap), *base = malloc(cap);
    if (!out || !base) return 2;

    size_t nb = E(base, cap, src, (size_t)n, scratch, algo); /* warmup */
    if (!nb) { fprintf(stderr, "warmup refused/failed\n"); return 1; }
    uint64_t *ns = malloc((size_t)reps * sizeof *ns);
    if (!ns) return 2;
    for (i = 0; i < reps; i++) {
        uint64_t t0 = now_ns();
        size_t m = E(out, cap, src, (size_t)n, scratch, algo);
        ns[i] = now_ns() - t0;
        if (!m || m != nb || memcmp(out, base, m)) {
            fprintf(stderr, "rep %d nondeterministic (m=%zu base=%zu)\n", i, m, nb);
            return 1;
        }
        printf("%s\t%d\tenc\t%ld\t%zu\t%llu\n", label, level, n, m,
               (unsigned long long)ns[i]);
    }
    qsort(ns, (size_t)reps, sizeof *ns, cmpu64);
    fprintf(stderr, "orc_loop: med=%llu min=%llu n=%d out=%zu\n",
            (unsigned long long)ns[reps / 2], (unsigned long long)ns[0], reps, nb);
    free(src); free(out); free(base); free(ns);
    }
    return 0;
}
