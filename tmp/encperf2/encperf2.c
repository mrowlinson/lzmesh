/* encperf2 harness — own dlopen probe, user-space timers only.
 * build: cc -O2 -o encperf2 encperf2.c -ldl
 * run: ./encperf2 > encperf2_raw.csv 2> encperf2.log
 * no Apple headers included; dlsym by name.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <dlfcn.h>
#include <time.h>

typedef int compression_algorithm;
typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm);
typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm);
typedef size_t (*sz_fn)(compression_algorithm);

static uint64_t now_ns(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return (uint64_t)ts.tv_sec * 1000000000ull + (uint64_t)ts.tv_nsec;
}

/* deterministic xorshift64 */
static uint64_t rng_state = 0x243F6A8885A308D3ull;
static uint64_t xr(void) {
    uint64_t x = rng_state;
    x ^= x >> 12; x ^= x << 25; x ^= x >> 27;
    rng_state = x;
    return x * 0x2545F4914F6CDD1Dull;
}

static void gen_Z(uint8_t *p, size_t n) { memset(p, 0, n); }

static void gen_R(uint8_t *p, size_t n) {
    rng_state = 0x9E3779B97F4A7C15ull ^ (uint64_t)n;
    for (size_t i = 0; i < n; i++) p[i] = (uint8_t)(xr() >> 56);
}

/* text-like: 64-symbol alphabet, word structure, periodic reuse + 5% noise */
static void gen_T(uint8_t *p, size_t n) {
    static const char *words[] = {
        "the ","quick ","brown ","fox ","jumps ","over ","lazy ","dog ","lorem ","ipsum ",
        "dolor ","sit ","amet ","compression ","block ","token ","distance ","match ","huffman ",
        "encoder ","decoder ","apple ","silicon ","buffer ","stream ","cache ","memory ","speed ",
        "ratio ","level ","search ","hash ","table ","window ","scratch ","lane ","bit ","byte "
    };
    const int nw = (int)(sizeof(words)/sizeof(words[0]));
    /* build base paragraph ~4KB by cycling words */
    size_t pos = 0;
    int wi = 0;
    rng_state = 0xB16B00B5B16B00B5ull ^ (uint64_t)n;
    /* first fill deterministically with word cycles */
    while (pos < n) {
        const char *w = words[wi % nw];
        size_t wl = strlen(w);
        /* every ~7 words inject period number to break perfect periodicity */
        for (size_t k = 0; k < wl && pos < n; k++) p[pos++] = (uint8_t)w[k];
        wi++;
        if ((wi % 37) == 0 && pos < n) p[pos++] = (uint8_t)('0' + (wi % 10));
        if ((wi % 11) == 0 && pos + 1 < n) { p[pos++] = '.'; p[pos++] = ' '; }
    }
    /* 5% noise mutations */
    rng_state = 0xD1B54A32D192ED03ull ^ (uint64_t)n;
    for (size_t i = 0; i < n; i++) {
        if ((xr() % 100) < 5) p[i] = (uint8_t)(32 + (xr() % 95));
    }
}

static int cmp_u64(const void *a, const void *b) {
    uint64_t x = *(const uint64_t*)a, y = *(const uint64_t*)b;
    if (x < y) return -1; if (x > y) return 1; return 0;
}
static uint64_t median_u64(uint64_t *v, int n) {
    qsort(v, (size_t)n, sizeof(uint64_t), cmp_u64);
    if (n & 1) return v[n/2];
    return (v[n/2-1] + v[n/2]) / 2;
}
static uint64_t pct_u64(uint64_t *v, int n, double q) {
    qsort(v, (size_t)n, sizeof(uint64_t), cmp_u64);
    int idx = (int)(q * (n - 1) + 0.5);
    if (idx < 0) idx = 0; if (idx >= n) idx = n - 1;
    return v[idx];
}

int main(void) {
    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen fail: %s\n", dlerror()); return 2; }
    enc_fn enc = (enc_fn)dlsym(h, "compression_encode_buffer");
    dec_fn dec = (dec_fn)dlsym(h, "compression_decode_buffer");
    sz_fn encsz = (sz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
    sz_fn decsz = (sz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
    if (!enc || !dec || !encsz || !decsz) { fprintf(stderr, "dlsym fail\n"); return 2; }

    const int levels[4] = {0xE00, 0xE01, 0xE05, 0xE09};
    const char *lnames[4] = {"E00","E01","E05","E09"};
    const size_t sizes[8] = {1024,4096,16384,65536,262144,1048576,4194304,16777216};
    const char *anames[3] = {"Z","T","R"};

    for (int li = 0; li < 4; li++) {
        fprintf(stderr, "level %s enc_scratch=%zu dec_scratch=%zu\n",
            lnames[li], encsz(levels[li]), decsz(levels[li]));
    }

    /* scratch: allocate max across levels once, reuse */
    size_t maxenc = 0, maxdec = 0;
    for (int li = 0; li < 4; li++) {
        size_t e = encsz(levels[li]), d = decsz(levels[li]);
        if (e > maxenc) maxenc = e;
        if (d > maxdec) maxdec = d;
    }
    void *enc_scratch = malloc(maxenc ? maxenc : 1);
    void *dec_scratch = malloc(maxdec ? maxdec : 1);
    if (!enc_scratch || !dec_scratch) { fprintf(stderr, "scratch malloc fail\n"); return 2; }

    /* buffers sized for 16M */
    size_t maxn = sizes[7];
    uint8_t *in = malloc(maxn);
    uint8_t *cb = malloc(maxn + 65536 + 64);
    uint8_t *out = malloc(maxn);
    uint64_t *ts = malloc(sizeof(uint64_t) * 256);
    if (!in || !cb || !out || !ts) { fprintf(stderr, "buf malloc fail\n"); return 2; }

    printf("level,size,alpha,enc_bytes,ratio,enc_ns_med,enc_ns_p50,enc_ns_p99,enc_MBps,dec_ns_med,dec_MBps,E_D_ratio,reps,roundtrip_ok\n");
    fflush(stdout);

    for (int si = 0; si < 8; si++) {
        size_t n = sizes[si];
        int reps = (n < 65536) ? 100 : (n <= 1048576) ? 30 : (n <= 4194304) ? 10 : 5;
        if (n <= 4096) reps = 200;
        for (int ai = 0; ai < 3; ai++) {
            /* generate */
            if (ai == 0) gen_Z(in, n);
            else if (ai == 1) gen_T(in, n);
            else gen_R(in, n);
            for (int li = 0; li < 4; li++) {
                int lv = levels[li];
                size_t dstcap = n + 65536 + 16;
                /* warmup */
                for (int w = 0; w < 3; w++)
                    enc(cb, dstcap, in, n, enc_scratch, lv);
                /* encode timing */
                size_t enc_bytes = 0;
                for (int r = 0; r < reps; r++) {
                    uint64_t t0 = now_ns();
                    enc_bytes = enc(cb, dstcap, in, n, enc_scratch, lv);
                    uint64_t t1 = now_ns();
                    ts[r] = t1 - t0;
                    if (enc_bytes == 0) break;
                }
                if (enc_bytes == 0) {
                    printf("%s,%zu,%s,0,0,0,0,0,0,0,0,0,%d,ENCFAIL\n",
                        lnames[li], n, anames[ai], reps);
                    fflush(stdout);
                    continue;
                }
                uint64_t emed = median_u64(ts, reps);
                /* copy for pct (median sorts in place, re-sort ok) */
                uint64_t ep50 = pct_u64(ts, reps, 0.50);
                uint64_t ep99 = pct_u64(ts, reps, 0.99);
                double encMBps = (emed == 0) ? 0.0 : ((double)n / 1048576.0) / ((double)emed / 1e9);

                /* decode timing (decode with same level id; decoder ignores level but pass through) */
                for (int w = 0; w < 3; w++)
                    dec(out, n, cb, enc_bytes, dec_scratch, lv);
                size_t dec_bytes = 0;
                for (int r = 0; r < reps; r++) {
                    uint64_t t0 = now_ns();
                    dec_bytes = dec(out, n, cb, enc_bytes, dec_scratch, lv);
                    uint64_t t1 = now_ns();
                    ts[r] = t1 - t0;
                    if (dec_bytes == 0) break;
                }
                uint64_t dmed = 0;
                double decMBps = 0.0;
                int ok = 0;
                if (dec_bytes != 0) {
                    dmed = median_u64(ts, reps);
                    decMBps = (dmed == 0) ? 0.0 : ((double)n / 1048576.0) / ((double)dmed / 1e9);
                    ok = (dec_bytes == n && memcmp(in, out, n) == 0) ? 1 : 0;
                }
                double ratio = (double)enc_bytes / (double)n;
                double edr = (decMBps > 0 && encMBps > 0) ? (encMBps / decMBps) : 0.0;
                /* for decode-fail cases still report */
                if (dec_bytes == 0) {
                    printf("%s,%zu,%s,%zu,%.4f,%llu,%llu,%llu,%.2f,0,0,0,%d,DECFAIL\n",
                        lnames[li], n, anames[ai], enc_bytes, ratio,
                        (unsigned long long)emed, (unsigned long long)ep50,
                        (unsigned long long)ep99, encMBps, reps);
                } else {
                    printf("%s,%zu,%s,%zu,%.4f,%llu,%llu,%llu,%.2f,%llu,%.2f,%.4f,%d,%s\n",
                        lnames[li], n, anames[ai], enc_bytes, ratio,
                        (unsigned long long)emed, (unsigned long long)ep50,
                        (unsigned long long)ep99, encMBps,
                        (unsigned long long)dmed, decMBps, edr, reps,
                        ok ? "OK" : "MISMATCH");
                }
                fflush(stdout);
                fprintf(stderr, "done %s %zu %s enc=%zu ratio=%.3f encMBps=%.1f decMBps=%.1f ok=%d\n",
                    lnames[li], n, anames[ai], enc_bytes, ratio, encMBps, decMBps, ok);
            }
        }
    }
    free(in); free(cb); free(out); free(ts);
    free(enc_scratch); free(dec_scratch);
    dlclose(h);
    return 0;
}
