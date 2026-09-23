/* copydec — clean-room black-box CLI. dlopen()s TARGET_DYLIB, calls Apple codec.
 * No spec knowledge. No third-party code. Rebuild: sh build.sh
 * usage:
 *   copydec <dylib> info
 *   copydec <dylib> enc <infile> <selhex> <outfile>
 *   copydec <dylib> dec <infile> <dstcap> <outfile>
 * stdout: key=value lines. exit 0 = harness ok (ret 0 still exit 0). exit 2 = harness err.
 */
#include <compression.h>
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static size_t (*p_enc)(uint8_t *, size_t, const uint8_t *, size_t, uint8_t *,
                       compression_algorithm);
static size_t (*p_dec)(uint8_t *, size_t, const uint8_t *, size_t, uint8_t *,
                       compression_algorithm);
static size_t (*p_encsz)(compression_algorithm);
static size_t (*p_decsz)(compression_algorithm);

static int load(const char *dylib) {
    void *h = dlopen(dylib, RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen fail %s\n", dlerror()); return 2; }
    p_enc = dlsym(h, "compression_encode_buffer");
    p_dec = dlsym(h, "compression_decode_buffer");
    p_encsz = dlsym(h, "compression_encode_scratch_buffer_size");
    p_decsz = dlsym(h, "compression_decode_scratch_buffer_size");
    if (!p_enc || !p_dec || !p_encsz || !p_decsz) {
        fprintf(stderr, "dlsym fail\n");
        return 2;
    }
    return 0;
}

static uint8_t *slurp(const char *p, size_t *n) {
    FILE *f = fopen(p, "rb");
    if (!f) return NULL;
    fseek(f, 0, SEEK_END);
    long z = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (z < 0) { fclose(f); return NULL; }
    uint8_t *b = malloc((size_t)z ? (size_t)z : 1);
    if (!b) { fclose(f); return NULL; }
    if (z > 0 && fread(b, 1, (size_t)z, f) != (size_t)z) {
        fclose(f); free(b); return NULL;
    }
    fclose(f);
    *n = (size_t)z;
    return b;
}

static int dump(const char *p, const uint8_t *b, size_t n) {
    FILE *f = fopen(p, "wb");
    if (!f) return 2;
    if (n > 0 && fwrite(b, 1, n, f) != n) { fclose(f); return 2; }
    fclose(f);
    return 0;
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: copydec <dylib> <info|enc|dec> ...\n"); return 2; }
    if (load(argv[1])) return 2;
    const char *cmd = argv[2];
    if (!strcmp(cmd, "info")) {
        static const int sels[] = {0xE00, 0xE01, 0xE05, 0xE09};
        for (int i = 0; i < 4; i++)
            printf("sel=0x%x dec_scratch=%zu enc_scratch=%zu\n",
                   sels[i], p_decsz((compression_algorithm)sels[i]),
                   p_encsz((compression_algorithm)sels[i]));
        return 0;
    }
    if (!strcmp(cmd, "enc")) {
        if (argc != 6) { fprintf(stderr, "enc <in> <selhex> <out>\n"); return 2; }
        size_t sn = 0;
        uint8_t *s = slurp(argv[3], &sn);
        if (!s) { fprintf(stderr, "slurp in fail\n"); return 2; }
        unsigned sel = 0;
        if (sscanf(argv[4], "%x", &sel) != 1) { fprintf(stderr, "sel parse fail\n"); return 2; }
        size_t dn = sn + 131072 + 16;
        uint8_t *d = malloc(dn);
        if (!d) return 2;
        size_t r = p_enc(d, dn, s, sn, NULL, (compression_algorithm)sel);
        printf("ret=%zu srclen=%zu\n", r, sn);
        int rc = 0;
        if (r > 0) rc = dump(argv[5], d, r);
        else { FILE *f = fopen(argv[5], "wb"); if (f) fclose(f); else rc = 2; }
        free(s); free(d);
        return rc;
    }
    if (!strcmp(cmd, "dec")) {
        if (argc != 6) { fprintf(stderr, "dec <in> <dstcap> <out>\n"); return 2; }
        size_t sn = 0;
        uint8_t *s = slurp(argv[3], &sn);
        if (!s) { fprintf(stderr, "slurp in fail\n"); return 2; }
        size_t cap = strtoull(argv[4], NULL, 10);
        uint8_t *d = malloc(cap ? cap : 1);
        if (!d) return 2;
        memset(d, 0xA5, cap ? cap : 1);
        size_t r = p_dec(d, cap, s, sn, NULL, (compression_algorithm)0xE05);
        printf("ret=%zu srclen=%zu dstcap=%zu\n", r, sn, cap);
        int rc = 0;
        if (r > 0 && cap > 0) {
            size_t w = r <= cap ? r : cap;
            rc = dump(argv[5], d, w);
        } else {
            FILE *f = fopen(argv[5], "wb");
            if (f) fclose(f); else rc = 2;
        }
        free(s); free(d);
        return rc;
    }
    fprintf(stderr, "unknown cmd\n");
    return 2;
}
