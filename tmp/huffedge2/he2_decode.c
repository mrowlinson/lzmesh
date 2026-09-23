/* huffedge2 decode probe harness — dlopen TARGET_DYLIB, call compression_decode_buffer.
 * Usage: ./he2_decode <input.bin> [dst_capacity] [algorithm]
 * Prints: ret, outlen, sha256 prefix, first/last bytes.
 * Env: TARGET_DYLIB (default /usr/lib/libcompression.dylib)
 * Build: xcrun clang -g -O0 -o he2_decode he2_decode.c -ldl
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <dlfcn.h>

typedef int compression_algorithm;
typedef size_t (*decode_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, compression_algorithm);
typedef size_t (*scratch_fn)(compression_algorithm);

static void hexdump(const uint8_t *b, size_t n, size_t maxshow) {
    size_t m = n < maxshow ? n : maxshow;
    for (size_t i = 0; i < m; i++) printf("%02x%s", b[i], (i+1<m)?" ":"");
    if (n > maxshow) printf(" ... (%zu bytes total)", n);
    printf("\n");
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: %s <input.bin> [dstcap] [algo]\n", argv[0]); return 2; }
    const char *path = argv[1];
    size_t dstcap = argc > 2 ? (size_t)strtoul(argv[2], 0, 0) : 256;
    compression_algorithm algo = argc > 3 ? (compression_algorithm)strtoul(argv[3], 0, 0) : (compression_algorithm)0xE05;
    const char *dylib = getenv("TARGET_DYLIB");
    if (!dylib || !*dylib) dylib = "/usr/lib/libcompression.dylib";

    FILE *f = fopen(path, "rb");
    if (!f) { perror("fopen"); return 2; }
    fseek(f, 0, SEEK_END); long sz = ftell(f); fseek(f, 0, SEEK_SET);
    uint8_t *src = malloc(sz > 0 ? sz : 1);
    if (sz > 0 && fread(src, 1, sz, f) != (size_t)sz) { perror("fread"); return 2; }
    fclose(f);

    void *h = dlopen(dylib, RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen %s failed: %s\n", dylib, dlerror()); return 2; }
    decode_fn dec = (decode_fn)dlsym(h, "compression_decode_buffer");
    scratch_fn sc = (scratch_fn)dlsym(h, "compression_decode_scratch_buffer_size");
    if (!dec) { fprintf(stderr, "dlsym decode failed\n"); return 2; }

    uint8_t *dst = malloc(dstcap > 0 ? dstcap : 1);
    memset(dst, 0xCC, dstcap);
    size_t r = dec(dst, dstcap, src, (size_t)sz, NULL, algo);
    size_t scsz = sc ? sc(algo) : 0;
    printf("dylib=%s algo=0x%x src=%ld dstcap=%zu ret=%zu scratch=%zu\n", dylib, algo, sz, dstcap, r, scsz);
    if (r > 0 && r <= dstcap) {
        // simple fnv hash for equality check
        uint64_t h64 = 1469598103934665603ULL;
        for (size_t i = 0; i < r; i++) { h64 ^= dst[i]; h64 *= 1099511628211ULL; }
        printf("fnv1a64=%016llx outlen=%zu\n", (unsigned long long)h64, r);
        printf("out: ");
        hexdump(dst, r, 80);
        // check all-0x41?
        int all41 = 1;
        for (size_t i = 0; i < r; i++) if (dst[i] != 0x41) { all41 = 0; break; }
        printf("all41=%d\n", all41);
    } else if (r > dstcap) {
        printf("NOTE ret>dstcap (unexpected)\n");
    } else {
        printf("REJECT ret=0\n");
    }
    free(src); free(dst); dlclose(h);
    return 0;
}
