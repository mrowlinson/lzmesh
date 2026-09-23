/* repslots2B_probe.c — black-box dlopen CLI, no libcompression link.
 * build: clang -O2 -o probe repslots2B_probe.c -ldl
 * usage:
 *   probe info <alg_hex>
 *   probe enc <alg_hex> <in_path> <out_path>
 *   probe dec <alg_hex> <in_path> <out_path> <dst_cap>
 */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);
typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);
typedef size_t (*sz_fn)(int);

static void *h = NULL;
static enc_fn f_enc = NULL;
static dec_fn f_dec = NULL;
static sz_fn f_esz = NULL, f_dsz = NULL;

static int bind_lib(const char **used_path) {
    const char *cands[] = {"/usr/lib/libcompression.dylib", "libcompression.dylib", NULL};
    for (int i = 0; cands[i]; i++) {
        h = dlopen(cands[i], RTLD_NOW);
        if (h) {
            f_enc = (enc_fn)dlsym(h, "compression_encode_buffer");
            f_dec = (dec_fn)dlsym(h, "compression_decode_buffer");
            f_esz = (sz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
            f_dsz = (sz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
            if (f_enc && f_dec && f_esz && f_dsz) { *used_path = cands[i]; return 0; }
            dlclose(h); h = NULL;
        }
    }
    return -1;
}

static uint8_t *slurp(const char *p, size_t *n) {
    FILE *f = fopen(p, "rb");
    if (!f) return NULL;
    fseek(f, 0, SEEK_END);
    long s = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (s < 0) s = 0;
    uint8_t *b = (uint8_t*)malloc((size_t)s + 1);
    if (!b) { fclose(f); return NULL; }
    size_t r = s ? fread(b, 1, (size_t)s, f) : 0;
    fclose(f);
    *n = r;
    return b;
}

static int dump(const char *p, const uint8_t *b, size_t n) {
    FILE *f = fopen(p, "wb");
    if (!f) return -1;
    if (n && fwrite(b, 1, n, f) != n) { fclose(f); return -1; }
    fclose(f);
    return 0;
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: probe info|enc|dec ...\n"); return 2; }
    const char *used = NULL;
    if (bind_lib(&used) != 0) { fprintf(stderr, "ERR dlopen fail\n"); return 1; }
    if (!strcmp(argv[1], "info") && argc == 3) {
        int alg = (int)strtol(argv[2], NULL, 0);
        printf("dylib=%s enc=%p dec=%p\n", used, (void*)f_enc, (void*)f_dec);
        printf("alg=0x%x enc_scratch=%zu dec_scratch=%zu\n", alg, f_esz(alg), f_dsz(alg));
        return 0;
    }
    if (!strcmp(argv[1], "enc") && argc == 5) {
        int alg = (int)strtol(argv[2], NULL, 0);
        size_t in_n = 0;
        uint8_t *in = slurp(argv[3], &in_n);
        if (!in) { fprintf(stderr, "ERR read %s\n", argv[3]); return 1; }
        size_t cap = in_n * 2 + 1024;
        if (cap < 1024) cap = 1024;
        uint8_t *out = (uint8_t*)malloc(cap);
        if (!out) return 1;
        size_t e = f_enc(out, cap, in, in_n, NULL, alg);
        printf("enc alg=0x%x in=%zu out=%zu\n", alg, in_n, e);
        if (e > 0) {
            if (dump(argv[4], out, e) != 0) { fprintf(stderr, "ERR write %s\n", argv[4]); return 1; }
        } else {
            remove(argv[4]);
        }
        free(in); free(out);
        return 0;
    }
    if (!strcmp(argv[1], "dec") && argc == 6) {
        int alg = (int)strtol(argv[2], NULL, 0);
        size_t in_n = 0;
        uint8_t *in = slurp(argv[3], &in_n);
        if (!in) { fprintf(stderr, "ERR read %s\n", argv[3]); return 1; }
        size_t cap = (size_t)strtoull(argv[5], NULL, 0);
        if (cap == 0) cap = 1;
        uint8_t *out = (uint8_t*)malloc(cap);
        if (!out) return 1;
        size_t d = f_dec(out, cap, in, in_n, NULL, alg);
        printf("dec alg=0x%x in=%zu cap=%zu out=%zu\n", alg, in_n, cap, d);
        if (d > 0) {
            size_t w = d <= cap ? d : cap;
            if (dump(argv[4], out, w) != 0) { fprintf(stderr, "ERR write %s\n", argv[4]); return 1; }
        } else {
            remove(argv[4]);
        }
        free(in); free(out);
        return 0;
    }
    fprintf(stderr, "usage: probe info|enc|dec ...\n");
    return 2;
}
