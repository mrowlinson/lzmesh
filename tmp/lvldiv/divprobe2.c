/* divprobe2.c — own dlopen harness for LZMESH levels (R2, cleanroom lvldiv).
 * Build: xcrun clang -g -O0 -o divprobe2 divprobe2.c -ldl
 * Usage:
 *   ./divprobe2 enc <level_hex:e00,e01,e05,e09> <in> <enc> <dec>
 *     encode <in> with level, decode enc with E05 into <dec>, print stats.
 *   ./divprobe2 scratch <level_hex>
 *     print ess/dss for level.
 * Uses dlopen("/usr/lib/libcompression.dylib"). NULL scratch (deterministic per S5.1).
 * No Apple binary bytes redistributed. Own code only.
 */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef uint32_t compression_algorithm;
typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm);
typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm);
typedef size_t (*sz_fn)(compression_algorithm);

static void *hdl = NULL;
static enc_fn p_enc = NULL;
static dec_fn p_dec = NULL;
static sz_fn p_ess = NULL, p_dss = NULL;

static int bind_lib(void) {
    hdl = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!hdl) { fprintf(stderr, "dlopen fail: %s\n", dlerror()); return -1; }
    p_enc = (enc_fn)dlsym(hdl, "compression_encode_buffer");
    p_dec = (dec_fn)dlsym(hdl, "compression_decode_buffer");
    p_ess = (sz_fn)dlsym(hdl, "compression_encode_scratch_buffer_size");
    p_dss = (sz_fn)dlsym(hdl, "compression_decode_scratch_buffer_size");
    if (!p_enc || !p_dec || !p_ess || !p_dss) { fprintf(stderr, "dlsym fail\n"); return -1; }
    return 0;
}

static uint8_t *read_file(const char *path, size_t *out_n) {
    FILE *f = fopen(path, "rb");
    if (!f) { perror("fopen in"); return NULL; }
    fseek(f, 0, SEEK_END);
    long n = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (n < 0) n = 0;
    uint8_t *b = (uint8_t*)malloc((n ? (size_t)n : 1));
    if (n > 0 && fread(b, 1, (size_t)n, f) != (size_t)n) { perror("fread"); fclose(f); free(b); return NULL; }
    fclose(f);
    *out_n = (size_t)n;
    return b;
}

static int write_file(const char *path, const uint8_t *b, size_t n) {
    FILE *f = fopen(path, "wb");
    if (!f) { perror("fopen out"); return -1; }
    if (n > 0 && fwrite(b, 1, n, f) != n) { perror("fwrite"); fclose(f); return -1; }
    fclose(f);
    return 0;
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: %s enc|scratch ...\n", argv[0]); return 2; }
    if (bind_lib() != 0) return 3;

    if (strcmp(argv[1], "scratch") == 0) {
        if (argc != 3) { fprintf(stderr, "usage: %s scratch <hex>\n", argv[0]); return 2; }
        unsigned lv = 0;
        if (sscanf(argv[2], "%x", &lv) != 1) { fprintf(stderr, "bad hex\n"); return 2; }
        size_t ess = p_ess((compression_algorithm)lv);
        size_t dss = p_dss((compression_algorithm)lv);
        printf("level=0x%x ess=%zu dss=%zu\n", lv, ess, dss);
        return 0;
    }

    if (strcmp(argv[1], "enc") == 0) {
        if (argc != 6) { fprintf(stderr, "usage: %s enc <hex> <in> <enc> <dec>\n", argv[0]); return 2; }
        unsigned lv = 0;
        if (sscanf(argv[2], "%x", &lv) != 1) { fprintf(stderr, "bad hex\n"); return 2; }
        size_t in_n = 0;
        uint8_t *in = read_file(argv[3], &in_n);
        if (!in && in_n != 0) return 4;

        size_t enc_cap = in_n + 2048;
        if (enc_cap < 4096) enc_cap = 4096;
        uint8_t *enc = (uint8_t*)malloc(enc_cap);
        size_t e = p_enc(enc, enc_cap, in ? in : (uint8_t*)"", in_n, NULL, (compression_algorithm)lv);
        if (e > 0) {
            if (write_file(argv[4], enc, e) != 0) return 5;
        } else {
            /* write empty placeholder for rejected levels */
            FILE *f = fopen(argv[4], "wb");
            if (f) fclose(f);
        }

        size_t d = 0;
        int mok = 0;
        size_t dec_cap = in_n ? in_n : 16;
        uint8_t *dec = (uint8_t*)malloc(dec_cap ? dec_cap : 1);
        if (e > 0) {
            d = p_dec(dec, in_n ? in_n : 16, enc, e, NULL, (compression_algorithm)0xE05);
            if (in_n == 0) {
                mok = (d == 0) ? 1 : 0;
            } else {
                mok = (d == in_n && memcmp(in, dec, in_n) == 0) ? 1 : 0;
            }
            if (d > 0) {
                if (write_file(argv[5], dec, d) != 0) return 6;
            } else {
                FILE *f = fopen(argv[5], "wb");
                if (f) fclose(f);
                /* for empty input, no dec file content expected */
                if (in_n == 0) {
                    /* keep empty, mok already set */
                }
            }
        } else {
            FILE *f = fopen(argv[5], "wb");
            if (f) fclose(f);
            d = 0;
            mok = 0;
        }

        printf("enc=%zu dec=%zu mok=%d in=%zu\n", e, d, mok, in_n);
        free(in);
        free(enc);
        free(dec);
        return 0;
    }

    fprintf(stderr, "unknown mode %s\n", argv[1]);
    return 2;
}
