// pad gen: own harness, Apple libcompression black-box
// writes vec files into scratch dir only
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static const char *OUTDIR = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/padding";
static uint32_t rng_state = 0x12345678u;
static uint32_t xrand(void) {
    uint32_t x = rng_state;
    x ^= x << 13; x ^= x >> 17; x ^= x << 5;
    rng_state = x;
    return x;
}
static void rng_reset(uint32_t seed) { rng_state = seed; }
static void fill_rand_alpha(uint8_t *p, size_t n, int alpha, uint32_t seed) {
    rng_reset(seed);
    for (size_t i = 0; i < n; i++) p[i] = (uint8_t)(xrand() % (uint32_t)alpha);
}
static void fill_period(uint8_t *p, size_t n, const uint8_t *pat, size_t plen) {
    for (size_t i = 0; i < n; i++) p[i] = pat[i % plen];
}
static const char *words[] = {
    "the","quick","brown","fox","jumps","over","lazy","dog","apple","mesh",
    "compression","codec","block","stream","huffman","match","distance","length",
    "literal","token","entropy","parser","buffer","scratch","window","encode","decode"
};
static void fill_text(uint8_t *p, size_t n, uint32_t seed) {
    rng_reset(seed);
    size_t pos = 0;
    int nw = (int)(sizeof(words)/sizeof(words[0]));
    while (pos < n) {
        const char *w = words[xrand() % (uint32_t)nw];
        size_t wl = strlen(w);
        if (pos + wl + 1 > n) break;
        memcpy(p+pos, w, wl); pos += wl;
        p[pos++] = ' ';
    }
    while (pos < n) p[pos++] = 'x';
}
static int one_case(int idx, const char *name, uint8_t *raw, size_t raw_len, int selector) {
    char praw[512], penc[512];
    snprintf(praw, sizeof(praw), "%s/vec_%02d_%s_S%03X.raw", OUTDIR, idx, name, selector);
    snprintf(penc, sizeof(penc), "%s/vec_%02d_%s_S%03X.enc", OUTDIR, idx, name, selector);
    size_t enc_cap = raw_len * 2 + 2048;
    if (enc_cap < 2048) enc_cap = 2048;
    uint8_t *enc = (uint8_t*)malloc(enc_cap);
    uint8_t *dec = (uint8_t*)malloc(raw_len ? raw_len : 1);
    uint8_t *dec2 = (uint8_t*)malloc(raw_len ? raw_len : 1);
    if (!enc || !dec || !dec2) { fprintf(stderr, "malloc fail\n"); exit(1); }
    size_t e = compression_encode_buffer(enc, enc_cap, raw, raw_len, NULL, (compression_algorithm)selector);
    size_t d = 0, d2 = 0;
    int m = 0, m2 = 0;
    if (e > 0 && raw_len > 0) {
        d = compression_decode_buffer(dec, raw_len, enc, e, NULL, (compression_algorithm)selector);
        m = (d == raw_len && memcmp(raw, dec, raw_len) == 0);
        if (selector != 0xE05) {
            d2 = compression_decode_buffer(dec2, raw_len, enc, e, NULL, (compression_algorithm)0xE05);
            m2 = (d2 == raw_len && memcmp(raw, dec2, raw_len) == 0);
        } else { d2 = d; m2 = m; }
    } else if (e > 0 && raw_len == 0) {
        // empty input: enc should be 1 byte ff, decode to 0 bytes
        // decode with dst_size 1, check returns 0?
        uint8_t tmp[1];
        d = compression_decode_buffer(tmp, 0, enc, e, NULL, (compression_algorithm)selector);
        m = (e == 1 && enc[0] == 0xFF);
    }
    printf("CASE %02d %-14s sel=%03X raw=%7zu enc=%7zu dec=%7zu match=%d decE05=%7zu matchE05=%d\n",
        idx, name, selector, raw_len, e, d, m, d2, m2);
    fflush(stdout);
    if (e > 0) {
        FILE *f = fopen(praw, "wb");
        if (f) { if (raw_len) fwrite(raw, 1, raw_len, f); fclose(f); }
        f = fopen(penc, "wb");
        if (f) { fwrite(enc, 1, e, f); fclose(f); }
    }
    free(enc); free(dec); free(dec2);
    return (e > 0) ? 1 : 0;
}
int main(void) {
    printf("dec_scratch_E05=%zu enc_scratch_E05=%zu\n",
        compression_decode_scratch_buffer_size((compression_algorithm)0xE05),
        compression_encode_scratch_buffer_size((compression_algorithm)0xE05));
    printf("dec_scratch_E00=%zu dec_scratch_E01=%zu dec_scratch_E09=%zu\n",
        compression_decode_scratch_buffer_size((compression_algorithm)0xE00),
        compression_decode_scratch_buffer_size((compression_algorithm)0xE01),
        compression_decode_scratch_buffer_size((compression_algorithm)0xE09));
    int idx = 0;
    // 0: empty
    { uint8_t z=0; one_case(idx++, "empty", &z, 0, 0xE05); }
    // 1: A
    { uint8_t b[1]={'A'}; one_case(idx++, "A1", b, 1, 0xE05); }
    // 2: AB
    { uint8_t b[2]={'A','B'}; one_case(idx++, "AB2", b, 2, 0xE05); }
    // runs
    { size_t n=21; uint8_t *p=malloc(n); memset(p,'A',n); one_case(idx++, "run21", p, n, 0xE05); free(p); }
    { size_t n=22; uint8_t *p=malloc(n); memset(p,'A',n); one_case(idx++, "run22", p, n, 0xE05); free(p); }
    { size_t n=100; uint8_t *p=malloc(n); memset(p,'A',n); one_case(idx++, "run100", p, n, 0xE05); free(p); }
    { size_t n=1000; uint8_t *p=malloc(n); memset(p,'A',n); one_case(idx++, "run1k", p, n, 0xE05); free(p); }
    { size_t n=100000; uint8_t *p=malloc(n); memset(p,'A',n); one_case(idx++, "run100k", p, n, 0xE05); free(p); }
    // periods
    { size_t n=10000; uint8_t *p=malloc(n); uint8_t pat[2]={'A','B'}; fill_period(p,n,pat,2); one_case(idx++, "per2", p, n, 0xE05); free(p); }
    { size_t n=15000; uint8_t *p=malloc(n); uint8_t pat[3]={'A','B','C'}; fill_period(p,n,pat,3); one_case(idx++, "per3", p, n, 0xE05); free(p); }
    { size_t n=20000; uint8_t *p=malloc(n); uint8_t pat[4]={'A','B','C','D'}; fill_period(p,n,pat,4); one_case(idx++, "per4", p, n, 0xE05); free(p); }
    { size_t n=40000; uint8_t *p=malloc(n); uint8_t pat[8]={'A','B','C','D','E','F','G','H'}; fill_period(p,n,pat,8); one_case(idx++, "per8", p, n, 0xE05); free(p); }
    { size_t n=80000; uint8_t *p=malloc(n); uint8_t pat[16]; for(int i=0;i<16;i++) pat[i]=(uint8_t)('A'+i); fill_period(p,n,pat,16); one_case(idx++, "per16", p, n, 0xE05); free(p); }
    { size_t n=128000; uint8_t *p=malloc(n); uint8_t pat[64]; for(int i=0;i<64;i++) pat[i]=(uint8_t)(i); fill_period(p,n,pat,64); one_case(idx++, "per64", p, n, 0xE05); free(p); }
    // random alphabets 50k each
    { size_t n=50000; uint8_t *p=malloc(n); fill_rand_alpha(p,n,2,1001); one_case(idx++, "rndA2", p, n, 0xE05); free(p); }
    { size_t n=50000; uint8_t *p=malloc(n); fill_rand_alpha(p,n,4,1002); one_case(idx++, "rndA4", p, n, 0xE05); free(p); }
    { size_t n=50000; uint8_t *p=malloc(n); fill_rand_alpha(p,n,8,1003); one_case(idx++, "rndA8", p, n, 0xE05); free(p); }
    { size_t n=50000; uint8_t *p=malloc(n); fill_rand_alpha(p,n,16,1004); one_case(idx++, "rndA16", p, n, 0xE05); free(p); }
    { size_t n=50000; uint8_t *p=malloc(n); fill_rand_alpha(p,n,32,1005); one_case(idx++, "rndA32", p, n, 0xE05); free(p); }
    { size_t n=50000; uint8_t *p=malloc(n); fill_rand_alpha(p,n,64,1006); one_case(idx++, "rndA64", p, n, 0xE05); free(p); }
    { size_t n=50000; uint8_t *p=malloc(n); fill_rand_alpha(p,n,128,1007); one_case(idx++, "rndA128", p, n, 0xE05); free(p); }
    { size_t n=50000; uint8_t *p=malloc(n); fill_rand_alpha(p,n,256,1008); one_case(idx++, "rndA256", p, n, 0xE05); free(p); }
    // sizes
    { size_t n=5000; uint8_t *p=malloc(n); fill_rand_alpha(p,n,256,2001); one_case(idx++, "sz5k", p, n, 0xE05); free(p); }
    { size_t n=50000; uint8_t *p=malloc(n); fill_rand_alpha(p,n,256,2002); one_case(idx++, "sz50k", p, n, 0xE05); free(p); }
    { size_t n=500000; uint8_t *p=malloc(n); fill_rand_alpha(p,n,256,2003); one_case(idx++, "sz500k", p, n, 0xE05); free(p); }
    // text
    { size_t n=100000; uint8_t *p=malloc(n); fill_text(p,n,3001); one_case(idx++, "text100k", p, n, 0xE05); free(p); }
    { size_t n=500000; uint8_t *p=malloc(n); fill_text(p,n,3002); one_case(idx++, "text500k", p, n, 0xE05); free(p); }
    // matches: 5k random + 5k copy at dist 5000
    { size_t n=10000; uint8_t *p=malloc(n); fill_rand_alpha(p,5000,256,4001); memcpy(p+5000,p,5000); one_case(idx++, "match5k", p, n, 0xE05); free(p); }
    // zeros, alt, incr
    { size_t n=50000; uint8_t *p=malloc(n); memset(p,0,n); one_case(idx++, "zero50k", p, n, 0xE05); free(p); }
    { size_t n=20000; uint8_t *p=malloc(n); for(size_t i=0;i<n;i++) p[i]=(i%2)?0xFF:0x00; one_case(idx++, "alt00FF", p, n, 0xE05); free(p); }
    { size_t n=51200; uint8_t *p=malloc(n); for(size_t i=0;i<n;i++) p[i]=(uint8_t)(i&0xFF); one_case(idx++, "incr51k", p, n, 0xE05); free(p); }
    // extra varied seeds for volume (>=50 bitstreams)
    { size_t n=80000; uint8_t *p=malloc(n); fill_rand_alpha(p,n,20,5001); one_case(idx++, "mix80kA", p, n, 0xE05); free(p); }
    { size_t n=120000; uint8_t *p=malloc(n); fill_rand_alpha(p,n,48,5002); one_case(idx++, "mix120kB", p, n, 0xE05); free(p); }
    { size_t n=200000; uint8_t *p=malloc(n); fill_text(p,n,5003); one_case(idx++, "mix200kC", p, n, 0xE05); free(p); }
    { size_t n=60000; uint8_t *p=malloc(n); fill_rand_alpha(p,n,6,5004); one_case(idx++, "mix60kD", p, n, 0xE05); free(p); }
    { size_t n=90000; uint8_t *p=malloc(n); fill_rand_alpha(p,n,100,5005); one_case(idx++, "mix90kE", p, n, 0xE05); free(p); }
    // selector variety on subset
    { size_t n=50000; uint8_t *p=malloc(n); fill_rand_alpha(p,n,32,6001);
      one_case(idx++, "sel32A_E00", p, n, 0xE00);
      one_case(idx++, "sel32A_E01", p, n, 0xE01);
      one_case(idx++, "sel32A_E09", p, n, 0xE09); free(p); }
    { size_t n=100000; uint8_t *p=malloc(n); fill_text(p,n,6002);
      one_case(idx++, "selTx_E00", p, n, 0xE00);
      one_case(idx++, "selTx_E01", p, n, 0xE01);
      one_case(idx++, "selTx_E09", p, n, 0xE09); free(p); }
    return 0;
}
