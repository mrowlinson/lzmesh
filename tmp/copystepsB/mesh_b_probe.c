/* mesh_b_probe.c — copysteps-B black-box harness (local, clean-room)
 * build: xcrun clang -g -O0 -o mesh_b_probe mesh_b_probe.c -lcompression
 * usage: ./mesh_b_probe <input.bin> <output.bin> [dylib_path]
 * decodes input with COMPRESSION_LZMESH (0xE05) via system libcompression,
 * or via dlopened dylib if dylib_path given. Writes decoded bytes to output.
 * stdout: "dec=<n> in=<m> out_cap=<k>" ; stderr for errors.
 * No LZMESH format knowledge here — pure pass-through to Apple decoder.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <dlfcn.h>

#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((int)0xE05)
#endif

typedef size_t (*decode_fn_t)(uint8_t *, size_t, const uint8_t *, size_t, void *, int);

static void *read_file(const char *path, size_t *out_len) {
    FILE *f = fopen(path, "rb");
    if (!f) return NULL;
    fseek(f, 0, SEEK_END);
    long n = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (n < 0) { fclose(f); return NULL; }
    uint8_t *b = (uint8_t *)malloc((size_t)n ? (size_t)n : 1);
    if (!b) { fclose(f); return NULL; }
    size_t r = fread(b, 1, (size_t)n, f);
    fclose(f);
    *out_len = r;
    return b;
}

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr, "usage: %s <input.bin> <output.bin> [dylib]\n", argv[0]);
        return 2;
    }
    size_t in_len = 0;
    uint8_t *in = read_file(argv[1], &in_len);
    if (!in) { fprintf(stderr, "read fail %s\n", argv[1]); return 2; }

    decode_fn_t dec = NULL;
    void *h = NULL;
    if (argc >= 4) {
        h = dlopen(argv[3], RTLD_NOW);
        if (!h) { fprintf(stderr, "dlopen fail %s: %s\n", argv[3], dlerror()); return 2; }
        dec = (decode_fn_t)dlsym(h, "compression_decode_buffer");
        if (!dec) { fprintf(stderr, "dlsym fail: %s\n", dlerror()); return 2; }
    } else {
        /* link-time */
        extern size_t compression_decode_buffer(uint8_t *, size_t, const uint8_t *, size_t, void *, int);
        dec = compression_decode_buffer;
    }

    size_t cap = 4 * 1024 * 1024;
    /* allow override via env OUT_CAP */
    const char *e = getenv("OUT_CAP");
    if (e && e[0]) { long v = atol(e); if (v > 0 && v < 64*1024*1024) cap = (size_t)v; }
    uint8_t *out = malloc(cap);
    if (!out) return 2;
    memset(out, 0xCC, cap);
    size_t d = dec(out, cap, in, in_len, NULL, COMPRESSION_LZMESH);
    printf("dec=%zu in=%zu out_cap=%zu\n", d, in_len, cap);
    FILE *f = fopen(argv[2], "wb");
    if (!f) { fprintf(stderr, "write fail %s\n", argv[2]); return 2; }
    if (d > 0 && d <= cap) fwrite(out, 1, d, f);
    fclose(f);
    free(in); free(out);
    if (h) dlclose(h);
    return 0;
}
