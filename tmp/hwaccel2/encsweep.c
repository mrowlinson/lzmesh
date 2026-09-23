/* encsweep.c — U-HW2 encode-side time profile (own harness, clean-room)
 * Times compression_encode_buffer over 1KB..8MB x L1/L5/L9.
 * Corpus: deterministic text-like (lorem repeated) + zeros + random selectable.
 * Build: xcrun clang -O2 -o encsweep encsweep.c -lcompression
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
#define SEL_L1 ((compression_algorithm)0xE01)
#define SEL_L5 ((compression_algorithm)0xE05)
#define SEL_L9 ((compression_algorithm)0xE09)

static uint64_t now_ns(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return (uint64_t)ts.tv_sec * 1000000000u + (uint64_t)ts.tv_nsec;
}

static const char *lorem =
    "Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor "
    "incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud "
    "exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure "
    "dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. "
    "Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt. ";

static void fill_text(uint8_t *p, size_t n) {
    size_t L = strlen(lorem);
    for (size_t i = 0; i < n; i++) p[i] = (uint8_t)lorem[i % L];
}
static uint64_t rng_state = 0x123456789abcdefULL;
static uint64_t xorshift64(void) {
    uint64_t x = rng_state;
    x ^= x << 13; x ^= x >> 7; x ^= x << 17;
    rng_state = x;
    return x;
}
static void fill_random(uint8_t *p, size_t n) {
    rng_state = 0x123456789abcdefULL ^ (uint64_t)n;
    for (size_t i = 0; i < n; i++) p[i] = (uint8_t)(xorshift64() >> 33);
}
static void fill_alpha4(uint8_t *p, size_t n) {
    rng_state = 0xdeadbeef ^ (uint64_t)n;
    for (size_t i = 0; i < n; i++) p[i] = (uint8_t)('A' + (xorshift64() >> 33) % 4);
}
static void fill_mixed(uint8_t *p, size_t n) {
    fill_text(p, n);
    rng_state = 0xcafef00d ^ (uint64_t)n;
    for (size_t i = 0; i < n; i++)
        if ((xorshift64() >> 33) % 100 < 5) p[i] = (uint8_t)(xorshift64() >> 41);
}

static int cmp_u64(const void *a, const void *b) {
    uint64_t x = *(const uint64_t *)a, y = *(const uint64_t *)b;
    return (x > y) - (x < y);
}

int main(int argc, char **argv) {
    const char *corpus = (argc > 1) ? argv[1] : "text"; // text|zeros|random|alpha4|mixed
    size_t sizes[] = {1024, 2048, 4096, 8192, 16384, 32768, 65536, 131072,
                      262144, 524288, 1048576, 2097152, 4194304, 8388608};
    size_t fines[64]; int nfine = 0;
    if (argc > 2) { // comma-separated sizes override
        const char *s = argv[2]; char *e;
        while (*s && nfine < 64) { fines[nfine++] = strtoull(s, &e, 0); s = (*e==',')?e+1:e; }
    }
    size_t *sz = nfine ? fines : sizes;
    compression_algorithm sels[] = {SEL_L1, SEL_L5, SEL_L9};
    const char *selnames[] = {"L1(0xE01)", "L5(0xE05)", "L9(0xE09)"};
    int nsizes = nfine ? nfine : (int)(sizeof sizes / sizeof sizes[0]);

    printf("# corpus=%s host build=", corpus);
    fflush(stdout);
    system("sw_vers -buildVersion 2>/dev/null | tr -d '\\n'");
    printf(" dec_scratch=%zu enc_scratch=%zu\n",
        compression_decode_scratch_buffer_size(COMPRESSION_LZMESH),
        compression_encode_scratch_buffer_size(COMPRESSION_LZMESH));
    printf("# size level enc_bytes ratio ns_med ns_per_byte trials\n");

    size_t maxn = 0;
    for (int i = 0; i < nsizes; i++) if (sz[i] > maxn) maxn = sz[i];
    uint8_t *in = malloc(maxn);
    uint8_t *enc = malloc(maxn + 65536 + 16);
    if (!in || !enc) { fprintf(stderr, "malloc fail\n"); return 1; }

    for (int si = 0; si < nsizes; si++) {
        size_t n = sz[si];
        if (!strcmp(corpus, "zeros")) memset(in, 'A', n);
        else if (!strcmp(corpus, "random")) fill_random(in, n);
        else if (!strcmp(corpus, "alpha4")) fill_alpha4(in, n);
        else if (!strcmp(corpus, "mixed")) fill_mixed(in, n);
        else fill_text(in, n);
        for (int li = 0; li < 3; li++) {
            // warmup
            size_t e0 = compression_encode_buffer(enc, n + 65536, in, n, NULL, sels[li]);
            if (e0 == 0) {
                printf("%zu %s 0 0 0 0 0 # ENCODE-FAIL\n", n, selnames[li]);
                continue;
            }
            int trials = (n <= 65536) ? 21 : (n <= 1048576) ? 7 : 3;
            uint64_t *ts = malloc(sizeof(uint64_t) * (size_t)trials);
            size_t ebytes = e0;
            for (int t = 0; t < trials; t++) {
                uint64_t t0 = now_ns();
                size_t e = compression_encode_buffer(enc, n + 65536, in, n, NULL, sels[li]);
                uint64_t t1 = now_ns();
                ts[t] = t1 - t0;
                ebytes = e;
            }
            qsort(ts, (size_t)trials, sizeof(uint64_t), cmp_u64);
            uint64_t med = ts[trials / 2];
            double perb = (double)med / (double)n;
            double ratio = (double)ebytes / (double)n;
            printf("%zu %s %zu %.4f %llu %.2f %d\n", n, selnames[li], ebytes,
                   ratio, (unsigned long long)med, perb, trials);
            fflush(stdout);
            free(ts);
        }
    }
    free(in); free(enc);
    return 0;
}
