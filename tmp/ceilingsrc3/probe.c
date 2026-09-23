#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);

int main(int argc, char** argv) {
    if (argc != 3) { fprintf(stderr, "usage: %s <src.bin> <exp_ds>\n", argv[0]); return 2; }
    const char* path = argv[1];
    long exp = atol(argv[2]);
    FILE* f = fopen(path, "rb");
    if (!f) { perror("fopen"); return 2; }
    fseek(f, 0, SEEK_END); long slen = ftell(f); fseek(f, 0, SEEK_SET);
    uint8_t* src = malloc(slen ? slen : 1);
    if (slen && fread(src, 1, slen, f) != (size_t)slen) { perror("fread"); return 2; }
    fclose(f);
    const char* dylib = "/usr/lib/libcompression.dylib";
    void* h = dlopen(dylib, RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen fail %s\n", dlerror()); return 2; }
    dec_fn dec = (dec_fn)dlsym(h, "compression_decode_buffer");
    if (!dec) { fprintf(stderr, "dlsym fail\n"); return 2; }
    size_t dstcap = (size_t)exp + 4096;
    if (dstcap < 8192) dstcap = 8192;
    uint8_t* dst = malloc(dstcap);
    memset(dst, 0xCC, dstcap);
    size_t ret = dec(dst, dstcap, src, slen, NULL, 0xE05);
    int ok = 0;
    if (ret == (size_t)exp && exp > 0) {
        ok = 1;
        for (long i = 0; i < exp; i++) if (dst[i] != 0x41) { ok = 0; break; }
    }
    printf("ret=%zu exp=%ld bytes_ok=%d srclen=%ld dylib=%s\n", ret, exp, ok, slen, dylib);
    free(src); free(dst);
    return 0;
}
