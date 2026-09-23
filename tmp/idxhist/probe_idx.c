#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
#define SEL0 ((compression_algorithm)0xE00)
#define SEL1 ((compression_algorithm)0xE01)
#define SEL5 ((compression_algorithm)0xE05)
#define SEL9 ((compression_algorithm)0xE09)

static uint64_t rng = 0x123456789abcdefULL;
static uint32_t rnd32(void) { rng ^= rng << 13; rng ^= rng >> 7; rng ^= rng << 17; return (uint32_t)(rng >> 11); }

static int ncases = 0, nfail = 0;
static void run_one(const char *tag, uint8_t *in, size_t n, compression_algorithm sel) {
    size_t enc_cap = n + 1024 + 16;
    size_t dec_cap = n ? n : 1;
    uint8_t *enc = malloc(enc_cap), *dec = malloc(dec_cap);
    if (!enc || !dec) { fprintf(stderr, "OOM %s n=%zu\n", tag, n); exit(1); }
    size_t e = compression_encode_buffer(enc, enc_cap, in, n, NULL, sel);
    size_t d = 0; int ok = 0;
    if (e > 0 && n > 0) {
        d = compression_decode_buffer(dec, dec_cap, enc, e, NULL, sel);
        ok = (d == n && memcmp(in, dec, n) == 0);
    } else if (e > 0 && n == 0) {
        d = compression_decode_buffer(dec, dec_cap, enc, e, NULL, sel);
        ok = (d == 0);
    }
    if (!ok) nfail++;
    fprintf(stderr, "CASE %d %s sel=0x%x n=%zu enc=%zu dec=%zu ok=%d\n", ncases, tag, (unsigned)sel, n, e, d, ok);
    ncases++;
    free(enc); free(dec);
}

int main(void) {
    // 1. degenerate
    { uint8_t z[1] = {0}; run_one("empty", z, 0, SEL5); }
    { uint8_t b[2] = {'A','B'}; run_one("1B", b, 1, SEL5); run_one("2B", b, 2, SEL5); }
    // 2. runs
    for (int k = 0; k < 3; k++) {
        size_t n = (k==0)?1024:(k==1)?65536:1048576;
        uint8_t *b = malloc(n); memset(b, 'A', n);
        char tag[32]; snprintf(tag, sizeof tag, "run%zuk", n/1024);
        run_one(tag, b, n, SEL5); free(b);
    }
    // 3. periodic
    int pers[] = {3,4,8,16,64};
    for (int i = 0; i < 5; i++) {
        size_t n = 65536; uint8_t *b = malloc(n);
        for (size_t j = 0; j < n; j++) b[j] = (uint8_t)('a' + (j % pers[i]));
        char tag[32]; snprintf(tag, sizeof tag, "per%d", pers[i]);
        run_one(tag, b, n, SEL5); free(b);
    }
    // 4. random alphabets
    int alph[] = {2,4,16,256};
    for (int i = 0; i < 4; i++) {
        size_t n = 65536; uint8_t *b = malloc(n);
        for (size_t j = 0; j < n; j++) b[j] = (uint8_t)(rnd32() % alph[i]);
        char tag[32]; snprintf(tag, sizeof tag, "alpha%d", alph[i]);
        run_one(tag, b, n, SEL5); free(b);
    }
    // 5. planted duplicates sweep
    size_t Ds[] = {1,2,4,8,16,32,64,128,256,512,1024,2048,4096,8192,16384,32768,65536};
    size_t Ls[] = {2,4,8,9,10,12,16,32,64,128,256,512,1024};
    for (unsigned di = 0; di < sizeof(Ds)/sizeof(Ds[0]); di++) {
        for (unsigned li = 0; li < sizeof(Ls)/sizeof(Ls[0]); li++) {
            size_t D = Ds[di], L = Ls[li];
            size_t n = 131072;
            if (D + L > n) continue;
            uint8_t *b = malloc(n);
            for (size_t j = 0; j < n; j++) b[j] = (uint8_t)(rnd32() & 0xff);
            size_t src = 1000, dst = src + D;
            if (dst + L > n) { free(b); continue; }
            memcpy(b + dst, b + src, L);
            char tag[64]; snprintf(tag, sizeof tag, "dupD%zuL%zu", D, L);
            run_one(tag, b, n, SEL5); free(b);
        }
    }
    // 6. large distances
    size_t LDs[] = {262144, 1048576, 4194304, 16777216};
    for (unsigned i = 0; i < 4; i++) {
        size_t D = LDs[i], L = 256;
        size_t n = D + 65536;
        if (n > 17825792) n = 17825792;
        uint8_t *b = malloc(n);
        for (size_t j = 0; j < n; j++) b[j] = (uint8_t)(rnd32() & 0xff);
        size_t src = 1000, dst = src + D;
        if (dst + L <= n) memcpy(b + dst, b + src, L);
        char tag[64]; snprintf(tag, sizeof tag, "bigD%zu", D);
        run_one(tag, b, n, SEL5); free(b);
    }
    // 7. selector sweep on text-like
    {
        size_t n = 65536; uint8_t *b = malloc(n);
        for (size_t j = 0; j < n; j++) b[j] = (uint8_t)(' ' + (rnd32() % 64));
        run_one("sel0", b, n, SEL0); run_one("sel1", b, n, SEL1);
        run_one("sel5", b, n, SEL5); run_one("sel9", b, n, SEL9);
        free(b);
    }
    fprintf(stderr, "DONE cases=%d fail=%d\n", ncases, nfail);
    return nfail ? 1 : 0;
}
