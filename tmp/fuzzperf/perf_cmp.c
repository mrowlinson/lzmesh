/* perf_cmp.c — Apple-vs-port throughput compare, enc+dec, with byte-parity.
 *
 * Black-box buffer-API timing only. Own deterministic corpus (no lane imports).
 * Links frozen port lib + -lcompression. Medians over reps, MB/s + ratios.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>
#include <compression.h>
#include "lzmesh.h"

static uint64_t now_ns(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return (uint64_t)ts.tv_sec * 1000000000ULL + (uint64_t)ts.tv_nsec;
}
static int cmp64(const void *a, const void *b) {
    uint64_t x = *(const uint64_t *)a, y = *(const uint64_t *)b;
    return (x > y) - (x < y);
}
static uint64_t median(uint64_t *v, int n) {
    qsort(v, (size_t)n, sizeof *v, cmp64);
    return v[n / 2];
}

/* deterministic corpus */
static uint32_t rng_next(uint32_t *s) { *s = *s * 1103515245 + 12345; return (*s >> 16) & 0x7FFF; }
static void gen_input(uint8_t *b, size_t n, int fam, uint32_t seed) {
    uint32_t s = seed * 2654435761u + (uint32_t)fam * 40503u + 0x12345;
    static const char *words[] = { "the", "mesh", "block", "token", "stream",
        "Apple", "codec", "battery", "seed", "bytes", "encode", "decode" };
    size_t i = 0;
    switch (fam) {
    case 0: /* text */ {
        while (i < n) {
            const char *w = words[rng_next(&s) % 12];
            size_t wl = strlen(w);
            if (i + wl + 1 > n) break;
            memcpy(b + i, w, wl); i += wl; b[i++] = ' ';
        }
        while (i < n) b[i++] = ' ';
        break; }
    case 1: for (i = 0; i < n; i++) b[i] = (uint8_t)rng_next(&s); break; /* random */
    case 2: memset(b, 0, n); break; /* zeros */
    case 3: { /* runs */
        while (i < n) {
            uint8_t v = (uint8_t)rng_next(&s);
            size_t L = 1 + rng_next(&s) % 256;
            if (L > n - i) L = n - i;
            memset(b + i, v, L); i += L;
        }
        break; }
    case 4: { /* mixed: half text half random by 64B chunks */
        size_t p = 0;
        while (p < n) {
            size_t L = 64; if (L > n - p) L = n - p;
            if ((p / 64) % 2 == 0) {
                for (size_t j = 0; j < L; j++)
                    b[p + j] = (uint8_t)("etaoin shrdlu"[rng_next(&s) % 13]);
            } else for (size_t j = 0; j < L; j++) b[p + j] = (uint8_t)rng_next(&s);
            p += L;
        }
        break; }
    default: /* edge: alphabet 2 + sparse spikes */
        for (i = 0; i < n; i++) b[i] = (uint8_t)(rng_next(&s) % 2 ? 'A' : 'B');
        for (size_t k = 0; k < n / 128 + 1; k++) b[rng_next(&s) % (n ? n : 1)] = 0;
        break;
    }
}

#define WARM 5
#define REPS 15
static const char *FAMS[] = { "text", "random", "zeros", "runs", "mixed", "edge" };
static const size_t SIZES[] = { 1024, 16384, 65536, 262144 };
static const int LEVELS[] = { 0, 1, 5, 9 };
static const int SEEDS[] = { 0, 38, 76 };
static const int ALGS[] = { 0xE00, 0xE01, 0xE05, 0xE09 };

static double mbps(size_t nbytes, uint64_t med_ns) {
    if (!med_ns || !nbytes) return 0.0;
    return ((double)nbytes / ((double)med_ns / 1e9)) / 1e6;
}

int main(void) {
    /* scratch (reused steady-state, allocated once per level) */
    void *aesc[4], *pesc[4];
    for (int l = 0; l < 4; l++) {
        size_t n = compression_encode_scratch_buffer_size(ALGS[l]);
        aesc[l] = malloc(n ? n : 1);
        size_t m = lzmesh_encode_scratch_size(LEVELS[l]);
        pesc[l] = malloc(m ? m : 1);
    }
    size_t adn = compression_decode_scratch_buffer_size(COMPRESSION_LZMESH);
    size_t pdn = lzmesh_decode_scratch_size();
    void *adsc = malloc(adn ? adn : 1), *pdsc = malloc(pdn ? pdn : 1);
    printf("# enc_scratch apple: %zu %zu %zu %zu | port: %zu %zu %zu %zu | dec: %zu %zu\n",
        compression_encode_scratch_buffer_size(ALGS[0]),
        compression_encode_scratch_buffer_size(ALGS[1]),
        compression_encode_scratch_buffer_size(ALGS[2]),
        compression_encode_scratch_buffer_size(ALGS[3]),
        lzmesh_encode_scratch_size(0), lzmesh_encode_scratch_size(1),
        lzmesh_encode_scratch_size(5), lzmesh_encode_scratch_size(9), adn, pdn);

    size_t maxn = 262144, cap = maxn + (maxn >> 4) + 4096;
    uint8_t *src = malloc(maxn), *ab = malloc(cap), *pb = malloc(cap);
    uint8_t *dec = malloc(maxn ? maxn : 1);
    uint64_t t[REPS];

    printf("size\tfam\tlevel\ta_encB\tp_encB\tparity\ta_round\tp_round\ta_cross_on_p\t"
           "a_enc_ns\ta_dec_ns\tp_enc_ns\tp_dec_ns\t"
           "a_enc_MB\ta_dec_MB\tp_enc_MB\tp_dec_MB\tr_enc\tr_dec\n");
    for (unsigned si = 0; si < sizeof SIZES / sizeof *SIZES; si++)
    for (int fi = 0; fi < 6; fi++)
    for (unsigned li = 0; li < 4; li++)
    for (unsigned qi = 0; qi < 3; qi++) {
        size_t n = SIZES[si];
        int lv = LEVELS[li];
        /* inner iters scale small sizes above timer floor; identical both sides */
        int it = n <= 1024 ? 200 : n <= 16384 ? 20 : n <= 65536 ? 5 : 1;
        gen_input(src, n, fi, (uint32_t)SEEDS[qi]);
        /* apple enc */
        for (int w = 0; w < WARM; w++)
            for (int k = 0; k < it; k++)
                compression_encode_buffer(ab, cap, src, n, aesc[li], ALGS[li]);
        size_t aeb = 0;
        for (int r = 0; r < REPS; r++) {
            uint64_t t0 = now_ns();
            size_t m = 0;
            for (int k = 0; k < it; k++)
                m = compression_encode_buffer(ab, cap, src, n, aesc[li], ALGS[li]);
            t[r] = (now_ns() - t0) / (uint64_t)it; if (r == 0) aeb = m;
        }
        uint64_t a_enc = median(t, REPS);
        /* port enc */
        for (int w = 0; w < WARM; w++)
            for (int k = 0; k < it; k++)
                lzmesh_encode(pb, cap, src, n, pesc[li], lv);
        size_t peb = 0;
        for (int r = 0; r < REPS; r++) {
            uint64_t t0 = now_ns();
            size_t m = 0;
            for (int k = 0; k < it; k++)
                m = lzmesh_encode(pb, cap, src, n, pesc[li], lv);
            t[r] = (now_ns() - t0) / (uint64_t)it; if (r == 0) peb = m;
        }
        uint64_t p_enc = median(t, REPS);
        /* apple dec (own bytes) */
        for (int w = 0; w < WARM; w++)
            for (int k = 0; k < it; k++)
                compression_decode_buffer(dec, n, ab, aeb, adsc, COMPRESSION_LZMESH);
        for (int r = 0; r < REPS; r++) {
            uint64_t t0 = now_ns();
            for (int k = 0; k < it; k++)
                compression_decode_buffer(dec, n, ab, aeb, adsc, COMPRESSION_LZMESH);
            t[r] = (now_ns() - t0) / (uint64_t)it;
        }
        uint64_t a_dec = median(t, REPS);
        /* port dec (own bytes) */
        for (int w = 0; w < WARM; w++)
            for (int k = 0; k < it; k++)
                lzmesh_decode(dec, n, pb, peb, pdsc);
        for (int r = 0; r < REPS; r++) {
            uint64_t t0 = now_ns();
            for (int k = 0; k < it; k++)
                lzmesh_decode(dec, n, pb, peb, pdsc);
            t[r] = (now_ns() - t0) / (uint64_t)it;
        }
        uint64_t p_dec = median(t, REPS);
        /* validity (untimed) */
        int parity = (aeb == peb && !memcmp(ab, pb, aeb));
        size_t m1 = compression_decode_buffer(dec, n, ab, aeb, adsc, COMPRESSION_LZMESH);
        int a_round = (m1 == n && !memcmp(dec, src, n));
        size_t m2 = lzmesh_decode(dec, n, pb, peb, pdsc);
        int p_round = (m2 == n && !memcmp(dec, src, n));
        size_t m3 = peb ? compression_decode_buffer(dec, n, pb, peb, adsc, COMPRESSION_LZMESH) : 0;
        int a_cross = (peb && m3 == n && !memcmp(dec, src, n));
        double r_enc = (a_enc && p_enc) ? (double)a_enc / (double)p_enc : 0;
        double r_dec = (a_dec && p_dec) ? (double)a_dec / (double)p_dec : 0;
        printf("%zu\t%s\t%d\t%zu\t%zu\t%d\t%d\t%d\t%d\t%llu\t%llu\t%llu\t%llu\t"
               "%.1f\t%.1f\t%.1f\t%.1f\t%.3f\t%.3f\n",
            n, FAMS[fi], lv, aeb, peb, parity, a_round, p_round, a_cross,
            (unsigned long long)a_enc, (unsigned long long)a_dec,
            (unsigned long long)p_enc, (unsigned long long)p_dec,
            mbps(n, a_enc), mbps(n, a_dec), mbps(n, p_enc), mbps(n, p_dec),
            r_enc, r_dec);
        fflush(stdout);
    }
    return 0;
}
