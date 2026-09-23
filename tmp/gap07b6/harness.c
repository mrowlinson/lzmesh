/* gap07b6 harness — own dlopen of /usr/lib/libcompression.dylib. No other inputs. */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef int compression_algorithm;
typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm);
typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm);

static int read_file(const char *p, uint8_t **out, size_t *len) {
    FILE *f = fopen(p, "rb");
    if (!f) return -1;
    if (fseek(f, 0, SEEK_END) != 0) { fclose(f); return -1; }
    long n = ftell(f);
    if (n < 0) { fclose(f); return -1; }
    rewind(f);
    uint8_t *b = (uint8_t*)malloc((size_t)n + 32);
    if (!b && n > 0) { fclose(f); return -1; }
    size_t r = n ? fread(b, 1, (size_t)n, f) : 0;
    fclose(f);
    if (r != (size_t)n) { free(b); return -1; }
    *out = b; *len = (size_t)n;
    return 0;
}
static int write_file(const char *p, const uint8_t *b, size_t n) {
    FILE *f = fopen(p, "wb");
    if (!f) return -1;
    size_t w = n ? fwrite(b, 1, n, f) : 0;
    fclose(f);
    return (w == n) ? 0 : -1;
}

int main(int argc, char **argv) {
    if (argc != 5) {
        fprintf(stderr, "usage: %s <alg_hex> <in> <enc_out> <dec_out>\n", argv[0]);
        return 3;
    }
    unsigned alg_u = 0;
    if (sscanf(argv[1], "%x", &alg_u) != 1) { fprintf(stderr, "bad alg\n"); return 3; }
    compression_algorithm alg = (compression_algorithm)alg_u;

    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen fail: %s\n", dlerror()); return 4; }
    dlerror();
    enc_fn enc = (enc_fn)dlsym(h, "compression_encode_buffer");
    const char *e1 = dlerror();
    dec_fn dec = (dec_fn)dlsym(h, "compression_decode_buffer");
    const char *e2 = dlerror();
    if (!enc || !dec || e1 || e2) {
        fprintf(stderr, "dlsym fail %s %s\n", e1?e1:"", e2?e2:"");
        dlclose(h);
        return 4;
    }

    uint8_t *src = NULL; size_t src_len = 0;
    if (read_file(argv[2], &src, &src_len) != 0) { fprintf(stderr, "read in fail\n"); dlclose(h); return 5; }

    size_t enc_cap = src_len + 4096;
    uint8_t *encb = (uint8_t*)malloc(enc_cap);
    if (!encb) { free(src); dlclose(h); return 5; }
    size_t enc_len = enc(encb, enc_cap, src, src_len, NULL, alg);
    if (enc_len == 0) {
        /* still write empty for transcript */
        write_file(argv[3], encb, 0);
        printf("enc_len=0 dec_len=0 fallback=0 mok=0\n");
        fflush(stdout);
        free(src); free(encb); dlclose(h);
        return 2;
    }
    if (write_file(argv[3], encb, enc_len) != 0) { fprintf(stderr, "write enc fail\n"); free(src); free(encb); dlclose(h); return 5; }

    uint8_t *decb = NULL;
    size_t dec_cap = src_len ? src_len : 1;
    decb = (uint8_t*)malloc(dec_cap + 32);
    if (!decb) { free(src); free(encb); dlclose(h); return 5; }
    memset(decb, 0xA5, dec_cap + 32);
    size_t dec_len = 0;
    int fallback = 0;
    if (src_len == 0) {
        dec_len = dec(decb, 0, encb, enc_len, NULL, alg);
    } else {
        dec_len = dec(decb, src_len, encb, enc_len, NULL, alg);
        if (dec_len == 0 && alg != 0xE05) {
            size_t d2 = dec(decb, src_len, encb, enc_len, NULL, (compression_algorithm)0xE05);
            if (d2 != 0) { dec_len = d2; fallback = 1; }
        }
    }
    int mok = 0;
    if (dec_len == src_len && (src_len == 0 || memcmp(decb, src, src_len) == 0)) mok = 1;
    write_file(argv[4], decb, dec_len);

    printf("enc_len=%zu dec_len=%zu fallback=%d mok=%d\n", enc_len, dec_len, fallback, mok);
    fflush(stdout);
    free(src); free(encb); free(decb);
    dlclose(h);
    return (mok || (src_len==0 && dec_len==0)) ? 0 : 6;
}
