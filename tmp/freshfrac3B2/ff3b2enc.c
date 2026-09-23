/* ff3b2enc.c — minimal black-box Apple encoder CLI (own work, clean-room) */
#include <compression.h>
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm);
typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm);
int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: %s in out [dylib] [algohex]\n", argv[0]); return 2; }
    const char *in_p = argv[1], *out_p = argv[2];
    const char *dylib = (argc > 3) ? argv[3] : NULL;
    unsigned algo = 0xE05;
    if (argc > 4) algo = (unsigned)strtoul(argv[4], NULL, 0);
    FILE *f = fopen(in_p, "rb");
    if (!f) { perror("fopen in"); return 1; }
    fseek(f, 0, SEEK_END); long in_n = ftell(f); fseek(f, 0, SEEK_SET);
    uint8_t *in = malloc(in_n ? in_n : 1);
    if (in_n && fread(in, 1, in_n, f) != (size_t)in_n) { perror("fread"); return 1; }
    fclose(f);
    size_t out_cap = (size_t)in_n + 1024 + 16;
    uint8_t *out = malloc(out_cap);
    enc_fn enc = compression_encode_buffer;
    dec_fn dec = compression_decode_buffer;
    void *h = NULL;
    if (dylib && strcmp(dylib, "-") != 0) {
        h = dlopen(dylib, RTLD_NOW);
        if (!h) { fprintf(stderr, "dlopen fail %s\n", dlerror()); return 1; }
        enc = (enc_fn)dlsym(h, "compression_encode_buffer");
        dec = (dec_fn)dlsym(h, "compression_decode_buffer");
        if (!enc || !dec) { fprintf(stderr, "dlsym fail\n"); return 1; }
    }
    size_t e = enc(out, out_cap, in, in_n, NULL, (compression_algorithm)algo);
    if (!e) { fprintf(stderr, "enc=0 in=%ld algo=0x%x\n", in_n, algo); return 3; }
    FILE *g = fopen(out_p, "wb");
    if (!g) { perror("fopen out"); return 1; }
    fwrite(out, 1, e, g); fclose(g);
    /* verify decode */
    uint8_t *decb = malloc(in_n ? in_n : 1);
    size_t d = dec(decb, in_n, out, e, NULL, (compression_algorithm)algo);
    int match = (d == (size_t)in_n && (in_n == 0 || memcmp(in, decb, in_n) == 0));
    fprintf(stderr, "in=%ld enc=%zu dec=%zu match=%d algo=0x%x dylib=%s\n",
            in_n, e, d, match, algo, dylib ? dylib : "(linked)");
    free(in); free(out); free(decb);
    if (h) dlclose(h);
    return match ? 0 : 4;
}
