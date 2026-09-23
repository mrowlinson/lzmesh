/* huffmin_probe.c — black-box Apple decoder harness, clean-room.
 * build: xcrun clang -g -O0 -o huffmin_probe huffmin_probe.c -lcompression
 * usage: ./huffmin_probe <input.lzmesh> [dst_cap] [--hex N]
 * reports: ret, dst_cap, out_hash(fnv1a64), out_prefix hex, walk bytes.
 * wall: Apple decoder only. No disasm. No port source.
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <dlfcn.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

static uint64_t fnv1a64(const uint8_t *b, size_t n) {
    uint64_t h = 14695981039346656037ULL;
    for (size_t i = 0; i < n; i++) { h ^= b[i]; h *= 1099511628211ULL; }
    return h;
}

/* walk-clean check per S2.8 (tag walk only, no entropy). */
static int walk(const uint8_t *s, size_t n, char *out, size_t outsz) {
    size_t pos = 0;
    int nb = 0;
    char *p = out;
    size_t rem = outsz;
    while (1) {
        if (pos >= n) { snprintf(p, rem, "WALK:overrun pos=%zu n=%zu", pos, n); return 0; }
        uint8_t tag = s[pos];
        if (tag == 0xFF) {
            int w = snprintf(p, rem, "END@%zu trail=%zu", pos, n - pos - 1);
            p += w; rem -= (size_t)w;
            return (n - pos - 1 == 0) ? 1 : 0;
        } else if (tag == 0x00) {
            if (pos + 5 > n) { snprintf(p, rem, "RAW:trunc"); return 0; }
            uint32_t ds = s[pos+1] | ((uint32_t)s[pos+2]<<8) | ((uint32_t)s[pos+3]<<16) | ((uint32_t)s[pos+4]<<24);
            int w = snprintf(p, rem, "[%d RAW@%zu ds=%u len=%u] ", nb, pos, ds, 5+ds);
            p += w; rem -= (size_t)w;
            pos += 5 + ds; nb++;
        } else if (tag == 0x01) {
            if (pos + 9 > n) { snprintf(p, rem, "COMP:trunc-hdr"); return 0; }
            uint32_t ds = s[pos+1] | ((uint32_t)s[pos+2]<<8) | ((uint32_t)s[pos+3]<<16) | ((uint32_t)s[pos+4]<<24);
            uint16_t bo = s[pos+5] | ((uint16_t)s[pos+6]<<8);
            uint16_t fo = s[pos+7] | ((uint16_t)s[pos+8]<<8);
            int w = snprintf(p, rem, "[%d C@%zu ds=%u bo=%u fo=%u blen=%u] ", nb, pos, ds, bo, fo, fo+10);
            p += w; rem -= (size_t)w;
            pos += fo + 10; nb++;
            if (nb > 100000) { snprintf(p, rem, "WALK:too-many"); return 0; }
        } else {
            snprintf(p, rem, "BADTAG 0x%02x@%zu", tag, pos);
            return 0;
        }
    }
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: %s <in> [dst_cap] [--hex N]\n", argv[0]); return 2; }
    const char *path = argv[1];
    size_t dst_cap = 1 << 20;
    size_t hex_n = 64;
    for (int i = 2; i < argc; i++) {
        if (!strcmp(argv[i], "--hex") && i+1 < argc) hex_n = (size_t)strtoul(argv[++i], 0, 0);
        else dst_cap = (size_t)strtoul(argv[i], 0, 0);
    }
    FILE *f = fopen(path, "rb");
    if (!f) { perror("fopen"); return 2; }
    fseek(f, 0, SEEK_END); long slen = ftell(f); fseek(f, 0, SEEK_SET);
    if (slen < 0) { perror("ftell"); return 2; }
    uint8_t *src = malloc((size_t)slen ? (size_t)slen : 1);
    if (slen > 0 && fread(src, 1, (size_t)slen, f) != (size_t)slen) { perror("fread"); return 2; }
    fclose(f);

    /* optional TARGET_DYLIB dlopen path via env */
    const char *td = getenv("TARGET_DYLIB");
    size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm) = NULL;
    void *h = NULL;
    if (td && td[0]) {
        h = dlopen(td, RTLD_NOW);
        if (!h) { fprintf(stderr, "dlopen %s failed: %s\n", td, dlerror()); return 2; }
        dec_fn = dlsym(h, "compression_decode_buffer");
        if (!dec_fn) { fprintf(stderr, "dlsym failed: %s\n", dlerror()); return 2; }
        fprintf(stderr, "dylib: %s (dlopen)\n", td);
    } else {
        dec_fn = compression_decode_buffer;
        fprintf(stderr, "dylib: system libcompression (linked)\n");
    }
    size_t ds_scratch = compression_decode_scratch_buffer_size(COMPRESSION_LZMESH);
    fprintf(stderr, "dec_scratch=%zu\n", ds_scratch);

    uint8_t *dst = malloc(dst_cap ? dst_cap : 1);
    memset(dst, 0xA5, dst_cap ? dst_cap : 1);
    size_t ret = dec_fn(dst, dst_cap, src, (size_t)slen, NULL, COMPRESSION_LZMESH);
    uint64_t hh = ret > 0 ? fnv1a64(dst, ret < dst_cap ? ret : dst_cap) : 0;

    char wbuf[4096]; wbuf[0] = 0;
    int wclean = walk(src, (size_t)slen, wbuf, sizeof wbuf);

    printf("file=%s srclen=%ld dstcap=%zu ret=%zu walkclean=%d\n", path, slen, dst_cap, ret, wclean);
    printf("walk=%s\n", wbuf);
    printf("fnv1a64=%016llx\n", (unsigned long long)hh);
    size_t pn = ret < hex_n ? ret : hex_n;
    printf("prefix_hex(%zu)=", pn);
    for (size_t i = 0; i < pn; i++) printf("%02x", dst[i]);
    printf("\n");
    if (ret > 0 && ret <= 256) {
        printf("full_hex=");
        for (size_t i = 0; i < ret; i++) printf("%02x", dst[i]);
        printf("\n");
    }
    /* src hex for walk bytes record */
    printf("src_hex=");
    for (long i = 0; i < slen && i < 256; i++) printf("%02x", src[i]);
    if (slen > 256) printf("...<%ldB>", slen);
    printf("\n");
    free(src); free(dst);
    if (h) dlclose(h);
    return 0;
}
