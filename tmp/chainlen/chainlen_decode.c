/* chainlen_decode.c — black-box Apple LZMESH decoder harness (dlopen).
 * BUILD: xcrun clang -g -O0 -o chainlen_decode chainlen_decode.c -ldl
 * USE: ./chainlen_decode <compressed.bin> <dst_cap> [out.bin]
 * Prints: ret=... cap=... fnv=... first16=... last16=... allA=...
 * Wall: decoder black-box only. No disasm/lldb. All artifacts local.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <dlfcn.h>

typedef int compression_algorithm;
typedef size_t (*decode_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm);
typedef size_t (*scratch_fn)(compression_algorithm);

static uint64_t fnv1a(const uint8_t *p, size_t n) {
    uint64_t h = 14695981039346656037ULL;
    for (size_t i = 0; i < n; i++) { h ^= p[i]; h *= 1099511628211ULL; }
    return h;
}

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr, "usage: %s <compressed.bin> <dst_cap> [out.bin]\n", argv[0]);
        return 2;
    }
    const char *cpath = argv[1];
    size_t cap = (size_t)strtoull(argv[2], NULL, 10);
    const char *opath = (argc >= 4) ? argv[3] : NULL;

    FILE *f = fopen(cpath, "rb");
    if (!f) { perror("fopen compressed"); return 2; }
    fseek(f, 0, SEEK_END);
    long clen = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (clen < 0) { perror("ftell"); return 2; }
    uint8_t *comp = (uint8_t*)malloc(clen > 0 ? (size_t)clen : 1);
    if (clen > 0 && fread(comp, 1, (size_t)clen, f) != (size_t)clen) { perror("fread"); return 2; }
    fclose(f);

    const char *target = getenv("TARGET_DYLIB");
    if (!target || !target[0]) target = "/usr/lib/libcompression.dylib";
    void *h = dlopen(target, RTLD_NOW);
    const char *used = target;
    if (!h) {
        h = dlopen("libcompression.dylib", RTLD_NOW);
        used = "libcompression.dylib";
    }
    if (!h) {
        h = RTLD_DEFAULT;
        used = "RTLD_DEFAULT";
    }
    decode_fn dec = (decode_fn)dlsym(h != RTLD_DEFAULT ? h : RTLD_DEFAULT, "compression_decode_buffer");
    if (!dec && h != RTLD_DEFAULT) dec = (decode_fn)dlsym(RTLD_DEFAULT, "compression_decode_buffer");
    if (!dec) { fprintf(stderr, "dlsym compression_decode_buffer failed: %s\n", dlerror()); return 2; }
    scratch_fn ds = (scratch_fn)dlsym(h != RTLD_DEFAULT ? h : RTLD_DEFAULT, "compression_decode_scratch_buffer_size");
    size_t dss = 0;
    if (ds) dss = ds((compression_algorithm)0xE05);

    uint8_t *dst = (uint8_t*)malloc(cap > 0 ? cap : 1);
    /* poison dst to detect tail dirt */
    memset(dst, 0xCC, cap > 0 ? cap : 1);
    size_t ret = dec(dst, cap, comp, (size_t)clen, NULL, (compression_algorithm)0xE05);

    uint64_t hv = 0;
    int allA = 1;
    if (ret > 0 && ret <= cap) {
        hv = fnv1a(dst, ret);
        for (size_t i = 0; i < ret; i++) if (dst[i] != 0x41) { allA = 0; break; }
    } else if (ret > cap) {
        /* should not happen; hash cap bytes */
        hv = fnv1a(dst, cap);
        allA = -1;
    }
    printf("lib=%s dss=%zu clen=%ld cap=%zu ret=%zu fnv=%016llx allA=%d\n",
        used, dss, clen, cap, ret, (unsigned long long)hv, allA);
    if (ret > 0 && ret <= cap) {
        size_t n1 = ret < 16 ? ret : 16;
        printf("first16=");
        for (size_t i = 0; i < n1; i++) printf("%02x", dst[i]);
        printf("\n");
        size_t n2 = ret < 16 ? ret : 16;
        printf("last16=");
        for (size_t i = ret - n2; i < ret; i++) printf("%02x", dst[i]);
        printf("\n");
        /* byte histogram sample: count distinct */
        int seen[256] = {0};
        for (size_t i = 0; i < ret; i++) seen[dst[i]] = 1;
        int nd = 0;
        for (int i = 0; i < 256; i++) nd += seen[i];
        printf("distinct=%d\n", nd);
    }
    if (opath && ret > 0 && ret <= cap) {
        FILE *o = fopen(opath, "wb");
        if (!o) { perror("fopen out"); return 2; }
        if (fwrite(dst, 1, ret, o) != ret) { perror("fwrite out"); return 2; }
        fclose(o);
        printf("wrote=%s\n", opath);
    }
    free(comp);
    free(dst);
    return 0;
}
