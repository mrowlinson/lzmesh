/* amortenc — black-box Apple encoder CLI (linked + dlopen capable)
 * usage: ./amortenc <in> <out> [selector_hex] [dylib_path]
 * selector default E05. dylib: argv4 or $TARGET_DYLIB or linked.
 * build: xcrun clang -g -O2 -o amortenc amortenc.c -lcompression
 */
#include <compression.h>
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static void *read_file(const char *p, size_t *n) {
    FILE *f = fopen(p, "rb");
    if (!f) { perror(p); exit(1); }
    fseek(f, 0, SEEK_END); long s = ftell(f); fseek(f, 0, SEEK_SET);
    if (s < 0) s = 0;
    uint8_t *b = malloc((size_t)s > 0 ? (size_t)s : 1);
    if (s > 0 && fread(b, 1, (size_t)s, f) != (size_t)s) { perror("fread"); exit(1); }
    fclose(f); *n = (size_t)s; return b;
}
int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: %s <in> <out> [sel_hex] [dylib]\n", argv[0]); return 2; }
    const char *in_p = argv[1], *out_p = argv[2];
    unsigned sel = 0xE05;
    if (argc >= 4) sel = (unsigned)strtoul(argv[3], NULL, 16);
    const char *dylib = NULL;
    if (argc >= 5) dylib = argv[4];
    else dylib = getenv("TARGET_DYLIB");
    size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm) = NULL;
    size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm) = NULL;
    void *h = NULL;
    if (dylib && dylib[0]) {
        h = dlopen(dylib, RTLD_NOW);
        if (!h) { fprintf(stderr, "dlopen fail %s: %s\n", dylib, dlerror()); return 1; }
        enc_fn = dlsym(h, "compression_encode_buffer");
        dec_fn = dlsym(h, "compression_decode_buffer");
        if (!enc_fn || !dec_fn) { fprintf(stderr, "dlsym fail: %s\n", dlerror()); return 1; }
        fprintf(stderr, "dylib=%s\n", dylib);
    } else {
        enc_fn = compression_encode_buffer;
        dec_fn = compression_decode_buffer;
        fprintf(stderr, "dylib=linked\n");
    }
    size_t in_n = 0; uint8_t *in = read_file(in_p, &in_n);
    size_t out_cap = in_n + 2048;
    if (out_cap < 32) out_cap = 32;
    uint8_t *out = malloc(out_cap);
    size_t e = enc_fn(out, out_cap, in, in_n, NULL, (compression_algorithm)sel);
    if (e == 0 && in_n != 0) fprintf(stderr, "encode returned 0\n");
    FILE *f = fopen(out_p, "wb");
    if (!f) { perror(out_p); return 1; }
    if (e > 0) fwrite(out, 1, e, f);
    fclose(f);
    /* verify decode */
    uint8_t *dec = malloc(in_n > 0 ? in_n : 1);
    size_t d = 0;
    int match = 0;
    if (e > 0) {
        d = dec_fn(dec, in_n, out, e, NULL, (compression_algorithm)sel);
        match = (d == in_n && (in_n == 0 || memcmp(in, dec, in_n) == 0));
    } else if (in_n == 0) {
        match = 0;
    }
    printf("in=%zu enc=%zu dec=%zu match=%d sel=%x\n", in_n, e, d, match, sel);
    free(in); free(out); free(dec);
    if (h) dlclose(h);
    return 0;
}
