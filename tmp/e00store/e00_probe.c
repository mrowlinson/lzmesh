/* e00_probe: black-box Apple libcompression harness, dlopen only.
 * build: clang -O2 -o e00_probe e00_probe.c -ldl
 * cmds:
 *   ./e00_probe enc <algo_hex> <in> <out>          -> prints ENC line
 *   ./e00_probe dec <algo_hex> <encfile> <exp_size> <out> -> prints DEC line
 *   ./e00_probe scratch <algo_hex>                 -> prints SCRATCH line
 */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef int compression_algorithm;
typedef size_t (*enc_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, compression_algorithm);
typedef size_t (*dec_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, compression_algorithm);
typedef size_t (*sz_fn)(compression_algorithm);

static uint8_t *readfile(const char *p, size_t *n) {
    FILE *f = fopen(p, "rb");
    if (!f) { perror(p); return NULL; }
    fseek(f, 0, SEEK_END);
    long s = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (s < 0) s = 0;
    uint8_t *b = malloc((size_t)s + 1);
    if (!b) { fclose(f); return NULL; }
    size_t r = s ? fread(b, 1, (size_t)s, f) : 0;
    fclose(f);
    *n = r;
    return b;
}
static int writefile(const char *p, const uint8_t *b, size_t n) {
    FILE *f = fopen(p, "wb");
    if (!f) { perror(p); return -1; }
    if (n && fwrite(b, 1, n, f) != n) { perror("fwrite"); fclose(f); return -1; }
    fclose(f);
    return 0;
}

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr, "usage: %s enc|dec|scratch ...\n", argv[0]);
        return 2;
    }
    const char *dylib = "/usr/lib/libcompression.dylib";
    void *h = dlopen(dylib, RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen fail %s: %s\n", dylib, dlerror()); return 3; }
    enc_fn cenc = (enc_fn)dlsym(h, "compression_encode_buffer");
    dec_fn cdec = (dec_fn)dlsym(h, "compression_decode_buffer");
    sz_fn esz = (sz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
    sz_fn dsz = (sz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
    if (!cenc || !cdec) { fprintf(stderr, "dlsym fail\n"); return 3; }

    if (!strcmp(argv[1], "scratch")) {
        unsigned a = (unsigned)strtoul(argv[2], 0, 0);
        size_t e = esz ? esz((compression_algorithm)a) : 999999;
        size_t d = dsz ? dsz((compression_algorithm)a) : 999999;
        printf("SCRATCH algo=0x%x enc_scratch=%zu dec_scratch=%zu dylib=%s\n", a, e, d, dylib);
        return 0;
    }
    if (!strcmp(argv[1], "enc")) {
        if (argc < 5) return 2;
        unsigned a = (unsigned)strtoul(argv[2], 0, 0);
        size_t in_n = 0;
        uint8_t *in = readfile(argv[3], &in_n);
        if (!in && in_n != 0) return 4;
        if (!in) { in = malloc(1); in_n = 0; }
        size_t cap = in_n + 65536;
        if (cap < 1024) cap = 1024;
        uint8_t *out = malloc(cap);
        if (!out) return 4;
        size_t w = cenc(out, cap, in, in_n, NULL, (compression_algorithm)a);
        int ok = (w != 0) || (in_n == 0);
        /* empty input: enc may return 1 (just FF); w==0 would be fail */
        if (in_n == 0 && w == 0) ok = 0;
        printf("ENC algo=0x%x in=%zu out=%zu cap=%zu ok=%d\n", a, in_n, w, cap, ok);
        if (w > 0) {
            if (writefile(argv[4], out, w)) return 5;
        } else {
            /* write empty file so downstream sees fail explicitly */
            FILE *f = fopen(argv[4], "wb");
            if (f) fclose(f);
        }
        free(in); free(out);
        return ok ? 0 : 6;
    }
    if (!strcmp(argv[1], "dec")) {
        if (argc < 6) return 2;
        unsigned a = (unsigned)strtoul(argv[2], 0, 0);
        size_t cn = 0;
        uint8_t *cb = readfile(argv[3], &cn);
        if (!cb) return 4;
        size_t exp = (size_t)strtoull(argv[4], 0, 0);
        size_t cap = exp ? exp : 1;
        uint8_t *ob = malloc(cap + 1);
        if (!ob) return 4;
        memset(ob, 0xAA, cap);
        size_t w = cdec(ob, cap, cb, cn, NULL, (compression_algorithm)a);
        /* success iff w==exp (for exp>0) or w==0 (for exp==0). note silent-trunc hazard. */
        int ok = (w == exp);
        printf("DEC algo=0x%x comp=%zu wrote=%zu expected=%zu ok=%d\n", a, cn, w, exp, ok);
        if (w > 0) {
            if (writefile(argv[5], ob, w)) return 5;
        } else {
            FILE *f = fopen(argv[5], "wb");
            if (f) fclose(f);
        }
        free(cb); free(ob);
        return ok ? 0 : 6;
    }
    fprintf(stderr, "unknown cmd %s\n", argv[1]);
    return 2;
}
