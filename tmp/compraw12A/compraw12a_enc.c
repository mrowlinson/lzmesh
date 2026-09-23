/* compraw12a_enc.c — black-box Apple encoder ONLY. Own build. No compression.h. */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
typedef size_t (*enc_fn_t)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);
int main(int argc, char **argv) {
    if (argc != 3) { fprintf(stderr, "usage: %s <in> <out>\n", argv[0]); return 2; }
    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen fail %s\n", dlerror()); return 3; }
    enc_fn_t enc = (enc_fn_t)dlsym(h, "compression_encode_buffer");
    if (!enc) { fprintf(stderr, "dlsym fail %s\n", dlerror()); return 4; }
    FILE *f = fopen(argv[1], "rb");
    if (!f) { perror("fopen in"); return 5; }
    fseek(f, 0, SEEK_END); long n = ftell(f); fseek(f, 0, SEEK_SET);
    if (n < 0) { perror("ftell"); return 6; }
    uint8_t *src = (uint8_t*)malloc((size_t)n ? (size_t)n : 1);
    uint8_t *dst = (uint8_t*)malloc((size_t)n + 1024);
    if (!src || !dst) { fprintf(stderr, "malloc fail\n"); return 7; }
    if (n > 0 && fread(src, 1, (size_t)n, f) != (size_t)n) { perror("fread"); return 8; }
    fclose(f);
    size_t e = enc(dst, (size_t)n + 1024, src, (size_t)n, NULL, 0xE05);
    if (e == 0) { fprintf(stderr, "encode returned 0\n"); return 9; }
    FILE *g = fopen(argv[2], "wb");
    if (!g) { perror("fopen out"); return 10; }
    if (fwrite(dst, 1, e, g) != e) { perror("fwrite"); return 11; }
    fclose(g);
    printf("%zu\n", e);
    free(src); free(dst);
    return 0;
}
