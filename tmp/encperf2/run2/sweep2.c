/* sweep2 — dense sweeps for encperf2. Own dlopen probe, user timers only.
 * A: block-split dense (T/E05, 8-12K,28-36K,70-90K step 1K) + block walk.
 * B: hash-step dense (T, E00/E05/E09, sizes around 2^k-1, k=10..17) + output FNV.
 * C: latency tails (1K T all levels, 2000 reps) + NULL vs provided scratch (1M T E05).
 * D: looped decode small sizes (Z/T/R 1K/4K/16K E05 streams, 200 decodes/timing).
 * Block walk grammar: from KICKOFF (allowed read): 00->5+u32le[1], 01->10+u16le[7], FF end.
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
static uint64_t rng_state;
static uint64_t xr(void) {
    uint64_t x = rng_state;
    x ^= x >> 12; x ^= x << 25; x ^= x >> 27;
    rng_state = x;
    return x * 0x2545F4914F6CDD1Dull;
}
static void gen_T(uint8_t *p, size_t n) {
    static const char *words[] = {
        "the ","quick ","brown ","fox ","jumps ","over ","lazy ","dog ","lorem ","ipsum ",
        "dolor ","sit ","amet ","compression ","block ","token ","distance ","match ","huffman ",
        "encoder ","decoder ","apple ","silicon ","buffer ","stream ","cache ","memory ","speed ",
        "ratio ","level ","search ","hash ","table ","window ","scratch ","lane ","bit ","byte "
    };
    const int nw = (int)(sizeof(words)/sizeof(words[0]));
    size_t pos = 0; int wi = 0;
    while (pos < n) {
        const char *w = words[wi % nw];
        size_t wl = strlen(w);
        for (size_t k = 0; k < wl && pos < n; k++) p[pos++] = (uint8_t)w[k];
        wi++;
        if ((wi % 37) == 0 && pos < n) p[pos++] = (uint8_t)('0' + (wi % 10));
        if ((wi % 11) == 0 && pos + 1 < n) { p[pos++] = '.'; p[pos++] = ' '; }
    }
    rng_state = 0xD1B54A32D192ED03ull ^ (uint64_t)n;
    for (size_t i = 0; i < n; i++)
        if ((xr() % 100) < 5) p[i] = (uint8_t)(32 + (xr() % 95));
}
static void gen_R(uint8_t *p, size_t n) {
    rng_state = 0x9E3779B97F4A7C15ull ^ (uint64_t)n;
    for (size_t i = 0; i < n; i++) p[i] = (uint8_t)(xr() >> 56);
}
static uint64_t fnv(const uint8_t *p, size_t n) {
    uint64_t h = 0xcbf29ce484222325ull;
    for (size_t i = 0; i < n; i++) { h ^= p[i]; h *= 0x100000001b3ull; }
    return h;
}
static int cmp_u64(const void *a, const void *b) {
    uint64_t x = *(const uint64_t*)a, y = *(const uint64_t*)b;
    return (x < y) ? -1 : (x > y);
}
/* walk blocks; returns #blocks, sets *ok, *rawsum */
static int walk(const uint8_t *s, size_t len, size_t *rawsum, int *ok) {
    size_t pos = 0; int nb = 0; size_t rs = 0; *ok = 0;
    while (pos < len) {
        uint8_t t = s[pos];
        if (t == 0xFF) { if (pos == len - 1) *ok = 1; pos++; break; }
        else if (t == 0x00) {
            if (pos + 5 > len) return nb;
            uint32_t r = (uint32_t)s[pos+1] | ((uint32_t)s[pos+2]<<8) |
                         ((uint32_t)s[pos+3]<<16) | ((uint32_t)s[pos+4]<<24);
            rs += r; pos += 5 + r; nb++;
        } else if (t == 0x01) {
            if (pos + 9 > len) return nb;
            uint32_t r = (uint32_t)s[pos+1] | ((uint32_t)s[pos+2]<<8) |
                         ((uint32_t)s[pos+3]<<16) | ((uint32_t)s[pos+4]<<24);
            uint32_t fo = (uint32_t)s[pos+7] | ((uint32_t)s[pos+8]<<8);
            rs += r; pos += fo + 10; nb++;
        } else return nb;
        if (nb > 100000) return nb;
    }
    *rawsum = rs;
    return nb;
}

static enc_fn enc; static dec_fn dec;

int main(void) {
    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) return 2;
    enc = (enc_fn)dlsym(h, "compression_encode_buffer");
    dec = (dec_fn)dlsym(h, "compression_decode_buffer");
    sz_fn encsz = (sz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
    sz_fn decsz = (sz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
    if (!enc || !dec || !encsz || !decsz) return 2;

    uint8_t *in = malloc(1048576 + 1024);
    uint8_t *cb = malloc(1048576 + 131072);
    uint8_t *out = malloc(1048576 + 1024);
    void *es = malloc(encsz(0xE09));
    void *ds = malloc(decsz(0xE05));
    uint64_t *ts = malloc(sizeof(uint64_t) * 2048);
    if (!in || !cb || !out || !es || !ds || !ts) return 2;

    /* A: block-split dense */
    printf("A:sweep,size,enc_bytes,nblocks,walk_ok,rawsum,enc_ns_med,enc_ns_min,reps\n");
    {
        size_t ranges[][2] = {{8192,12288},{28672,36864},{71680,92160}};
        for (int r = 0; r < 3; r++) {
            for (size_t n = ranges[r][0]; n <= ranges[r][1]; n += 1024) {
                gen_T(in, n);
                int reps = 20;
                size_t dstcap = n + 65536 + 16;
                for (int w = 0; w < 3; w++) enc(cb, dstcap, in, n, es, 0xE05);
                size_t eb = 0;
                for (int i = 0; i < reps; i++) {
                    uint64_t t0 = now_ns();
                    eb = enc(cb, dstcap, in, n, es, 0xE05);
                    ts[i] = now_ns() - t0;
                }
                qsort(ts, reps, sizeof(uint64_t), cmp_u64);
                size_t rs = 0; int ok = 0;
                int nb = walk(cb, eb, &rs, &ok);
                printf("A:sweep,%zu,%zu,%d,%d,%zu,%llu,%llu,%d\n",
                    n, eb, nb, ok, rs,
                    (unsigned long long)ts[reps/2], (unsigned long long)ts[0], reps);
                fflush(stdout);
            }
        }
    }
    /* B: hash steps */
    printf("B:sweep,level,size,enc_bytes,fnv16,enc_ns_med,enc_ns_min,ratio,reps\n");
    {
        const int lv[3] = {0xE00, 0xE05, 0xE09};
        const char *ln[3] = {"E00","E05","E09"};
        for (int k = 10; k <= 17; k++) {
            size_t base = (size_t)1 << k;
            size_t pts[3] = {base - 3, base - 1, base + 127};
            if (base == 1024) pts[0] = 1021;
            for (int p = 0; p < 3; p++) {
                size_t n = pts[p];
                gen_T(in, n);
                for (int li = 0; li < 3; li++) {
                    int reps = 30;
                    size_t dstcap = n + 65536 + 16;
                    for (int w = 0; w < 3; w++) enc(cb, dstcap, in, n, es, lv[li]);
                    size_t eb = 0;
                    for (int i = 0; i < reps; i++) {
                        uint64_t t0 = now_ns();
                        eb = enc(cb, dstcap, in, n, es, lv[li]);
                        ts[i] = now_ns() - t0;
                    }
                    qsort(ts, reps, sizeof(uint64_t), cmp_u64);
                    printf("B:sweep,%s,%zu,%zu,%016llx,%llu,%llu,%.4f,%d\n",
                        ln[li], n, eb, (unsigned long long)(fnv(cb, eb) & 0xffffffffffffffffull),
                        (unsigned long long)ts[reps/2], (unsigned long long)ts[0],
                        (double)eb / (double)n, reps);
                    fflush(stdout);
                }
            }
        }
    }
    /* C1: latency tails 1K T */
    printf("C:lat,level,alpha,size,min_ns,p50_ns,p99_ns,max_ns,reps\n");
    {
        const int lv[4] = {0xE00, 0xE01, 0xE05, 0xE09};
        const char *ln[4] = {"E00","E01","E05","E09"};
        for (int li = 0; li < 4; li++) {
            size_t n = 1024;
            gen_T(in, n);
            int reps = 2000;
            size_t dstcap = n + 65536 + 16;
            for (int w = 0; w < 10; w++) enc(cb, dstcap, in, n, es, lv[li]);
            for (int i = 0; i < reps; i++) {
                uint64_t t0 = now_ns();
                enc(cb, dstcap, in, n, es, lv[li]);
                ts[i] = now_ns() - t0;
            }
            qsort(ts, reps, sizeof(uint64_t), cmp_u64);
            printf("C:lat,%s,T,%zu,%llu,%llu,%llu,%llu,%d\n", ln[li], n,
                (unsigned long long)ts[0], (unsigned long long)ts[reps/2],
                (unsigned long long)ts[(int)(reps*0.99)], (unsigned long long)ts[reps-1], reps);
            fflush(stdout);
        }
    }
    /* C2: NULL vs provided scratch, 1M T E05, interleaved A/B */
    printf("C:scratch,mode,enc_ns_med,enc_ns_min,enc_bytes,reps\n");
    {
        size_t n = 1048576;
        gen_T(in, n);
        size_t dstcap = n + 65536 + 16;
        int reps = 30;
        uint64_t *a = malloc(sizeof(uint64_t)*reps), *b = malloc(sizeof(uint64_t)*reps);
        size_t eba = 0, ebb = 0;
        for (int w = 0; w < 3; w++) { enc(cb, dstcap, in, n, es, 0xE05); enc(cb, dstcap, in, n, NULL, 0xE05); }
        for (int i = 0; i < reps; i++) {
            uint64_t t0 = now_ns(); eba = enc(cb, dstcap, in, n, es, 0xE05); a[i] = now_ns() - t0;
            t0 = now_ns(); ebb = enc(cb, dstcap, in, n, NULL, 0xE05); b[i] = now_ns() - t0;
        }
        qsort(a, reps, sizeof(uint64_t), cmp_u64);
        qsort(b, reps, sizeof(uint64_t), cmp_u64);
        printf("C:scratch,provided,%llu,%llu,%zu,%d\n",
            (unsigned long long)a[reps/2], (unsigned long long)a[0], eba, reps);
        printf("C:scratch,NULL,%llu,%llu,%zu,%d\n",
            (unsigned long long)b[reps/2], (unsigned long long)b[0], ebb, reps);
        fflush(stdout);
        free(a); free(b);
    }
    /* C3: thermal/drift check — 1M T E05 at session end vs start */
    printf("C:drift,when,enc_ns_med,enc_bytes,reps\n");
    {
        /* start sample already covered by interleaved run above; take end sample now */
        size_t n = 1048576;
        gen_T(in, n);
        size_t dstcap = n + 65536 + 16;
        int reps = 30;
        size_t eb = 0;
        for (int i = 0; i < reps; i++) {
            uint64_t t0 = now_ns();
            eb = enc(cb, dstcap, in, n, es, 0xE05);
            ts[i] = now_ns() - t0;
        }
        qsort(ts, reps, sizeof(uint64_t), cmp_u64);
        printf("C:drift,end,%llu,%zu,%d\n", (unsigned long long)ts[reps/2], eb, reps);
        fflush(stdout);
    }
    /* D: looped decode small sizes */
    printf("D:dec,alpha,size,stream_bytes,ns_per_dec,loop,reps\n");
    {
        size_t sizes[3] = {1024, 4096, 16384};
        for (int ai = 0; ai < 3; ai++) {
            for (int si = 0; si < 3; si++) {
                size_t n = sizes[si];
                if (ai == 0) memset(in, 0, n);
                else if (ai == 1) gen_T(in, n);
                else gen_R(in, n);
                size_t dstcap = n + 65536 + 16;
                size_t eb = enc(cb, dstcap, in, n, es, 0xE05);
                size_t db = dec(out, n, cb, eb, ds, 0xE05);
                if (db != n || memcmp(in, out, n)) {
                    printf("D:dec,%s,%zu,%zu,ROUNDTRIP_FAIL,0,0\n",
                        ai==0?"Z":ai==1?"T":"R", n, eb);
                    continue;
                }
                int loop = 200, reps = 15;
                for (int i = 0; i < reps; i++) {
                    uint64_t t0 = now_ns();
                    for (int k = 0; k < loop; k++) dec(out, n, cb, eb, ds, 0xE05);
                    ts[i] = (now_ns() - t0) / loop;
                }
                qsort(ts, reps, sizeof(uint64_t), cmp_u64);
                printf("D:dec,%s,%zu,%zu,%llu,%d,%d\n",
                    ai==0?"Z":ai==1?"T":"R", n, eb,
                    (unsigned long long)ts[reps/2], loop, reps);
                fflush(stdout);
            }
        }
    }
    free(in); free(cb); free(out); free(ts);
    return 0;
}
