/* enc_probe: dlopen TARGET_DYLIB, call compression_encode_buffer once.
 * usage: enc_probe <dylib> <selector_hex> <in_file> <out_file>
 * prints enc_size to stdout. stderr for diagnostics.
 * black-box only. scratch=NULL. */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef size_t (*encode_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, int);

static int read_all(const char *path, uint8_t **out, size_t *out_n) {
    FILE *f = fopen(path, "rb");
    if (!f) { perror(path); return -1; }
    if (fseek(f, 0, SEEK_END) != 0) { perror("fseek"); fclose(f); return -1; }
    long n = ftell(f);
    if (n < 0) { perror("ftell"); fclose(f); return -1; }
    rewind(f);
    uint8_t *b = (uint8_t *)malloc((size_t)n ? (size_t)n : 1);
    if (!b) { fclose(f); return -1; }
    size_t r = fread(b, 1, (size_t)n, f);
    fclose(f);
    if (r != (size_t)n) { fprintf(stderr, "short read %s\n", path); free(b); return -1; }
    *out = b; *out_n = (size_t)n;
    return 0;
}

int main(int argc, char **argv) {
    if (argc != 5) {
        fprintf(stderr, "usage: %s <dylib> <selector_hex> <in> <out>\n", argv[0]);
        return 1;
    }
    const char *dylib = argv[1];
    char *end = 0;
    long sel = strtol(argv[2], &end, 0);
    if (end == argv[2] || sel < 0 || sel > 0xFFFFFF) {
        fprintf(stderr, "bad selector %s\n", argv[2]);
        return 1;
    }
    uint8_t *src = 0; size_t src_n = 0;
    if (read_all(argv[3], &src, &src_n) != 0) return 1;

    void *h = dlopen(dylib, RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen failed %s: %s\n", dylib, dlerror()); free(src); return 1; }
    dlerror();
    encode_fn enc = (encode_fn)dlsym(h, "compression_encode_buffer");
    const char *e = dlerror();
    if (!enc || e) {
        fprintf(stderr, "dlsym compression_encode_buffer failed: %s\n", e ? e : "?");
        free(src);
        return 1;
    }
    size_t dst_cap = src_n + 65536 + 1024;
    uint8_t *dst = (uint8_t *)malloc(dst_cap);
    if (!dst) { free(src); return 1; }
    size_t z = enc(dst, dst_cap, src, src_n, NULL, (int)sel);
    if (z == 0) {
        fprintf(stderr, "encode returned 0 sel=%s in=%zu\n", argv[2], src_n);
        free(src); free(dst);
        return 2;
    }
    if (z > dst_cap) {
        fprintf(stderr, "encode overflow %zu > %zu\n", z, dst_cap);
        free(src); free(dst);
        return 1;
    }
    FILE *o = fopen(argv[4], "wb");
    if (!o) { perror(argv[4]); free(src); free(dst); return 1; }
    size_t w = fwrite(dst, 1, z, o);
    fclose(o);
    free(src); free(dst);
    if (w != z) { fprintf(stderr, "short write\n"); return 1; }
    printf("%zu\n", z);
    return 0;
}
