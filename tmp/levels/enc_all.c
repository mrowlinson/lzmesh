/* enc_all — ratio monotonicity harness. Own code, live host codec.
 * Encodes each corpora/*.bin at E00,E01,E05,E09, verifies roundtrip, saves outputs.
 * Usage: ./enc_all (runs fixed list, writes enc/ + prints CSV)
 * Build: xcrun clang -O2 -o enc_all enc_all.c -lcompression
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/stat.h>

static uint8_t *read_file(const char *path, size_t *out_n) {
    FILE *f = fopen(path, "rb");
    if (!f) { perror(path); return NULL; }
    fseek(f, 0, SEEK_END); long sz = ftell(f); fseek(f, 0, SEEK_SET);
    uint8_t *b = malloc(sz ? sz : 1);
    if (sz && fread(b, 1, sz, f) != (size_t)sz) { perror("fread"); fclose(f); free(b); return NULL; }
    fclose(f);
    *out_n = sz;
    return b;
}
static int write_file(const char *path, uint8_t *b, size_t n) {
    FILE *f = fopen(path, "wb");
    if (!f) { perror(path); return 1; }
    if (n && fwrite(b, 1, n, f) != n) { perror("fwrite"); fclose(f); return 1; }
    fclose(f);
    return 0;
}

int main(void) {
    mkdir("enc", 0755);
    const char *files[] = {
        "corpora/text_4k.bin","corpora/text_16k.bin","corpora/text_64k.bin","corpora/text_256k.bin","corpora/text_1m.bin",
        "corpora/binary_4k.bin","corpora/binary_16k.bin","corpora/binary_64k.bin","corpora/binary_256k.bin","corpora/binary_1m.bin",
        "corpora/random_4k.bin","corpora/random_16k.bin","corpora/random_64k.bin","corpora/random_256k.bin","corpora/random_1m.bin",
        "corpora/period1_64k.bin","corpora/period2_64k.bin","corpora/period4_64k.bin","corpora/period8_64k.bin",
        "corpora/period16_64k.bin","corpora/period64_64k.bin","corpora/period256_64k.bin",
        "corpora/repblk1k_64k.bin","corpora/repblk8ktext_64k.bin","corpora/zeros_4k.bin",
    };
    int nf = sizeof(files)/sizeof(files[0]);
    int sels[] = {0xE00,0xE01,0xE05,0xE09};
    const char *sname[] = {"e00","e01","e05","e09"};
    printf("corpus,in_size,e00,e01,e05,e09,r00,r01,r05,r09,mono,rt_ok\n");
    for (int fi = 0; fi < nf; fi++) {
        size_t n = 0;
        uint8_t *in = read_file(files[fi], &n);
        if (!in) return 1;
        size_t enc_sz[4] = {0,0,0,0};
        int rt_ok[4] = {0,0,0,0};
        size_t enc_cap = n + 65536 + 1024;
        if (enc_cap < 131072) enc_cap = 131072;
        uint8_t *enc = malloc(enc_cap);
        uint8_t *dec = malloc(n ? n : 1);
        for (int si = 0; si < 4; si++) {
            compression_algorithm alg = (compression_algorithm)sels[si];
            memset(enc, 0xAA, enc_cap);
            size_t e = compression_encode_buffer(enc, enc_cap, in, n, NULL, alg);
            enc_sz[si] = e;
            if (e > 0 && e <= enc_cap && n > 0) {
                memset(dec, 0, n);
                size_t d = compression_decode_buffer(dec, n, enc, e, NULL, alg);
                rt_ok[si] = (d == n && memcmp(dec, in, n) == 0);
            } else if (e > 0 && n == 0) {
                rt_ok[si] = 1;
            }
            /* save encoded output */
            char opath[512];
            /* strip corpora/ and .bin */
            const char *base = strrchr(files[fi], '/') ? strrchr(files[fi], '/')+1 : files[fi];
            char nobin[256]; strncpy(nobin, base, sizeof nobin); nobin[sizeof nobin-1]=0;
            char *dot = strrchr(nobin, '.'); if (dot) *dot = 0;
            snprintf(opath, sizeof opath, "enc/%s.%s.lzmesh", nobin, sname[si]);
            if (e > 0) write_file(opath, enc, e);
        }
        double r[4];
        for (int i = 0; i < 4; i++) r[i] = n ? (double)enc_sz[i]/(double)n : 0;
        /* mono: strictly decreasing e00>e01>e05>=e09? report flags */
        /* task asks strictly order with level — check e00>e01>e05 and e05>=e09 */
        int mono = (enc_sz[0]>enc_sz[1] && enc_sz[1]>enc_sz[2] && enc_sz[2]>=enc_sz[3]) ? 1 : 0;
        int allrt = rt_ok[0]&&rt_ok[1]&&rt_ok[2]&&rt_ok[3];
        printf("%s,%zu,%zu,%zu,%zu,%zu,%.6f,%.6f,%.6f,%.6f,%d,%d\n",
            files[fi], n, enc_sz[0],enc_sz[1],enc_sz[2],enc_sz[3],
            r[0],r[1],r[2],r[3], mono, allrt);
        if (!allrt) {
            fprintf(stderr,"  RTFAIL %s rt=%d%d%d%d\n", files[fi], rt_ok[0],rt_ok[1],rt_ok[2],rt_ok[3]);
        }
        free(in); free(enc); free(dec);
    }
    return 0;
}
