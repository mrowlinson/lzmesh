/* decperf — decode throughput probe, clean-room black-box.
 * dlopen /usr/lib/libcompression.dylib at runtime. No link-time dependency.
 * User-space timers only (clock_gettime). No root. No disassembly.
 * Build: clang -O2 -std=c11 -o decperf decperf.c -ldl
 */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

typedef size_t (*enc_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, int);
typedef size_t (*dec_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, int);

/* deterministic xorshift64* */
static uint64_t rng_state;
static uint64_t rng_next(void) {
    uint64_t x = rng_state;
    x ^= x >> 12; x ^= x << 25; x ^= x >> 27;
    rng_state = x;
    return x * 0x2545F4914F6CDD1DULL;
}

/* English-ish text: fixed word table, rotating sentence shapes + line numbers */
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
        int nw = 6 + (int)(lineno % 9); /* 6..14 words */
        for (int i = 0; i < nw; i++) {
            L += snprintf(line + L, sizeof line - (size_t)L, "%s%c",
                           WORDS[(w + i * 7 + lineno) % NWORDS],
                           (i == nw - 1) ? '\n' : ' ');
        }
        w += 3; lineno++;
        size_t take = (size_t)L < n - pos ? (size_t)L : n - pos;
        memcpy(b + pos, line, take);
        pos += take;
    }
}

static void gen_random(uint8_t *b, size_t n, uint64_t seed) {
    rng_state = seed;
    size_t i = 0;
    while (i + 8 <= n) {
        uint64_t v = rng_next();
        memcpy(b + i, &v, 8);
        i += 8;
    }
    if (i < n) {
        uint64_t v = rng_next();
        memcpy(b + i, &v, n - i);
    }
}

/* mixed: 4KB text / 4KB random alternating (prefix of infinite pattern) */
static void gen_mixed(uint8_t *b, size_t n) {
    uint8_t *tmp = malloc(n);
    gen_text(tmp, n);
    gen_random(b, n, 0xC0FFEE123456789ULL);
    for (size_t off = 0; off < n; off += 8192) {
        size_t take = n - off < 4096 ? n - off : 4096;
        memcpy(b + off, tmp + off, take);
    }
    free(tmp);
}

static void gen_corpus(int c, uint8_t *b, size_t n) {
    if (c == 0) gen_text(b, n);
    else if (c == 1) memset(b, 0, n);
    else if (c == 2) gen_random(b, n, 0x123456789ABCDEFULL);
    else gen_mixed(b, n);
}

static const char *CNAMES[] = {"text", "zeros", "random", "mixed"};

/* block walk per container grammar: 00 raw, 01 compressed, FF end */
typedef struct { long blocks, raw, comp; int ok; } Walk;
static Walk walk_blocks(const uint8_t *s, size_t n) {
    Walk w = {0, 0, 0, 0};
    size_t pos = 0;
    while (pos < n) {
        uint8_t tag = s[pos];
        if (tag == 0xFF) {
            if (pos != n - 1) return w; /* trailing bytes */
            w.ok = 1;
            return w;
        } else if (tag == 0x00) {
            if (n - pos < 5) return w;
            uint32_t ds = (uint32_t)s[pos+1] | ((uint32_t)s[pos+2] << 8) |
                          ((uint32_t)s[pos+3] << 16) | ((uint32_t)s[pos+4] << 24);
            if (ds == 0 || (size_t)ds > n - pos - 5) return w;
            pos += 5 + ds;
            w.blocks++; w.raw++;
        } else if (tag == 0x01) {
            if (n - pos < 9) return w;
            uint32_t ds = (uint32_t)s[pos+1] | ((uint32_t)s[pos+2] << 8) |
                          ((uint32_t)s[pos+3] << 16) | ((uint32_t)s[pos+4] << 24);
            uint16_t bso = (uint16_t)(s[pos+5] | (s[pos+6] << 8));
            uint16_t fo = (uint16_t)(s[pos+7] | (s[pos+8] << 8));
            (void)ds; (void)bso;
            if ((size_t)fo + 10 > n - pos) return w;
            pos += (size_t)fo + 10;
            w.blocks++; w.comp++;
        } else {
            return w; /* bad tag */
        }
        if (w.blocks > 1000000) return w;
    }
    return w; /* ran out without FF */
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
static uint64_t median(uint64_t *v, int n) {
    qsort(v, (size_t)n, sizeof *v, cmp_u64);
    if (n & 1) return v[n / 2];
    return (v[n / 2 - 1] + v[n / 2]) / 2;
}

static int iters_for(size_t n) {
    if (n <= 1024) return 200;
    if (n <= 4096) return 200;
    if (n <= 16384) return 100;
    if (n <= 65536) return 50;
    if (n <= 262144) return 20;
    if (n <= 1048576) return 10;
    if (n <= 4194304) return 5;
    return 3;
}

int main(void) {
    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen fail: %s\n", dlerror()); return 2; }
    enc_fn enc = (enc_fn)dlsym(h, "compression_encode_buffer");
    dec_fn dec = (dec_fn)dlsym(h, "compression_decode_buffer");
    if (!enc || !dec) { fprintf(stderr, "dlsym fail\n"); return 2; }
    fprintf(stderr, "enc=%p dec=%p\n", (void *)enc, (void *)dec);

    static const size_t SIZES[] = {1024, 4096, 16384, 65536, 262144, 1048576, 4194304, 16777216};
    static const int LEVELS[] = {0xE00, 0xE01, 0xE05, 0xE09};

    printf("level,size,corpus,enc_size,blocks,raw_blocks,comp_blocks,walk_ok,"
           "enc_ns_med,dec_ns_med,enc_ns_min,dec_ns_min,enc_MBps,dec_MBps,ratio,verify\n");

    for (int li = 0; li < 4; li++) {
        for (int si = 0; si < 8; si++) {
            for (int ci = 0; ci < 4; ci++) {
                size_t n = SIZES[si];
                int lv = LEVELS[li];
                uint8_t *in = malloc(n);
                uint8_t *cb = malloc(n + 64);
                uint8_t *out = malloc(n ? n : 1);
                if (!in || !cb || !out) { fprintf(stderr, "oom\n"); return 2; }
                gen_corpus(ci, in, n);

                size_t e = enc(cb, n + 64, in, n, NULL, lv);
                if (e == 0) {
                    printf("0x%X,%zu,%s,0,0,0,0,0,0,0,0,0,0,0,0,ENCFAIL\n",
                           lv, n, CNAMES[ci]);
                    free(in); free(cb); free(out);
                    continue;
                }
                size_t d0 = dec(out, n, cb, e, NULL, lv);
                int ok = (d0 == n && memcmp(in, out, n) == 0);
                Walk w = walk_blocks(cb, e);

                int it = iters_for(n);
                int warm = it > 10 ? 2 : 1;
                static uint64_t ev[256], dv[256];
                for (int k = 0; k < warm; k++) {
                    enc(cb, n + 64, in, n, NULL, lv);
                    dec(out, n, cb, e, NULL, lv);
                }
                for (int k = 0; k < it; k++) {
                    uint64_t t = now_ns();
                    enc(cb, n + 64, in, n, NULL, lv);
                    ev[k] = now_ns() - t;
                }
                for (int k = 0; k < it; k++) {
                    uint64_t t = now_ns();
                    dec(out, n, cb, e, NULL, lv);
                    dv[k] = now_ns() - t;
                }
                uint64_t em = median(ev, it), dm = median(dv, it);
                qsort(ev, (size_t)it, sizeof *ev, cmp_u64);
                qsort(dv, (size_t)it, sizeof *dv, cmp_u64);
                double encMB = (double)n * 1000.0 / (double)em; /* MB/s, 1e6 B */
                double decMB = (double)n * 1000.0 / (double)dm;
                double ratio = em ? (double)em / (double)dm : 0.0;
                printf("0x%X,%zu,%s,%zu,%ld,%ld,%ld,%d,%llu,%llu,%llu,%llu,"
                       "%.2f,%.2f,%.3f,%s\n",
                       lv, n, CNAMES[ci], e, w.blocks, w.raw, w.comp, w.ok,
                       (unsigned long long)em, (unsigned long long)dm,
                       (unsigned long long)ev[0], (unsigned long long)dv[0],
                       encMB, decMB, ratio, ok ? "OK" : "MISMATCH");
                fflush(stdout);
                free(in); free(cb); free(out);
            }
        }
    }
    dlclose(h);
    return 0;
}
