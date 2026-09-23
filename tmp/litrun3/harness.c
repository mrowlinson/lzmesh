/* litrun3 harness — black-box Apple decoder only.
 * dlopen TARGET_DYLIB (or /usr/lib/libcompression.dylib), call compression_decode_buffer.
 * usage: ./harness <src.bin> <dstcap> [<out.bin>]
 * prints: src srclen dstcap ret verdict fnv match outhead
 */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef size_t (*decode_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);

static uint64_t fnv1a64(const uint8_t *b, size_t n) {
    uint64_t h = 14695981039346656037ULL;
    for (size_t i = 0; i < n; i++) { h ^= b[i]; h *= 1099511628211ULL; }
    return h;
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: %s <src.bin> <dstcap> [<out.bin>]\n", argv[0]); return 2; }
    const char *srcpath = argv[1];
    size_t dstcap = (size_t)strtoull(argv[2], 0, 10);
    const char *outpath = argc >= 4 ? argv[3] : NULL;

    FILE *f = fopen(srcpath, "rb");
    if (!f) { perror("fopen src"); return 2; }
    fseek(f, 0, SEEK_END); long srclen = ftell(f); fseek(f, 0, SEEK_SET);
    if (srclen < 0) { perror("ftell"); return 2; }
    uint8_t *src = malloc((size_t)srclen ? (size_t)srclen : 1);
    if (fread(src, 1, (size_t)srclen, f) != (size_t)srclen) { perror("fread"); return 2; }
    fclose(f);

    uint8_t *dst = malloc(dstcap ? dstcap : 1);
    memset(dst, 0xCC, dstcap ? dstcap : 1);

    const char *dylib = getenv("TARGET_DYLIB");
    if (!dylib || !dylib[0]) dylib = "/usr/lib/libcompression.dylib";
    void *h = dlopen(dylib, RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen %s: %s\n", dylib, dlerror()); return 2; }
    decode_fn dec = (decode_fn)dlsym(h, "compression_decode_buffer");
    if (!dec) { fprintf(stderr, "dlsym: %s\n", dlerror()); return 2; }

    size_t ret = dec(dst, dstcap, src, (size_t)srclen, NULL, 0xE05);

    int all41 = 1;
    for (size_t i = 0; i < ret && i < dstcap; i++) if (dst[i] != 0x41) { all41 = 0; break; }
    uint64_t fnv = fnv1a64(dst, ret < dstcap ? ret : dstcap);
    /* outhead: first 16 bytes hex (or fewer) */
    char head[64]; head[0] = 0;
    size_t hn = ret < 16 ? ret : 16;
    char *p = head;
    for (size_t i = 0; i < hn; i++) { sprintf(p, "%02x", dst[i]); p += 2; }

    const char *verdict;
    if (ret == 0) verdict = "REJECT";
    else if (ret != dstcap) verdict = "MISMATCH";
    else if (!all41) verdict = "CORRUPT";
    else verdict = "ACCEPT-EXACT";

    printf("src=%s srclen=%ld dstcap=%zu ret=%zu verdict=%s fnv=%016llx match=%d outhead=%s dylib=%s\n",
        srcpath, srclen, dstcap, ret, verdict, (unsigned long long)fnv, all41, head, dylib);
    fflush(stdout);

    if (outpath && ret > 0) {
        FILE *o = fopen(outpath, "wb");
        if (!o) { perror("fopen out"); return 2; }
        fwrite(dst, 1, ret, o);
        fclose(o);
    }
    return 0;
}
