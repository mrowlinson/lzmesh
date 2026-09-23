#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);

int main(int argc, char **argv) {
    if (argc != 4) { fprintf(stderr, "usage: %s in out algo_hex\n", argv[0]); return 2; }
    const char *inpath = argv[1];
    const char *outpath = argv[2];
    int algo = (int)strtol(argv[3], 0, 0);
    FILE *f = fopen(inpath, "rb");
    if (!f) { perror("fopen in"); return 1; }
    fseek(f, 0, SEEK_END);
    long n = ftell(f);
    fseek(f, 0, SEEK_SET);
    uint8_t *src = malloc(n > 0 ? (size_t)n : 1);
    if (n > 0 && fread(src, 1, (size_t)n, f) != (size_t)n) { perror("fread"); return 1; }
    fclose(f);
    size_t dstcap = (size_t)n + 1024;
    if (dstcap < 1024) dstcap = 1024;
    uint8_t *dst = malloc(dstcap);
    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen fail %s\n", dlerror()); return 1; }
    enc_fn enc = (enc_fn)dlsym(h, "compression_encode_buffer");
    if (!enc) { fprintf(stderr, "dlsym fail %s\n", dlerror()); return 1; }
    size_t e = enc(dst, dstcap, src, (size_t)n, NULL, algo);
    FILE *g = fopen(outpath, "wb");
    if (!g) { perror("fopen out"); return 1; }
    if (e > 0) fwrite(dst, 1, e, g);
    fclose(g);
    printf("%zu\n", e);
    return 0;
}
