/* meshcodec.c — dlopen CLI for black-box Apple libcompression.
 * Usage:
 *   meshcodec enc <alg-hex> <infile> <outfile>   — compression_encode_buffer
 *   meshcodec dec <alg-hex> <infile> <outfile> <dstcap> — compression_decode_buffer
 * Prints sizes to stdout. No other deps. TARGET_DYLIB via dlopen only. */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef int compression_algorithm;
typedef size_t (*enc_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, compression_algorithm);
typedef size_t (*dec_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, compression_algorithm);

static uint8_t *slurp(const char *p, size_t *n) {
    FILE *f = fopen(p, "rb");
    if (!f) { perror(p); exit(1); }
    fseek(f, 0, SEEK_END); long s = ftell(f); fseek(f, 0, SEEK_SET);
    if (s < 0) s = 0;
    uint8_t *b = malloc((size_t)s ? (size_t)s : 1);
    if (s && fread(b, 1, (size_t)s, f) != (size_t)s) { perror("fread"); exit(1); }
    fclose(f); *n = (size_t)s; return b;
}
static void dump(const char *p, const uint8_t *b, size_t n) {
    FILE *f = fopen(p, "wb");
    if (!f) { perror(p); exit(1); }
    if (n && fwrite(b, 1, n, f) != n) { perror("fwrite"); exit(1); }
    fclose(f);
}

int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "usage: %s enc|dec alg-hex infile outfile [dstcap]\n", argv[0]); return 2; }
    const char *cands[] = { "/usr/lib/libcompression.dylib", "libcompression.dylib", NULL };
    void *h = NULL;
    for (int i = 0; cands[i]; i++) { h = dlopen(cands[i], RTLD_NOW); if (h) { fprintf(stderr, "dylib: %s\n", cands[i]); break; } }
    if (!h) { fprintf(stderr, "dlopen fail: %s\n", dlerror()); return 3; }
    enc_fn enc = (enc_fn)dlsym(h, "compression_encode_buffer");
    dec_fn dec = (dec_fn)dlsym(h, "compression_decode_buffer");
    if (!enc || !dec) { fprintf(stderr, "dlsym fail: %s\n", dlerror()); return 3; }
    compression_algorithm alg = (compression_algorithm)strtoul(argv[2], NULL, 0);
    size_t in_n; uint8_t *in = slurp(argv[3], &in_n);
    if (!strcmp(argv[1], "enc")) {
        size_t cap = in_n + 4096 + 64;
        uint8_t *out = malloc(cap);
        size_t e = enc(out, cap, in, in_n, NULL, alg);
        printf("enc alg=0x%x in=%zu out=%zu\n", alg, in_n, e);
        if (e) dump(argv[4], out, e);
        return e ? 0 : 4;
    } else if (!strcmp(argv[1], "dec")) {
        size_t cap = argc > 5 ? strtoul(argv[5], NULL, 0) : (in_n * 8 + 1024);
        uint8_t *out = malloc(cap ? cap : 1);
        size_t d = dec(out, cap, in, in_n, NULL, alg);
        printf("dec alg=0x%x in=%zu out=%zu cap=%zu\n", alg, in_n, d, cap);
        if (d && d <= cap) dump(argv[4], out, d);
        return d ? 0 : 4;
    }
    fprintf(stderr, "bad cmd\n"); return 2;
}
