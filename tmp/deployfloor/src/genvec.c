// genvec: host macOS27 encodes 6 corpora with 0xE05 -> vectors/
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static uint8_t raw[1 << 20], enc[1 << 21], dec[1 << 20];
static void mktext(uint8_t *b, size_t n) {
    const char *w[] = {"the ", "mesh ", "lazy ", "huffman ", "codec ", "block ",
                       "stream ", "token ", "distance ", "literal ", "apple ", "seven "};
    size_t p = 0, i = 0;
    while (p < n) {
        size_t L = strlen(w[i++ % 12]);
        if (p + L > n) L = n - p;
        memcpy(b + p, w[(i - 1) % 12], L);
        p += L;
    }
}
static unsigned long long rnd = 0x123456789abcdefULL;
static void mkrand(uint8_t *b, size_t n) {
    for (size_t i = 0; i < n; i++) {
        rnd ^= rnd << 13;
        rnd ^= rnd >> 7;
        rnd ^= rnd << 17;
        b[i] = (uint8_t)(rnd >> 56);
    }
}
int main(int argc, char **argv) {
    const char *dir = argc > 1 ? argv[1] : "vectors";
    struct {
        const char *n;
        size_t len;
        int kind;
    } v[] = {{"v1", 0, 0},     {"v2", 1, 1},      {"v3", 4096, 2},
             {"v4", 65536, 3}, {"v5", 4096, 4},   {"v6", 4096, 5}};
    char p[1024];
    FILE *mf;
    snprintf(p, sizeof p, "%s/manifest.txt", dir);
    mf = fopen(p, "w");
    if (!mf) {
        perror("manifest");
        return 1;
    }
    fprintf(mf, "host scr-dec(0xe05)=%zu scr-enc(0xe05)=%zu\n",
            compression_decode_scratch_buffer_size(COMPRESSION_LZMESH),
            compression_encode_scratch_buffer_size(COMPRESSION_LZMESH));
    for (int i = 0; i < 6; i++) {
        size_t n = v[i].len;
        memset(raw, 0, sizeof raw);
        switch (v[i].kind) {
        case 1: raw[0] = 'A'; break;
        case 2: mktext(raw, n); break;
        case 3: memset(raw, 0, n); break;
        case 4: mkrand(raw, n); break;
        case 5:
            for (size_t k = 0; k < n; k++) raw[k] = (k & 1) ? 'B' : 'A';
            break;
        }
        snprintf(p, sizeof p, "%s/%s.raw", dir, v[i].n);
        FILE *f = fopen(p, "wb");
        fwrite(raw, 1, n, f);
        fclose(f);
        size_t e = compression_encode_buffer(enc, sizeof enc, raw, n, NULL,
                                             COMPRESSION_LZMESH);
        snprintf(p, sizeof p, "%s/%s.lzmesh", dir, v[i].n);
        f = fopen(p, "wb");
        fwrite(enc, 1, e, f);
        fclose(f);
        size_t d = compression_decode_buffer(dec, sizeof dec, enc, e, NULL,
                                             COMPRESSION_LZMESH);
        int ok = (d == n && memcmp(raw, dec, n) == 0);
        fprintf(mf, "%s raw=%zu enc=%zu dec=%zu selfcheck=%d\n", v[i].n, n, e,
                d, ok);
        printf("%s raw=%zu enc=%zu dec=%zu selfcheck=%d\n", v[i].n, n, e, d,
               ok);
        if (!ok) return 2;
    }
    fclose(mf);
    return 0;
}
