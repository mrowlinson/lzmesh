/* confirm — follow-up probes (post-hoc, not in predictions deck).
 * T1: random 16M decode, levels interleaved forward/reverse rounds (run-order test).
 * T2: zeros 16M E05 tight (9 iters, all samples).
 * T3: text E05 1M vs 16M same-session (dip check).
 */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

typedef size_t (*enc_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, int);
typedef size_t (*dec_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, int);

static uint64_t rng_state;
static uint64_t rng_next(void) {
    uint64_t x = rng_state;
    x ^= x >> 12; x ^= x << 25; x ^= x >> 27;
    rng_state = x;
    return x * 0x2545F4914F6CDD1DULL;
}
static void gen_random(uint8_t *b, size_t n, uint64_t seed) {
    rng_state = seed;
    size_t i = 0;
    while (i + 8 <= n) { uint64_t v = rng_next(); memcpy(b + i, &v, 8); i += 8; }
    if (i < n) { uint64_t v = rng_next(); memcpy(b + i, &v, n - i); }
}
static const char *WORDS[] = {
    "the","quick","brown","fox","jumps","over","lazy","dog","apple","codec",
    "stream","block","token","distance","length","window","scratch","buffer",
    "encode","decode","huffman","match","literal","entropy","parser","lazy",
    "header","footer","lane","substream","payload","offset","header","table",
    "compress","decompress","algorithm","throughput","latency","measure","probe",
    "black","white","red","green","blue","seven","eight","nine","zero","north"
};
#define NWORDS (sizeof WORDS / sizeof WORDS[0])
static void gen_text(uint8_t *b, size_t n) {
    size_t pos = 0;
    unsigned long lineno = 0, w = 0;
    while (pos < n) {
        char line[256];
        int L = snprintf(line, sizeof line, "%06lu ", lineno);
        int nw = 6 + (int)(lineno % 9);
        for (int i = 0; i < nw; i++)
            L += snprintf(line + L, sizeof line - (size_t)L, "%s%c",
                           WORDS[(w + i * 7 + lineno) % NWORDS], (i == nw - 1) ? '\n' : ' ');
        w += 3; lineno++;
        size_t take = (size_t)L < n - pos ? (size_t)L : n - pos;
        memcpy(b + pos, line, take);
        pos += take;
    }
}
static uint64_t now_ns(void) {
    struct timespec t;
    clock_gettime(CLOCK_MONOTONIC, &t);
    return (uint64_t)t.tv_sec * 1000000000ULL + (uint64_t)t.tv_nsec;
}
static int cmp_u64(const void *a, const void *b) {
    uint64_t x = *(const uint64_t *)a, y = *(const uint64_t *)b;
    return (x > y) - (x < y);
}

int main(void) {
    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen fail\n"); return 2; }
    enc_fn enc = (enc_fn)dlsym(h, "compression_encode_buffer");
    dec_fn dec = (dec_fn)dlsym(h, "compression_decode_buffer");

    /* T1 */
    {
        size_t n = 16777216;
        uint8_t *in = malloc(n), *cb = malloc(n + 64), *out = malloc(n);
        gen_random(in, n, 0x123456789ABCDEFULL);
        static const int FWD[] = {0xE00, 0xE01, 0xE05, 0xE09};
        static const int REV[] = {0xE09, 0xE05, 0xE01, 0xE00};
        printf("T1-random16M: round,level,enc_size,dec_ns_med5,MBps\n");
        for (int r = 0; r < 6; r++) {
            const int *ord = (r & 1) ? REV : FWD;
            for (int k = 0; k < 4; k++) {
                int lv = ord[k];
                size_t e = enc(cb, n + 64, in, n, NULL, lv);
                uint64_t v[5];
                for (int i = 0; i < 5; i++) {
                    uint64_t t = now_ns();
                    dec(out, n, cb, e, NULL, lv);
                    v[i] = now_ns() - t;
                }
                qsort(v, 5, sizeof *v, cmp_u64);
                printf("T1,%d,0x%X,%zu,%llu,%.1f\n", r, lv, e,
                       (unsigned long long)v[2], (double)n * 1000.0 / (double)v[2]);
            }
        }
        free(in); free(cb); free(out);
    }
    /* T2 */
    {
        size_t n = 16777216;
        uint8_t *in = calloc(1, n), *cb = malloc(n + 64), *out = malloc(n);
        size_t e = enc(cb, n + 64, in, n, NULL, 0xE05);
        printf("T2-zeros16M-E05: enc_size=%zu samples_ns=", e);
        uint64_t v[9];
        for (int i = 0; i < 9; i++) {
            uint64_t t = now_ns();
            dec(out, n, cb, e, NULL, 0xE05);
            v[i] = now_ns() - t;
            printf("%llu%c", (unsigned long long)v[i], i < 8 ? ',' : '\n');
        }
        qsort(v, 9, sizeof *v, cmp_u64);
        printf("T2 median=%llu MBps=%.1f verify=%d\n",
               (unsigned long long)v[4], (double)n * 1000.0 / (double)v[4],
               memcmp(in, out, n) == 0);
        free(in); free(cb); free(out);
    }
    /* T3 */
    {
        static const size_t NS[] = {1048576, 16777216};
        for (int s = 0; s < 2; s++) {
            size_t n = NS[s];
            uint8_t *in = malloc(n), *cb = malloc(n + 64), *out = malloc(n);
            gen_text(in, n);
            size_t e = enc(cb, n + 64, in, n, NULL, 0xE05);
            printf("T3-text%zu-E05: enc_size=%zu samples_ns=", n, e);
            uint64_t v[9];
            for (int i = 0; i < 9; i++) {
                uint64_t t = now_ns();
                dec(out, n, cb, e, NULL, 0xE05);
                v[i] = now_ns() - t;
                printf("%llu%c", (unsigned long long)v[i], i < 8 ? ',' : '\n');
            }
            qsort(v, 9, sizeof *v, cmp_u64);
            printf("T3 n=%zu median=%llu MBps=%.1f verify=%d\n",
                   n, (unsigned long long)v[4], (double)n * 1000.0 / (double)v[4],
                   memcmp(in, out, n) == 0);
            free(in); free(cb); free(out);
        }
    }
    dlclose(h);
    return 0;
}
