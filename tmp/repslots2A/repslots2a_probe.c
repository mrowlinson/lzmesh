/* probe2a — dlopen black-box harness, Apple libcompression only.
 * build: cc -O2 -o probe2a repslots2a_probe.c -ldl
 * usage:
 *   ./probe2a info
 *   ./probe2a enc <algo_hex> <infile> <outfile>
 *   ./probe2a dec <algo_hex> <infile> <outfile> <out_cap>
 */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define TARGET_DYLIB "/usr/lib/libcompression.dylib"

typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);
typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);
typedef size_t (*sz_fn)(int);

static void *h = NULL;
static enc_fn p_enc = NULL;
static dec_fn p_dec = NULL;
static sz_fn p_encsz = NULL, p_decsz = NULL;

static int load(void) {
    h = dlopen(TARGET_DYLIB, RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen fail %s\n", dlerror()); return 1; }
    p_enc = (enc_fn)dlsym(h, "compression_encode_buffer");
    p_dec = (dec_fn)dlsym(h, "compression_decode_buffer");
    p_encsz = (sz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
    p_decsz = (sz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
    if (!p_enc || !p_dec) { fprintf(stderr, "dlsym fail\n"); return 1; }
    return 0;
}

static uint8_t *readfile(const char *p, size_t *out_n) {
    FILE *f = fopen(p, "rb");
    if (!f) { perror("fopen in"); return NULL; }
    fseek(f, 0, SEEK_END); long n = ftell(f); fseek(f, 0, SEEK_SET);
    if (n < 0) n = 0;
    uint8_t *b = (uint8_t*)malloc(n ? n : 1);
    if (n && fread(b, 1, n, f) != (size_t)n) { perror("fread"); fclose(f); free(b); return NULL; }
    fclose(f); *out_n = (size_t)n; return b;
}

static int writefile(const char *p, uint8_t *b, size_t n) {
    FILE *f = fopen(p, "wb");
    if (!f) { perror("fopen out"); return 1; }
    if (n && fwrite(b, 1, n, f) != n) { perror("fwrite"); fclose(f); return 1; }
    fclose(f); return 0;
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: info|enc|dec\n"); return 2; }
    if (load()) return 1;
    if (!strcmp(argv[1], "info")) {
        int algs[] = {0xE00,0xE01,0xE05,0xE09,0xE02,0xE0F};
        printf("target=%s enc=%p dec=%p\n", TARGET_DYLIB, (void*)p_enc, (void*)p_dec);
        for (int i = 0; i < 6; i++) {
            int a = algs[i];
            size_t es = p_encsz ? p_encsz(a) : 0, ds = p_decsz ? p_decsz(a) : 0;
            printf("alg=%04X enc_scratch=%zu dec_scratch=%zu\n", a, es, ds);
        }
        return 0;
    } else if (!strcmp(argv[1], "enc")) {
        if (argc != 5) { fprintf(stderr, "usage: enc <hex> <in> <out>\n"); return 2; }
        int alg = (int)strtol(argv[2], NULL, 16);
        size_t in_n = 0; uint8_t *in = readfile(argv[3], &in_n);
        if (!in && in_n) return 1;
        size_t cap = in_n + 1024 + 16;
        if (cap < 1024) cap = 1024;
        uint8_t *out = (uint8_t*)malloc(cap);
        size_t e = p_enc(out, cap, in ? in : (uint8_t*)"", in_n, NULL, alg);
        printf("enc=%zu in=%zu\n", e, in_n);
        if (e > 0) { if (writefile(argv[4], out, e)) return 1; }
        else { /* still write empty for tracing */ FILE *f=fopen(argv[4],"wb"); if(f) fclose(f); }
        free(in); free(out);
        return 0;
    } else if (!strcmp(argv[1], "dec")) {
        if (argc != 6) { fprintf(stderr, "usage: dec <hex> <in> <out> <cap>\n"); return 2; }
        int alg = (int)strtol(argv[2], NULL, 16);
        size_t in_n = 0; uint8_t *in = readfile(argv[3], &in_n);
        if (!in && in_n) return 1;
        size_t cap = (size_t)strtoull(argv[5], NULL, 10);
        if (cap == 0) cap = 1;
        uint8_t *out = (uint8_t*)malloc(cap);
        size_t d = p_dec(out, cap, in ? in : (uint8_t*)"", in_n, NULL, alg);
        printf("dec=%zu cap=%zu\n", d, cap);
        if (d > 0 && d <= cap) { if (writefile(argv[4], out, d)) return 1; }
        free(in); free(out);
        return 0;
    }
    fprintf(stderr, "unknown cmd\n");
    return 2;
}
