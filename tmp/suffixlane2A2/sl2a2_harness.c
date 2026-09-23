/* suffixlane2A2 black-box harness — dlopen Apple libcompression, call compression_decode_buffer only.
 * Usage: ./sl2a2_harness <encoded.bin> <decoded_out.bin> [dst_capacity]
 * Prints: dylib, src_size, dst_capacity, ret
 * No LZMESH impl linked. Clean-room black-box.
 */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define COMPRESSION_LZMESH_ID 0xE05

typedef size_t (*decode_fn_t)(uint8_t *dst, size_t dst_size,
                              const uint8_t *src, size_t src_size,
                              void *scratch, int alg);

static void *xread(const char *path, size_t *out_n) {
    FILE *f = fopen(path, "rb");
    if (!f) { perror(path); exit(2); }
    fseek(f, 0, SEEK_END);
    long n = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (n < 0) { perror("ftell"); exit(2); }
    uint8_t *b = (uint8_t*)malloc(n ? (size_t)n : 1);
    if (n > 0 && fread(b, 1, (size_t)n, f) != (size_t)n) { perror("fread"); exit(2); }
    fclose(f);
    *out_n = (size_t)n;
    return b;
}

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr, "usage: %s <encoded.bin> <decoded_out.bin> [dst_capacity]\n", argv[0]);
        return 2;
    }
    const char *dylib = getenv("TARGET_DYLIB");
    if (!dylib || !dylib[0]) dylib = "/usr/lib/libcompression.dylib";
    size_t src_n = 0;
    uint8_t *src = (uint8_t*)xread(argv[1], &src_n);
    size_t dst_cap = 4 * 1024 * 1024;
    if (argc >= 4) dst_cap = (size_t)strtoull(argv[3], NULL, 0);
    uint8_t *dst = (uint8_t*)malloc(dst_cap ? dst_cap : 1);
    memset(dst, 0xCC, dst_cap ? dst_cap : 1);

    void *h = dlopen(dylib, RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen %s failed: %s\n", dylib, dlerror()); return 3; }
    dlerror();
    decode_fn_t dec = (decode_fn_t)dlsym(h, "compression_decode_buffer");
    const char *e = dlerror();
    if (!dec || e) { fprintf(stderr, "dlsym compression_decode_buffer failed: %s\n", e ? e : "?"); return 3; }

    size_t ret = dec(dst, dst_cap, src, src_n, NULL, COMPRESSION_LZMESH_ID);

    printf("dylib=%s src_size=%zu dst_cap=%zu ret=%zu\n", dylib, src_n, dst_cap, ret);
    fflush(stdout);

    FILE *o = fopen(argv[2], "wb");
    if (!o) { perror(argv[2]); return 2; }
    if (ret > 0 && ret <= dst_cap) {
        if (fwrite(dst, 1, ret, o) != ret) { perror("fwrite"); return 2; }
    }
    fclose(o);
    free(src);
    free(dst);
    dlclose(h);
    return 0;
}
