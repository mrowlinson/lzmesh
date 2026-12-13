/* SPDX-License-Identifier: 0BSD */
/*
 * enc_harness.c — structure-aware ENCODER fuzz harness (encfuzz2 lane).
 *
 * Generator per brief: prefix(rand) + block(L) + filler(D) + block(L)xk.
 * Every encode is roundtrip-checked: ours decode == input (memcmp);
 * Apple libcompression decode == input on a deterministic subset
 * (every 5th cell). Workers {1,8} via LZMESH_MT_WORKERS env (read
 * per call by the encoder; setenv here before each encode).
 *
 * Sweep families (window constants from port/src/lzmesh_enc.c:
 * MT_THRESHOLD 8MiB, CHUNK_MIN 2MiB, CHUNK_MAX 4MiB, SNAP 256KiB,
 * PRIME_MAX 4MiB, RAM9 span 64KiB/loose 4MiB, stream window
 * [256KiB,32MiB], parsegap bands [20KiB,256KiB) and [256KiB,2MiB)):
 *   A: D x k x L factorial (D at 2MiB/4MiB/8MiB boundaries +/-1)
 *   B: filler x level x workers OFAT on two base cells
 *   C: total-n boundaries (256KiB/2MiB/4MiB/8MiB +/-1)
 *   D: small-band edges (20KiB/64KiB +/-1)
 *
 * Usage:
 *   enc_harness sweep <seedbase> <shardmod> <shardrem> <out.tsv>
 *   enc_harness one <n> <D> <L> <k> <filler> <levelbare> <workers> <seed>
 * filler: 0=random 1=smallalpha2 2=smallalpha4 3=periodic7 4=periodic251
 * Exit nonzero if any cell fails. Sanitizer reports abort the process.
 */
#include <stdint.h>
#include <stddef.h>
#include <stdlib.h>
#include <string.h>
#include <stdio.h>
#include <time.h>
#include <dlfcn.h>

#include "lzmesh.h"

static uint64_t rng_state;
static uint64_t rng_next(void) {
    uint64_t z = (rng_state += 0x9E3779B97F4A7C15ull);
    z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ull;
    z = (z ^ (z >> 27)) * 0x94D049BB133111EBull;
    return z ^ (z >> 31);
}
static void rng_seed(uint64_t s) { rng_state = s ? s : 0x123456789ull; }
static void fill_random(uint8_t *p, size_t n) {
    size_t i = 0;
    while (i < n) {
        uint64_t v = rng_next();
        unsigned b;
        for (b = 0; b < 8 && i < n; b++, i++) {
            p[i] = (uint8_t)(v & 0xFFu);
            v >>= 8;
        }
    }
}
static uint64_t fnv1a(const uint8_t *p, size_t n) {
    uint64_t h = 1469598103934665603ull;
    size_t i;
    for (i = 0; i < n; i++) {
        h ^= p[i];
        h *= 1099511628211ull;
    }
    return h;
}
static double cpu_sec(void) {
    return (double)clock() / (double)CLOCKS_PER_SEC;
}

/* filler kinds */
enum { F_RAND = 0, F_SA2 = 1, F_SA4 = 2, F_PER7 = 3, F_PER251 = 4 };
static const char *const FNAME[] = { "rand", "sa2", "sa4", "per7", "per251" };

static void fill_filler(uint8_t *p, size_t n, int filler) {
    size_t i;
    if (filler == F_RAND) {
        fill_random(p, n);
    } else if (filler == F_SA2 || filler == F_SA4) {
        uint8_t sym[4];
        unsigned ns = filler == F_SA2 ? 2u : 4u, j;
        for (j = 0; j < ns; j++) sym[j] = (uint8_t)rng_next();
        for (i = 0; i < n; i++) p[i] = sym[rng_next() % ns];
    } else {
        size_t per = filler == F_PER7 ? 7u : 251u;
        uint8_t *tile = (uint8_t *)malloc(per);
        if (!tile) { fprintf(stderr, "oom tile\n"); exit(2); }
        fill_random(tile, per);
        for (i = 0; i < n; i++) p[i] = tile[i % per];
        free(tile);
    }
}

/* Build prefix(P) + block(L) + filler(D) + block(L)xk. Returns total. */
static size_t gen_cell(uint8_t *buf, size_t P, size_t L, size_t D, int k,
                       int filler, uint64_t seed) {
    uint8_t *blk;
    int j;
    rng_seed(seed);
    fill_random(buf, P);
    blk = buf + P;
    fill_random(blk, L);
    fill_filler(buf + P + L, D, filler);
    for (j = 0; j < k; j++)
        memcpy(buf + P + L + D + (size_t)j * L, blk, L);
    return P + L + D + (size_t)k * L;
}

/* --- Apple decode (subset) --- */
typedef size_t (*apple_decode_fn)(uint8_t *, size_t, const uint8_t *,
                                  size_t, void *, int);
typedef size_t (*apple_scratch_fn)(int);
static apple_decode_fn apple_dec;
static apple_scratch_fn apple_dec_scratch;
static int apple_ok;
static void apple_init(void) {
    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) h = dlopen("libcompression.dylib", RTLD_NOW);
    if (!h) return;
    apple_dec = (apple_decode_fn)dlsym(h, "compression_decode_buffer");
    apple_dec_scratch = (apple_scratch_fn)dlsym(h, "compression_decode_scratch_buffer_size");
    apple_ok = apple_dec != NULL && apple_dec_scratch != NULL;
}

typedef struct {
    char fam;
    size_t D, L, P, n;
    int k, filler, level, workers;
} cell_t;

static int run_cell(const cell_t *c, uint64_t seedbase, int idx,
                    uint8_t *src, uint8_t *dst, size_t dst_cap,
                    uint8_t *dec, FILE *out) {
    /* Seed excludes idx and workers: worker-count pairs share content
       so output bytes can be compared across LZMESH_MT_WORKERS. */
    uint64_t seed = seedbase * 1000003ull
        + (uint64_t)(unsigned char)c->fam * 9176ull
        + (uint64_t)c->D * 131ull + (uint64_t)c->L * 17ull
        + (uint64_t)c->P * 31ull
        + (uint64_t)(c->k * 3 + c->filler) * 7919ull
        + (uint64_t)(c->level & 0xFF) * 104729ull;
    size_t n = gen_cell(src, c->P, c->L, c->D, c->k, c->filler, seed);
    char wbuf[16];
    size_t plen, ds, dr;
    double t0 = cpu_sec();
    int fail = 0;
    const char *why = "";
    snprintf(wbuf, sizeof wbuf, "%d", c->workers);
    setenv("LZMESH_MT_WORKERS", wbuf, 1);
    plen = lzmesh_encode(dst, dst_cap, src, n, NULL, c->level);
    if (plen == 0) { fail = 1; why = "enc0"; }
    if (!fail) {
        ds = lzmesh_decoded_size(dst, plen);
        if (ds != n) { fail = 1; why = "decoded_size"; }
    }
    if (!fail) {
        memset(dec, 0xA5, n);
        dr = lzmesh_decode(dec, n, dst, plen, NULL);
        if (dr != n || memcmp(dec, src, n) != 0) { fail = 1; why = "rt-null"; }
    }
    if (!fail && (idx % 3) == 0) {
        static uint8_t *scr;
        if (!scr) scr = (uint8_t *)malloc(65536);
        memset(dec, 0x5A, n);
        dr = lzmesh_decode(dec, n, dst, plen, scr);
        if (dr != n || memcmp(dec, src, n) != 0) { fail = 1; why = "rt-scratch"; }
        if (!fail) {
            memset(dec, 0x5A, n);
            dr = lzmesh_decode_strict(dec, n, dst, plen, scr, 65536);
            if (dr != n || memcmp(dec, src, n) != 0) { fail = 1; why = "rt-strict"; }
        }
    }
    int apple = 0;
    if (!fail && apple_ok && (idx % 5) == 0) {
        size_t ssz = apple_dec_scratch(c->level);
        void *ascr = malloc(ssz ? ssz : 1);
        if (ascr) {
            memset(dec, 0xC3, n);
            dr = apple_dec(dec, n, dst, plen, ascr, c->level);
            apple = 1;
            if (dr != n || memcmp(dec, src, n) != 0) { fail = 1; why = "apple-rt"; }
            free(ascr);
        }
    }
    double dt = cpu_sec() - t0;
    (void)apple;
    fprintf(out, "%c\t%d\t%zu\t%d\t%zu\t%zu\t%zu\t%016llx\t%d\t%s\t%d\t%s\t%.3f\n",
            c->fam, idx, c->D, c->k, c->L, c->P, plen,
            (unsigned long long)(fail ? 0 : fnv1a(dst, plen)),
            c->level & 0xFF, FNAME[c->filler], c->workers,
            fail ? why : "OK", dt);
    fflush(out);
    return fail;
}

#define MIB ((size_t)1u << 20)
#define KIB ((size_t)1u << 10)

static cell_t *g_cells;
static size_t g_nc, g_cap;
static void push(cell_t c) {
    if (g_nc == g_cap) {
        g_cap = g_cap ? g_cap * 2 : 512;
        g_cells = (cell_t *)realloc(g_cells, g_cap * sizeof *g_cells);
        if (!g_cells) { fprintf(stderr, "oom cells\n"); exit(2); }
    }
    g_cells[g_nc++] = c;
}

static void build_grid(void) {
    static const size_t Ds[] = { 2*MIB-1, 2*MIB, 2*MIB+1, 4*MIB-1, 4*MIB,
                                 4*MIB+1, 8*MIB-1, 8*MIB, 8*MIB+1 };
    static const int Ks[] = { 2, 3, 4 };
    static const size_t Ls[] = { 256, 4*KIB, 64*KIB };
    static const int fillers[] = { F_RAND, F_SA2, F_SA4, F_PER7, F_PER251 };
    static const int levels[] = { 0xE01, 0xE05, 0xE09 };
    size_t di, li;
    int ki, fi, vi, wi;
    /* Family A: D x k x L at e05/rand, both worker counts. */
    for (di = 0; di < 9; di++)
        for (ki = 0; ki < 3; ki++)
            for (li = 0; li < 3; li++)
                for (wi = 0; wi < 2; wi++) {
                    cell_t c;
                    memset(&c, 0, sizeof c);
                    c.fam = 'A'; c.D = Ds[di]; c.k = Ks[ki]; c.L = Ls[li];
                    c.P = 4096 + (di * 3 + ki + li) % 13 * 8192;
                    c.filler = F_RAND; c.level = 0xE05;
                    c.workers = wi ? 8 : 1;
                    push(c);
                }
    /* Family B: filler x level x workers on two bases. */
    for (fi = 0; fi < 5; fi++)
        for (vi = 0; vi < 3; vi++)
            for (wi = 0; wi < 2; wi++) {
                cell_t c;
                memset(&c, 0, sizeof c);
                c.fam = 'B'; c.D = 2*MIB; c.k = 3; c.L = 4*KIB; c.P = 64*KIB;
                c.filler = fillers[fi]; c.level = levels[vi];
                c.workers = wi ? 8 : 1;
                push(c);
                c.fam = 'B'; c.D = 8*MIB; c.k = 2; c.L = 64*KIB;
                push(c);
            }
    /* Family C: total-n boundaries. */
    {
        static const size_t Ns[] = { 256*KIB-1, 256*KIB, 256*KIB+1,
                                     2*MIB-1, 2*MIB, 2*MIB+1,
                                     4*MIB-1, 4*MIB, 4*MIB+1,
                                     8*MIB-1, 8*MIB, 8*MIB+1 };
        static const int cf[] = { F_RAND, F_SA4 };
        static const int cl[] = { 0xE01, 0xE09 };
        size_t ni;
        for (ni = 0; ni < 12; ni++)
            for (fi = 0; fi < 2; fi++)
                for (vi = 0; vi < 2; vi++)
                    for (wi = 0; wi < 2; wi++) {
                        cell_t c;
                        memset(&c, 0, sizeof c);
                        c.fam = 'C'; c.n = Ns[ni]; c.k = 2; c.L = 4*KIB;
                        c.D = Ns[ni] / 16 < 64*KIB ? Ns[ni] / 16 : 64*KIB;
                        c.P = c.n - c.D - (size_t)(c.k + 1) * c.L;
                        c.filler = cf[fi]; c.level = cl[vi];
                        c.workers = wi ? 8 : 1;
                        push(c);
                    }
    }
    /* Family D: small-band edges (20KiB keep-best floor, 64KiB span). */
    {
        static const size_t Ns[] = { 20*KIB-1, 20*KIB, 20*KIB+1,
                                     64*KIB-1, 64*KIB, 64*KIB+1 };
        static const int df[] = { F_RAND, F_SA2 };
        size_t ni;
        for (ni = 0; ni < 6; ni++)
            for (vi = 0; vi < 3; vi++)
                for (fi = 0; fi < 2; fi++)
                    for (wi = 0; wi < 2; wi++) {
                        cell_t c;
                        memset(&c, 0, sizeof c);
                        c.fam = 'D'; c.n = Ns[ni]; c.k = 2; c.L = 256;
                        c.D = Ns[ni] / 8;
                        c.P = c.n - c.D - (size_t)(c.k + 1) * c.L;
                        c.filler = df[fi]; c.level = levels[vi];
                        c.workers = wi ? 8 : 1;
                        push(c);
                    }
    }
}

int main(int argc, char **argv) {
    apple_init();
    fprintf(stderr, "apple_decode=%d\n", apple_ok);
    if (argc >= 2 && strcmp(argv[1], "one") == 0) {
        /* one <n> <D> <L> <k> <filler> <levelbare> <workers> <seed> */
        cell_t c;
        size_t n, dst_cap;
        uint8_t *src, *dst, *dec;
        FILE *out = stdout;
        if (argc < 10) { fprintf(stderr, "one args\n"); return 2; }
        memset(&c, 0, sizeof c);
        n = (size_t)strtoull(argv[2], NULL, 10);
        c.D = (size_t)strtoull(argv[3], NULL, 10);
        c.L = (size_t)strtoull(argv[4], NULL, 10);
        c.k = atoi(argv[5]);
        c.filler = atoi(argv[6]);
        c.level = 0xE00 | atoi(argv[7]);
        c.workers = atoi(argv[8]);
        if (c.k < 0 || c.L == 0
            || n < c.D + (size_t)(c.k + 1) * c.L) {
            fprintf(stderr, "one: infeasible n/D/L/k\n");
            return 2;
        }
        c.P = n - c.D - (size_t)(c.k + 1) * c.L;
        c.fam = argc > 10 ? argv[10][0] : '1';
        dst_cap = n + n / 8 + 4096;
        src = (uint8_t *)malloc(n); dst = (uint8_t *)malloc(dst_cap);
        dec = (uint8_t *)malloc(n);
        if (!src || !dst || !dec) { fprintf(stderr, "oom one\n"); return 2; }
        int fail = run_cell(&c, (uint64_t)strtoull(argv[9], NULL, 10), 0,
                            src, dst, dst_cap, dec, out);
        free(src); free(dst); free(dec);
        return fail ? 1 : 0;
    }
    if (argc >= 2 && strcmp(argv[1], "sweep") == 0) {
        /* sweep <seedbase> <shardmod> <shardrem> <out.tsv> */
        uint64_t seedbase = argc > 2 ? strtoull(argv[2], NULL, 10) : 1;
        size_t smod = argc > 3 ? (size_t)strtoul(argv[3], NULL, 10) : 1;
        size_t srem = argc > 4 ? (size_t)strtoul(argv[4], NULL, 10) : 0;
        FILE *out = stdout;
        size_t maxn = 0, i;
        int fails = 0, ran = 0;
        double c0, w0;
        struct timespec ts0, ts1;
        if (argc > 5) {
            out = fopen(argv[5], "w");
            if (!out) { fprintf(stderr, "open out\n"); return 2; }
        }
        build_grid();
        for (i = 0; i < g_nc; i++) {
            size_t n = g_cells[i].P + g_cells[i].L + g_cells[i].D
                     + (size_t)g_cells[i].k * g_cells[i].L;
            if (n > maxn) maxn = n;
        }
        uint8_t *src = (uint8_t *)malloc(maxn);
        uint8_t *dec = (uint8_t *)malloc(maxn);
        uint8_t *dst = (uint8_t *)malloc(maxn + maxn / 8 + 4096);
        if (!src || !dec || !dst) { fprintf(stderr, "oom sweep\n"); return 2; }
        c0 = cpu_sec();
        clock_gettime(CLOCK_MONOTONIC, &ts0);
        for (i = 0; i < g_nc; i++) {
            if (smod > 1 && (i % smod) != srem) continue;
            fails += run_cell(&g_cells[i], seedbase, (int)i, src, dst,
                              maxn + maxn / 8 + 4096, dec, out);
            ran++;
        }
        clock_gettime(CLOCK_MONOTONIC, &ts1);
        w0 = (double)(ts1.tv_sec - ts0.tv_sec)
           + (double)(ts1.tv_nsec - ts0.tv_nsec) / 1e9;
        fprintf(stderr,
                "SWEEP seed=%llu shard=%zu/%zu cells=%d fails=%d "
                "wall=%.1fs cpu=%.1fs maxn=%zu total_cells=%zu\n",
                (unsigned long long)seedbase, srem, smod, ran, fails, w0,
                cpu_sec() - c0, maxn, g_nc);
        free(src); free(dec); free(dst);
        if (out != stdout) fclose(out);
        return fails ? 1 : 0;
    }
    fprintf(stderr, "usage: sweep|one\n");
    return 2;
}
