/* econenc — black-box Apple encoder probe (linked + dlopen).
 * build: xcrun clang -g -O2 -o econenc econenc.c -lcompression
 * usage: ./econenc <in.bin> <out.lz> <selector_hex> [dylib_path]
 * dylib via argv4 or $TARGET_DYLIB; else linked libcompression.
 * prints: enc=<n> dec=<n> match=<0/1> src=<n>
 */
#include <compression.h>
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef size_t (*enc_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, compression_algorithm);
typedef size_t (*dec_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, compression_algorithm);

static uint8_t *readfile(const char *p, size_t *n) {
    FILE *f = fopen(p, "rb");
    if (!f) { perror("fopen in"); exit(1); }
    fseek(f, 0, SEEK_END); long sz = ftell(f); fseek(f, 0, SEEK_SET);
    if (sz < 0) sz = 0;
    uint8_t *b = malloc((size_t)sz ? (size_t)sz : 1);
    if (sz && fread(b, 1, (size_t)sz, f) != (size_t)sz) { perror("fread"); exit(1); }
    fclose(f); *n = (size_t)sz; return b;
}
static void writefile(const char *p, uint8_t *b, size_t n) {
    FILE *f = fopen(p, "wb");
    if (!f) { perror("fopen out"); exit(1); }
    if (n && fwrite(b, 1, n, f) != n) { perror("fwrite"); exit(1); }
    fclose(f);
}
int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: %s <in> <out> <sel> [dylib]\n", argv[0]); return 2; }
    const char *in_p = argv[1], *out_p = argv[2];
    long sel = strtol(argv[3], NULL, 0);
    const char *dylib = argc >= 5 ? argv[4] : getenv("TARGET_DYLIB");
    if (dylib && !dylib[0]) dylib = NULL;
    enc_fn enc = compression_encode_buffer;
    dec_fn dec = compression_decode_buffer;
    void *h = NULL;
    if (dylib) {
        h = dlopen(dylib, RTLD_NOW);
        if (!h) { fprintf(stderr, "dlopen %s: %s\n", dylib, dlerror()); return 3; }
        enc = (enc_fn)dlsym(h, "compression_encode_buffer");
        dec = (dec_fn)dlsym(h, "compression_decode_buffer");
        if (!enc || !dec) { fprintf(stderr, "dlsym fail: %s\n", dlerror()); return 3; }
    }
    size_t in_n = 0; uint8_t *in = readfile(in_p, &in_n);
    size_t enc_cap = in_n + 65536 + 1024;
    uint8_t *encb = malloc(enc_cap ? enc_cap : 1);
    size_t e = enc(encb, enc_cap, in, in_n, NULL, (compression_algorithm)sel);
    if (e == 0) { fprintf(stderr, "encode returned 0 src=%zu\n", in_n); return 4; }
    writefile(out_p, encb, e);
    uint8_t *decb = malloc(in_n ? in_n : 1);
    size_t d = dec(decb, in_n, encb, e, NULL, (compression_algorithm)sel);
    int match = (d == in_n && (in_n == 0 || memcmp(in, decb, in_n) == 0)) ? 1 : 0;
    printf("enc=%zu dec=%zu match=%d src=%zu sel=0x%lx %s\n",
        e, d, match, in_n, sel, dylib ? dylib : "linked");
    return match ? 0 : 5;
}
