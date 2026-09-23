// litrun5 harness — black-box Apple decoder only, dlopen TARGET_DYLIB
// usage: harness <input.bin> <output.out>
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef size_t (*decode_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);

static uint64_t fnv1a64(const uint8_t *p, size_t n) {
    uint64_t h = 14695981039346656037ULL;
    for (size_t i = 0; i < n; i++) { h ^= p[i]; h *= 1099511628211ULL; }
    return h;
}

int main(int argc, char **argv) {
    if (argc != 3) { fprintf(stderr, "usage: %s <in.bin> <out>\n", argv[0]); return 2; }
    const char *inpath = argv[1], *outpath = argv[2];
    FILE *f = fopen(inpath, "rb");
    if (!f) { perror("fopen in"); return 2; }
    fseek(f, 0, SEEK_END); long slen = ftell(f); fseek(f, 0, SEEK_SET);
    if (slen <= 0) { fprintf(stderr, "empty input\n"); return 2; }
    uint8_t *src = malloc(slen);
    if (fread(src, 1, slen, f) != (size_t)slen) { perror("fread"); return 2; }
    fclose(f);
    // walk
    long pos = 0; long sumds = 0; int walk_ok = 0;
    int w_tag = -1; long w_ds = -1, w_bo = -1, w_fo = -1;
    int nblocks = 0;
    while (pos < slen) {
        uint8_t tag = src[pos];
        if (tag == 0xFF) {
            if (pos == slen - 1) walk_ok = 1;
            break;
        } else if (tag == 0x00) {
            if (pos + 5 > slen) break;
            uint32_t ds = src[pos+1] | (src[pos+2]<<8) | (src[pos+3]<<16) | (src[pos+4]<<24);
            if (nblocks == 0) { w_tag = tag; w_ds = ds; }
            sumds += ds; pos += 5 + ds; nblocks++;
        } else if (tag == 0x01) {
            if (pos + 9 > slen) break;
            uint32_t ds = src[pos+1] | (src[pos+2]<<8) | (src[pos+3]<<16) | (src[pos+4]<<24);
            uint16_t bo = src[pos+5] | (src[pos+6]<<8);
            uint16_t fo = src[pos+7] | (src[pos+8]<<8);
            if (nblocks == 0) { w_tag = tag; w_ds = ds; w_bo = bo; w_fo = fo; }
            sumds += ds; pos += fo + 10; nblocks++;
            if (pos > slen) break;
        } else break;
    }
    printf("WALK walk_ok=%d w_tag=%02x w_ds=%ld w_bo=%ld w_fo=%ld sumds=%ld slen=%ld nblocks=%d\n",
        walk_ok, w_tag, w_ds, w_bo, w_fo, sumds, slen, nblocks);
    if (!walk_ok || sumds <= 0) { printf("VERDICT WALK-FAIL\n"); free(src); return 1; }
    uint8_t *dst = malloc(sumds);
    memset(dst, 0xCC, sumds);
    const char *dylib = getenv("TARGET_DYLIB");
    if (!dylib || !*dylib) dylib = "/usr/lib/libcompression.dylib";
    void *h = dlopen(dylib, RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen %s: %s\n", dylib, dlerror()); return 2; }
    decode_fn dec = (decode_fn)dlsym(h, "compression_decode_buffer");
    if (!dec) { fprintf(stderr, "dlsym: %s\n", dlerror()); return 2; }
    size_t ret = dec(dst, sumds, src, slen, NULL, 0xE05);
    uint64_t fnv = fnv1a64(dst, ret);
    int all41, prefix16;
    if (ret == 0) { all41 = -1; prefix16 = -1; }
    else {
        all41 = 1;
        for (size_t i = 0; i < ret; i++) if (dst[i] != 0x41) { all41 = 0; break; }
        prefix16 = 1;
        for (size_t i = 0; i < ret && i < 16; i++) if (dst[i] != 0x41) { prefix16 = 0; break; }
    }
    const char *verdict;
    if (ret == 0) verdict = "REJECT";
    else if ((long)ret == sumds && all41 == 1) verdict = "ACCEPT-EXACT";
    else if ((long)ret == sumds) verdict = "CORRUPT";
    else verdict = "MISMATCH";
    printf("DECODE ret=%zu ds=%ld fnv=%016llx all41=%d prefix16=%d verdict=%s dylib=%s\n",
        ret, sumds, (unsigned long long)fnv, all41, prefix16, verdict, dylib);
    if (ret > 0) {
        FILE *o = fopen(outpath, "wb");
        if (o) { fwrite(dst, 1, ret, o); fclose(o); printf("OUT wrote=%zu path=%s\n", ret, outpath); }
        else perror("fopen out");
    } else {
        printf("OUT none (ret0)\n");
    }
    free(src); free(dst); dlclose(h);
    return 0;
}
