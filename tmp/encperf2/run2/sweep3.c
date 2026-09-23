/* sweep3 — (a) first-split localization 36K-72K step 2K T/E05 + walk;
 * (b) hard-text H alphabet (2000-word vocab, 20% noise) x sizes x levels.
 * Own dlopen probe, user timers only.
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
/* hard text: big vocab, no periodic structure, 20% noise */
static void gen_H(uint8_t *p, size_t n) {
    /* build vocab of 2000 words */
    static char vocab[2000][14];
    static int vlen[2000];
    static int built = 0;
    if (!built) {
        rng_state = 0xC0FFEE11C0FFEE11ull;
        for (int w = 0; w < 2000; w++) {
            int L = 2 + (int)(xr() % 11);
            vlen[w] = L;
            for (int k = 0; k < L; k++) vocab[w][k] = (char)('a' + (xr() % 26));
            vocab[w][L] = '\0';
        }
        built = 1;
    }
    rng_state = 0x8A00000000000000ull ^ (uint64_t)n;
    size_t pos = 0;
    while (pos < n) {
        int w = (int)(xr() % 2000);
        for (int k = 0; k < vlen[w] && pos < n; k++) {
            char c = vocab[w][k];
            if ((xr() % 100) < 20) c = (char)(32 + (xr() % 95));
            p[pos++] = (uint8_t)c;
        }
        if (pos < n) p[pos++] = ' ';
    }
}
static int cmp_u64(const void *a, const void *b) {
    uint64_t x = *(const uint64_t*)a, y = *(const uint64_t*)b;
    return (x < y) ? -1 : (x > y);
}
static int walk(const uint8_t *s, size_t len, size_t *rawsum, int *ok, size_t *firstraw) {
    size_t pos = 0; int nb = 0; size_t rs = 0; *ok = 0; *firstraw = 0;
    while (pos < len) {
        uint8_t t = s[pos];
        if (t == 0xFF) { if (pos == len - 1) *ok = 1; pos++; break; }
        else if (t == 0x00) {
            if (pos + 5 > len) return nb;
            uint32_t r = (uint32_t)s[pos+1] | ((uint32_t)s[pos+2]<<8) |
                         ((uint32_t)s[pos+3]<<16) | ((uint32_t)s[pos+4]<<24);
            if (nb == 0) *firstraw = r;
            rs += r; pos += 5 + r; nb++;
        } else if (t == 0x01) {
            if (pos + 9 > len) return nb;
            uint32_t r = (uint32_t)s[pos+1] | ((uint32_t)s[pos+2]<<8) |
                         ((uint32_t)s[pos+3]<<16) | ((uint32_t)s[pos+4]<<24);
            uint32_t fo = (uint32_t)s[pos+7] | ((uint32_t)s[pos+8]<<8);
            if (nb == 0) *firstraw = r;
            rs += r; pos += fo + 10; nb++;
        } else return nb;
        if (nb > 100000) return nb;
    }
    *rawsum = rs;
    return nb;
}

int main(void) {
    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) return 2;
    enc_fn enc = (enc_fn)dlsym(h, "compression_encode_buffer");
    dec_fn dec = (dec_fn)dlsym(h, "compression_decode_buffer");
    sz_fn encsz = (sz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
    sz_fn decsz = (sz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
    if (!enc || !dec || !encsz || !decsz) return 2;

    uint8_t *in = malloc(1048576 + 1024);
    uint8_t *cb = malloc(1048576 + 131072);
    uint8_t *out = malloc(1048576 + 1024);
    void *es = malloc(encsz(0xE09));
    void *ds = malloc(decsz(0xE05));
    uint64_t *ts = malloc(sizeof(uint64_t) * 64);
    if (!in || !cb || !out || !es || !ds || !ts) return 2;

    printf("E:split,size,enc_bytes,nblocks,firstraw,walk_ok,enc_ns_med,enc_ns_min,reps\n");
    for (size_t n = 36864; n <= 73728; n += 2048) {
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
        size_t rs = 0, fr = 0; int ok = 0;
        int nb = walk(cb, eb, &rs, &ok, &fr);
        printf("E:split,%zu,%zu,%d,%zu,%d,%llu,%llu,%d\n",
            n, eb, nb, fr, ok,
            (unsigned long long)ts[reps/2], (unsigned long long)ts[0], reps);
        fflush(stdout);
    }

    printf("F:hard,level,size,enc_bytes,ratio,enc_ns_med,enc_MBps,dec_ns_med,dec_MBps,E_D,reps,ok\n");
    {
        const int lv[4] = {0xE00, 0xE01, 0xE05, 0xE09};
        const char *ln[4] = {"E00","E01","E05","E09"};
        size_t sizes[3] = {65536, 262144, 1048576};
        for (int si = 0; si < 3; si++) {
            size_t n = sizes[si];
            gen_H(in, n);
            int reps = (n <= 65536) ? 30 : (n <= 262144) ? 15 : 10;
            for (int li = 0; li < 4; li++) {
                size_t dstcap = n + 65536 + 16;
                for (int w = 0; w < 3; w++) enc(cb, dstcap, in, n, es, lv[li]);
                size_t eb = 0;
                for (int i = 0; i < reps; i++) {
                    uint64_t t0 = now_ns();
                    eb = enc(cb, dstcap, in, n, es, lv[li]);
                    ts[i] = now_ns() - t0;
                }
                qsort(ts, reps, sizeof(uint64_t), cmp_u64);
                uint64_t emed = ts[reps/2];
                double eMB = (double)n / 1048576.0 / ((double)emed / 1e9);
                for (int w = 0; w < 3; w++) dec(out, n, cb, eb, ds, lv[li]);
                size_t db = 0;
                for (int i = 0; i < reps; i++) {
                    uint64_t t0 = now_ns();
                    db = dec(out, n, cb, eb, ds, lv[li]);
                    ts[i] = now_ns() - t0;
                }
                qsort(ts, reps, sizeof(uint64_t), cmp_u64);
                uint64_t dmed = ts[reps/2];
                double dMB = dmed ? ((double)n / 1048576.0 / ((double)dmed / 1e9)) : 0;
                int ok = (db == n && memcmp(in, out, n) == 0);
                printf("F:hard,%s,%zu,%zu,%.4f,%llu,%.2f,%llu,%.2f,%.4f,%d,%s\n",
                    ln[li], n, eb, (double)eb/(double)n,
                    (unsigned long long)emed, eMB,
                    (unsigned long long)dmed, dMB, dMB>0?eMB/dMB:0, reps, ok?"OK":"FAIL");
                fflush(stdout);
            }
        }
    }
    return 0;
}
