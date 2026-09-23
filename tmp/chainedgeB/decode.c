/* chainedgeB decode harness — black-box Apple decoder only.
 * Build: xcrun clang -g -O0 -o decode decode.c -lcompression
 * Usage: ./decode <in.lzmesh> <out.bin> <capacity> [--dylib PATH] [--algo 0xE05]
 * If --dylib given or $TARGET_DYLIB set, dlopen it and dlsym decode entry.
 * Else use linked compression_decode_buffer (host dyld cache).
 * Prints: ret=<n> cap=<m> inlen=<k> algo=<a> dylib=<path-or-linked>
 * Writes ret bytes to out file (if ret>0). Exit 0 always (probe, not test).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <dlfcn.h>
#include <compression.h>

#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

typedef size_t (*decode_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, compression_algorithm);
typedef size_t (*scratch_fn)(compression_algorithm);

static void usage(const char *p) {
    fprintf(stderr, "usage: %s <in> <out> <capacity> [--dylib PATH] [--algo HEX]\n", p);
}

int main(int argc, char **argv) {
    if (argc < 4) { usage(argv[0]); return 2; }
    const char *in_path = argv[1];
    const char *out_path = argv[2];
    size_t cap = (size_t)strtoull(argv[3], NULL, 0);
    const char *dylib_path = getenv("TARGET_DYLIB");
    long algo_long = 0xE05;
    for (int i = 4; i < argc; i++) {
        if (strcmp(argv[i], "--dylib") == 0 && i + 1 < argc) {
            dylib_path = argv[++i];
        } else if (strcmp(argv[i], "--algo") == 0 && i + 1 < argc) {
            algo_long = strtol(argv[++i], NULL, 0);
        }
    }
    compression_algorithm algo = (compression_algorithm)algo_long;

    FILE *f = fopen(in_path, "rb");
    if (!f) { perror("fopen in"); return 2; }
    fseek(f, 0, SEEK_END);
    long inlen = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (inlen < 0) { perror("ftell"); return 2; }
    uint8_t *src = (uint8_t *)malloc((size_t)inlen ? (size_t)inlen : 1);
    if (!src) { perror("malloc src"); return 2; }
    size_t got = fread(src, 1, (size_t)inlen, f);
    fclose(f);
    if ((long)got != inlen) { fprintf(stderr, "short read\n"); return 2; }

    uint8_t *dst = (uint8_t *)malloc(cap ? cap : 1);
    if (!dst) { perror("malloc dst"); return 2; }
    memset(dst, 0xA5, cap ? cap : 1);

    decode_fn dec = compression_decode_buffer;
    const char *used = "linked";
    void *h = NULL;
    if (dylib_path && dylib_path[0]) {
        h = dlopen(dylib_path, RTLD_NOW);
        if (!h) {
            fprintf(stderr, "dlopen failed: %s\n", dlerror());
            return 2;
        }
        void *sym = dlsym(h, "compression_decode_buffer");
        if (!sym) {
            fprintf(stderr, "dlsym failed: %s\n", dlerror());
            return 2;
        }
        dec = (decode_fn)sym;
        used = dylib_path;
    }

    size_t ret = dec(dst, cap, src, (size_t)inlen, NULL, algo);

    if (ret > 0) {
        FILE *o = fopen(out_path, "wb");
        if (!o) { perror("fopen out"); return 2; }
        size_t w = fwrite(dst, 1, ret, o);
        fclose(o);
        if (w != ret) { fprintf(stderr, "short write\n"); return 2; }
    } else {
        /* still truncate/create out file empty for sha stability */
        FILE *o = fopen(out_path, "wb");
        if (o) fclose(o);
    }

    printf("ret=%zu cap=%zu inlen=%ld algo=0x%lx dylib=%s\n",
           ret, cap, inlen, (long)algo, used);
    fflush(stdout);
    if (h) dlclose(h);
    free(src);
    free(dst);
    return 0;
}
