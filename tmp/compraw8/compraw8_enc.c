/* compraw8_enc.c — clean-room black-box encoder harness, own build.
 * dlopen TARGET_DYLIB + dlsym compression_encode_buffer, NULL scratch.
 * No compression.h. No other Apple API.
 * Usage: ./compraw8_enc <algo_hex> <in_path> <out_path>
 *   algo_hex parsed base-16 (e05, e01, 0xe05).
 * Prints: enc=<size> tag=<hex> [fields]
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <dlfcn.h>

typedef size_t (*enc_fn_t)(uint8_t *, size_t, const uint8_t *, size_t, void *, int);

static uint32_t u32le(const uint8_t *p) {
    return (uint32_t)p[0] | ((uint32_t)p[1] << 8) |
           ((uint32_t)p[2] << 16) | ((uint32_t)p[3] << 24);
}
static uint16_t u16le(const uint8_t *p) {
    return (uint16_t)p[0] | ((uint16_t)p[1] << 8);
}

int main(int argc, char **argv) {
    if (argc != 4) {
        fprintf(stderr, "usage: %s <algo_hex> <in> <out>\n", argv[0]);
        return 2;
    }
    char *end = NULL;
    long algo_l = strtol(argv[1], &end, 16);
    if (end == argv[1] || algo_l < 0 || algo_l > 0xFFFFFF) {
        fprintf(stderr, "bad algo_hex: %s\n", argv[1]);
        return 2;
    }
    int algo = (int)algo_l;

    FILE *f = fopen(argv[2], "rb");
    if (!f) { perror("fopen in"); return 1; }
    fseek(f, 0, SEEK_END);
    long in_len = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (in_len < 0) { perror("ftell"); fclose(f); return 1; }
    uint8_t *in = (uint8_t *)malloc((size_t)in_len > 0 ? (size_t)in_len : 1);
    if (!in) { fclose(f); return 1; }
    if (in_len > 0 && fread(in, 1, (size_t)in_len, f) != (size_t)in_len) {
        perror("fread"); fclose(f); free(in); return 1;
    }
    fclose(f);

    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen fail: %s\n", dlerror()); free(in); return 1; }
    dlerror();
    enc_fn_t enc_fn = (enc_fn_t)dlsym(h, "compression_encode_buffer");
    const char *e = dlerror();
    if (e || !enc_fn) { fprintf(stderr, "dlsym fail: %s\n", e ? e : "null"); free(in); return 1; }

    size_t dst_cap = (size_t)in_len + 65536;
    if (dst_cap < 65536) dst_cap = 65536;
    uint8_t *dst = (uint8_t *)malloc(dst_cap);
    if (!dst) { free(in); return 1; }

    size_t n = enc_fn(dst, dst_cap, in, (size_t)in_len, NULL, algo);
    if (n == 0) {
        printf("enc=0 tag=-- algo=%x in=%ld\n", algo, in_len);
        free(in); free(dst);
        return 3;
    }
    FILE *o = fopen(argv[3], "wb");
    if (!o) { perror("fopen out"); free(in); free(dst); return 1; }
    if (fwrite(dst, 1, n, o) != n) { perror("fwrite"); fclose(o); free(in); free(dst); return 1; }
    fclose(o);

    uint8_t tag = dst[0];
    if (tag == 0x00 && n >= 5) {
        printf("enc=%zu tag=00 dec=%u algo=%x in=%ld\n", n, u32le(dst + 1), algo, in_len);
    } else if (tag == 0x01 && n >= 9) {
        uint32_t dec = u32le(dst + 1);
        uint16_t b = u16le(dst + 5), fo = u16le(dst + 7);
        printf("enc=%zu tag=01 dec=%u bit=%u foot=%u algo=%x in=%ld\n", n, dec, b, fo, algo, in_len);
        if ((size_t)fo + 10 <= n) {
            const uint8_t *fp = dst + fo;
            printf("foot fl=%04x tok=%u len=%u lit=%u dis=%u\n",
                u16le(fp), u16le(fp + 2), u16le(fp + 4), u16le(fp + 6), u16le(fp + 8));
        }
    } else if (tag == 0xFF && n == 1) {
        printf("enc=1 tag=ff algo=%x in=%ld\n", algo, in_len);
    } else {
        printf("enc=%zu tag=%02x algo=%x in=%ld\n", n, tag, algo, in_len);
    }
    free(in); free(dst);
    return 0;
}
