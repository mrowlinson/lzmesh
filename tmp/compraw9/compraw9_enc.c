/* compraw9_enc — black-box Apple encoder CLI, own build.
 * dlopen TARGET_DYLIB + dlsym encode only, NULL scratch, no compression.h.
 * usage: compraw9_enc <algo_hex:e05> <in.bin> <out.lz>
 * prints: <ret> bytes to stdout; diagnostics to stderr.
 */
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <dlfcn.h>

typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);

static int read_all(const char *path, uint8_t **out, size_t *out_len) {
    FILE *f = fopen(path, "rb");
    if (!f) { fprintf(stderr, "open in fail %s\n", path); return 1; }
    if (fseek(f, 0, SEEK_END) != 0) { fclose(f); return 1; }
    long n = ftell(f);
    if (n < 0) { fclose(f); return 1; }
    rewind(f);
    uint8_t *b = (uint8_t*)malloc((size_t)n > 0 ? (size_t)n : 1);
    if (!b) { fclose(f); return 1; }
    size_t r = n > 0 ? fread(b, 1, (size_t)n, f) : 0;
    fclose(f);
    if ((long)r != n) { free(b); return 1; }
    *out = b; *out_len = (size_t)n;
    return 0;
}

int main(int argc, char **argv) {
    if (argc != 4) {
        fprintf(stderr, "usage: %s <algo_hex> <in.bin> <out.lz>\n", argv[0]);
        return 2;
    }
    char *ep = NULL;
    long algo = strtol(argv[1], &ep, 16);
    if (ep == argv[1] || algo < 0 || algo > 0xFFFFFF) {
        fprintf(stderr, "bad algo %s\n", argv[1]);
        return 2;
    }
    uint8_t *src = NULL; size_t slen = 0;
    if (read_all(argv[2], &src, &slen) != 0) return 1;
    size_t dcap = slen * 2 + 1024;
    if (dcap < 1024) dcap = 1024;
    uint8_t *dst = (uint8_t*)malloc(dcap);
    if (!dst) { free(src); return 1; }
    memset(dst, 0, dcap);
    const char *dylib = "/usr/lib/libcompression.dylib";
    void *h = dlopen(dylib, RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen fail %s: %s\n", dylib, dlerror()); free(src); free(dst); return 1; }
    dlerror();
    enc_fn enc = (enc_fn)dlsym(h, "compression_encode_buffer");
    const char *e = dlerror();
    if (!enc || e) { fprintf(stderr, "dlsym fail: %s\n", e ? e : "?"); free(src); free(dst); return 1; }
    size_t ret = enc(dst, dcap, src, slen, NULL, (int)algo);
    if (ret > 0 && ret <= dcap) {
        FILE *o = fopen(argv[3], "wb");
        if (!o) { fprintf(stderr, "open out fail %s\n", argv[3]); free(src); free(dst); return 1; }
        size_t w = fwrite(dst, 1, ret, o);
        fclose(o);
        if (w != ret) { fprintf(stderr, "short write\n"); free(src); free(dst); return 1; }
    }
    printf("%zu\n", ret);
    free(src); free(dst);
    return 0;
}
