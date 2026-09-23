/* fuzzdec-r3.c — R1 throwaway decode-fuzz driver (NOT a port change).
 * Lives in r1work only. Exercises lzmesh_decode / lzmesh_decoded_size /
 * lzmesh_encode under ASan+UBSan. Deterministic PRNG; --start=N skips
 * first N iters (lets re-runs get past a crashing input).
 * Usage: fuzzdec-r3 [seed] [seconds] [start-iter]
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include "lzmesh.h"

#define DST_CAP (4u << 20)
#define MAX_IN  (64u << 10)
#define ENC_DST (256u << 10)
#define MAX_SEEDS 64

static unsigned long long rng;
static unsigned long long next64(void) {
    rng ^= rng >> 12; rng ^= rng << 25; rng ^= rng >> 27;
    return rng * 0x2545F4914F6CDD1DULL;
}
static size_t rnd_upto(size_t n) { return n ? (size_t)(next64() % n) : 0; }

static uint8_t *seeds[MAX_SEEDS];
static size_t selen[MAX_SEEDS];
static int nseeds;
static uint8_t dst[DST_CAP];
static uint8_t work[MAX_IN];
static uint8_t encdst[ENC_DST];
static uint8_t encsrc[MAX_IN];

static void add_seed(const uint8_t *b, size_t n) {
    if (n == 0 || n > MAX_IN || nseeds >= MAX_SEEDS) return;
    seeds[nseeds] = malloc(n); memcpy(seeds[nseeds], b, n);
    selen[nseeds] = n; nseeds++;
}
static void load_file_seed(const char *p) {
    FILE *f = fopen(p, "rb");
    if (!f) return;
    uint8_t *b = malloc(MAX_IN + 1);
    size_t n = fread(b, 1, MAX_IN + 1, f); fclose(f);
    if (n > 0 && n <= MAX_IN) add_seed(b, n);
    free(b);
}

static double now_s(void) {
    struct timespec ts; clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec + ts.tv_nsec * 1e-9;
}

static const int LEVELS[4] = { 0xE00, 0xE01, 0xE05, 0xE09 };

int main(int argc, char **argv) {
    unsigned long long seed = (argc > 1) ? strtoull(argv[1], 0, 0) : 0x52314EULL;
    double budget = (argc > 2) ? atof(argv[2]) : 200.0;
    unsigned long long start = (argc > 3) ? strtoull(argv[3], 0, 0) : 0;
    rng = seed ? seed : 0x12345ULL;

    /* seeds: vendored oracle frames */
    const char *vec[] = { "n000000", "n000001", "n000008", "n000021",
        "n000022", "n000032", "n000100", "n001000", "n004096", "n032768" };
    char path[256];
    for (int i = 0; i < 10; i++) {
        snprintf(path, sizeof path, "tests/unit/vectors/%s.bin", vec[i]);
        load_file_seed(path);
    }
    /* seeds: self-encoded shapes x levels (also shakes enc under ASan) */
    size_t esz = lzmesh_encode_scratch_size(0xE05);
    void *es = esz ? malloc(esz) : NULL;
    for (int sh = 0; sh < 4; sh++) {
        size_t n = (sh == 3) ? 32768 : 4096;
        for (size_t i = 0; i < n; i++) {
            if (sh == 0) encsrc[i] = 0;
            else if (sh == 1) encsrc[i] = (uint8_t)(32 + (i * 7) % 90);
            else if (sh == 2) encsrc[i] = (uint8_t)next64();
            else encsrc[i] = (uint8_t)((i * 2654435761u) >> 24);
        }
        for (int li = 0; li < 4; li++) {
            size_t w = lzmesh_encode(encdst, sizeof encdst, encsrc, n,
                                     es, LEVELS[li]);
            if (w > 0) add_seed(encdst, w);
        }
    }
    /* seeds: minimal framing edges */
    { static const uint8_t e1[] = { 0xFF }; add_seed(e1, 1); }
    { static const uint8_t e2[] = { 0x00 }; add_seed(e2, 1); }
    { uint8_t z[16]; memset(z, 0, sizeof z); add_seed(z, sizeof z); }
    fprintf(stderr, "fuzzdec-r3: %d seeds, budget=%.0fs start=%llu\n",
            nseeds, budget, start);

    size_t dsz = lzmesh_decode_scratch_size();
    void *ds = dsz ? malloc(dsz) : NULL;
    double t0 = now_s();
    unsigned long long it = 0, acc = 0, ref = 0, rt = 0;
    size_t maxds = 0;
    for (;; it++) {
        if ((it & 1023) == 0 && now_s() - t0 >= budget) break;
        /* build input */
        int si = rnd_upto(nseeds);
        size_t sl = selen[si];
        const uint8_t *sb = seeds[si];
        size_t n;
        int kind = rnd_upto(10);
        if (kind < 2) { /* pure random garbage */
            n = rnd_upto(513);
            for (size_t i = 0; i < n; i++) work[i] = (uint8_t)next64();
        } else {
            n = sl <= MAX_IN ? sl : MAX_IN;
            memcpy(work, sb, n);
            int muts = 1 + rnd_upto(4);
            for (int m = 0; m < muts; m++) {
                int op = rnd_upto(6);
                if (n == 0) op = 4;
                if (op == 0 && n > 0) work[rnd_upto(n)] = (uint8_t)next64();
                else if (op == 1 && n > 0) work[rnd_upto(n)] ^= (uint8_t)(1 << rnd_upto(8));
                else if (op == 2 && n > 1) n = 1 + rnd_upto(n - 1); /* truncate */
                else if (op == 3 && n > 0) { /* splice from another seed */
                    int oi = rnd_upto(nseeds);
                    size_t ol = selen[oi];
                    const uint8_t *ob = seeds[oi];
                    size_t at = rnd_upto(n), cnt = rnd_upto(n - at + 1);
                    if (cnt > ol) cnt = ol;
                    memcpy(work + at, ob, cnt);
                } else if (op == 4 && n < MAX_IN) { /* extend */
                    size_t cnt = 1 + rnd_upto(64);
                    if (n + cnt > MAX_IN) cnt = MAX_IN - n;
                    for (size_t i = 0; i < cnt; i++) work[n + i] = (uint8_t)next64();
                    n += cnt;
                } else if (op == 5 && n > 1) { /* swap two bytes */
                    size_t a = rnd_upto(n), b2 = rnd_upto(n);
                    uint8_t t2 = work[a]; work[a] = work[b2]; work[b2] = t2;
                }
            }
        }
        if (it < start) continue;
        /* decode leg (alternate scratch NULL/real, full/truncated cap) */
        size_t dsiz = lzmesh_decoded_size(work, n);
        if (dsiz > maxds) maxds = dsiz;
        size_t cap = dsiz == 0 ? (const size_t[]){0, 1, 64}[rnd_upto(3)]
                               : dsiz > DST_CAP ? DST_CAP : dsiz;
        if (dsiz > 0 && (it & 3) == 3) cap = cap / 2; /* truncation shape */
        memset(dst, 0xA5, cap < 4096 ? cap : 4096);
        size_t got = lzmesh_decode(dst, cap, work, n, (it & 1) ? ds : NULL);
        if (got > 0) acc++; else ref++;
        /* roundtrip leg every 64 iters: enc random then dec, compare */
        if ((it & 63) == 63) {
            size_t sn = 1 + rnd_upto(8192);
            for (size_t i = 0; i < sn; i++) encsrc[i] = (uint8_t)next64();
            int lv = LEVELS[rnd_upto(4)];
            size_t w = lzmesh_encode(encdst, sizeof encdst, encsrc, sn,
                                     (it & 128) ? es : NULL, lv);
            if (w > 0 && w < ENC_DST) {
                size_t d2 = lzmesh_decoded_size(encdst, w);
                if (d2 == sn) {
                    size_t g2 = lzmesh_decode(dst, sn, encdst, w, ds);
                    if (g2 == sn && memcmp(dst, encsrc, sn) == 0) rt++;
                    else { fprintf(stderr, "RT-MISMATCH lv=%x sn=%zu w=%zu d2=%zu g2=%zu\n", lv, sn, w, d2, g2); }
                }
            }
        }
        if ((it & 65535) == 65535)
            fprintf(stderr, "  it=%llu acc=%llu ref=%llu rt=%llu maxds=%zu t=%.0fs\n",
                    it, acc, ref, rt, maxds, now_s() - t0);
    }
    fprintf(stderr, "DONE it=%llu acc=%llu ref=%llu rt=%llu maxds=%zu t=%.1fs\n",
            it, acc, ref, rt, maxds, now_s() - t0);
    return 0;
}
