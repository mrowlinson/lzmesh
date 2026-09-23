/* compraw14_dec.c — black-box Apple decoder for round-trip sanity ONLY. dlopen, dlsym decode, NULL scratch. No compression.h. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <dlfcn.h>
#include <string.h>
typedef size_t (*dec_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, int);
int main(int argc, char **argv) {
    if (argc != 3) { fprintf(stderr, "usage: %s lz out\n", argv[0]); return 2; }
    const char *lzpath = argv[1], *outpath = argv[2];
    (void)outpath;
    FILE *f = fopen(lzpath, "rb");
    if (!f) { perror("fopen lz"); return 1; }
    fseek(f, 0, SEEK_END); long n = ftell(f); fseek(f, 0, SEEK_SET);
    uint8_t *lz = malloc(n);
    if (fread(lz, 1, n, f) != (size_t)n) { perror("fread"); return 1; }
    fclose(f);
    size_t outcap = 16384;
    uint8_t *out = malloc(outcap);
    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen fail %s\n", dlerror()); return 1; }
    dec_fn dec = (dec_fn)dlsym(h, "compression_decode_buffer");
    if (!dec) { fprintf(stderr, "dlsym fail %s\n", dlerror()); return 1; }
    size_t d = dec(out, outcap, lz, (size_t)n, NULL, 0xE05);
    printf("dec=%zu\n", d);
    FILE *g = fopen(outpath, "wb");
    if (g) { fwrite(out, 1, d, g); fclose(g); }
    free(lz); free(out);
    return 0;
}
