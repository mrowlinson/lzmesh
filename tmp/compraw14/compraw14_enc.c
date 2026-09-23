/* compraw14_enc.c — black-box Apple encoder ONLY. dlopen TARGET_DYLIB, dlsym encode, NULL scratch. No compression.h. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <dlfcn.h>
typedef size_t (*enc_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, int);
int main(int argc, char **argv) {
    if (argc != 4) { fprintf(stderr, "usage: %s in out tmpout_unused\n", argv[0]); return 2; }
    /* argv1=in argv2=out */
    const char *inpath = argv[1], *outpath = argv[2];
    FILE *f = fopen(inpath, "rb");
    if (!f) { perror("fopen in"); return 1; }
    fseek(f, 0, SEEK_END); long n = ftell(f); fseek(f, 0, SEEK_SET);
    uint8_t *in = malloc(n);
    if (fread(in, 1, n, f) != (size_t)n) { perror("fread"); return 1; }
    fclose(f);
    size_t outcap = (size_t)n + 1024;
    uint8_t *out = malloc(outcap);
    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen fail %s\n", dlerror()); return 1; }
    enc_fn enc = (enc_fn)dlsym(h, "compression_encode_buffer");
    if (!enc) { fprintf(stderr, "dlsym fail %s\n", dlerror()); return 1; }
    size_t e = enc(out, outcap, in, (size_t)n, NULL, 0xE05);
    if (e == 0) { printf("len=0 FAIL\n"); return 3; }
    FILE *g = fopen(outpath, "wb");
    if (!g) { perror("fopen out"); return 1; }
    if (fwrite(out, 1, e, g) != e) { perror("fwrite"); return 1; }
    fclose(g);
    printf("len=%zu\n", e);
    free(in); free(out);
    return 0;
}
