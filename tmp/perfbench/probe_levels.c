// probe_levels.c — black-box level check: candidate algorithm ints 0xE00/1/5/9.
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static uint8_t *xmalloc(size_t n) {
    uint8_t *p = malloc(n ? n : 1);
    if (!p) { fprintf(stderr, "oom\n"); exit(3); }
    return p;
}

int main(void) {
    printf("COMPRESSION_LZMESH as enum = 0x%x (%d)\n", COMPRESSION_LZMESH, COMPRESSION_LZMESH);
    // deterministic pseudo-text payload, 200KB
    size_t slen = 200000;
    uint8_t *src = xmalloc(slen);
    uint64_t st = 0x12345678abcdefULL;
    static const char w[][8] = {"lorem", "ipsum", "dolor", "packet", "frame", "token"};
    size_t o = 0;
    while (o < slen) {
        st = st * 6364136223846793005ULL + 1442695040888963407ULL;
        const char *wd = w[(st >> 33) % 6];
        size_t wl = strlen(wd);
        if (o + wl + 1 > slen) break;
        memcpy(src + o, wd, wl); o += wl; src[o++] = ' ';
    }
    while (o < slen) src[o++] = 'x';

    int cands[] = {0xE00, 0xE01, 0xE05, 0xE09};
    size_t prev_n = 0;
    for (int i = 0; i < 4; i++) {
        compression_algorithm a = (compression_algorithm)cands[i];
        size_t es = compression_encode_scratch_buffer_size(a);
        size_t ds = compression_decode_scratch_buffer_size(a);
        size_t cap = slen + 1024;
        uint8_t *dst = xmalloc(cap), *back = xmalloc(slen + 16);
        void *se = es ? malloc(es) : NULL, *sd = ds ? malloc(ds) : NULL;
        size_t n = compression_encode_buffer(dst, cap, src, slen, se, a);
        size_t m = 0; int rt = 0;
        if (n > 0) {
            m = compression_decode_buffer(back, slen + 16, dst, n, sd, COMPRESSION_LZMESH);
            rt = (m == slen && memcmp(back, src, slen) == 0);
        }
        printf("alg=0x%X scratch(enc=%zu,dec=%zu) enc=%zu dec=%zu roundtrip=%s %s\n",
               cands[i], es, ds, n, m, rt ? "OK" : "FAIL",
               (i > 0 && n == prev_n) ? "(same-size-as-prev)" : "");
        if (n > 0) {
            printf("   head:");
            for (size_t k = 0; k < 10 && k < n; k++) printf(" %02x", dst[k]);
            printf("\n");
        }
        prev_n = n;
        free(dst); free(back); free(se); free(sd);
    }
    // cross-decode: decode 0xE00 stream with 0xE00 selector too
    {
        compression_algorithm a0 = (compression_algorithm)0xE00;
        size_t es = compression_encode_scratch_buffer_size(a0);
        size_t cap = slen + 1024;
        uint8_t *dst = xmalloc(cap), *back = xmalloc(slen + 16);
        void *se = es ? malloc(es) : NULL;
        size_t n = compression_encode_buffer(dst, cap, src, slen, se, a0);
        size_t ds = compression_decode_scratch_buffer_size(a0);
        void *sd = ds ? malloc(ds) : NULL;
        size_t m = compression_decode_buffer(back, slen + 16, dst, n, sd, a0);
        printf("cross dec-with-0xE00: %s\n", (m == slen && memcmp(back, src, slen) == 0) ? "OK" : "FAIL");
    }
    return 0;
}
