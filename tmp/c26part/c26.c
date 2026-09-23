/* c26.c — clean-room black-box probe: dlopen Apple libcompression, CLI enc/dec.
 * build: xcrun clang -g -O0 -o c26 c26.c -ldl
 * usage:
 *   c26 scratch <algo_hex>
 *   c26 enc <algo_hex> <dstcap> <infile> <outfile>
 *   c26 dec <algo_hex> <dstcap> <infile> <outfile>
 * notes:
 * - TARGET_DYLIB via env C26_DYLIB, default "libcompression.dylib" (leaf; dyld shared cache).
 * - dst prefilled with canary 0xCC; full dstcap bytes always written to outfile (ret may be 0).
 * - stdout: single line "ret=<zu> srclen=<zu> dstcap=<zu> wrote=<zu> dirty=<zu> <sha>",
 *   where wrote=ret, dirty=#dst bytes != 0xCC, sha=hex of first 32 dst bytes (or fewer).
 * - exit 0 on clean call (even ret 0); exit 2 on harness error (dlopen/dlsym/io).
 */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef size_t (*enc_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, int);
typedef size_t (*dec_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, int);
typedef size_t (*ssz_fn)(int);

static void *read_all(const char *path, size_t *out_n) {
    FILE *f = fopen(path, "rb");
    if (!f) { perror("fopen in"); exit(2); }
    fseek(f, 0, SEEK_END);
    long n = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (n < 0) n = 0;
    uint8_t *b = n ? malloc((size_t)n) : malloc(1);
    if (!b) { perror("malloc"); exit(2); }
    if (n && fread(b, 1, (size_t)n, f) != (size_t)n) { perror("fread"); exit(2); }
    fclose(f);
    *out_n = (size_t)n;
    return b;
}

int main(int argc, char **argv) {
    const char *dylib = getenv("C26_DYLIB");
    if (!dylib || !*dylib) dylib = "libcompression.dylib";
    void *h = dlopen(dylib, RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen %s: %s\n", dylib, dlerror()); return 2; }
    enc_fn enc = (enc_fn)dlsym(h, "compression_encode_buffer");
    dec_fn dec = (dec_fn)dlsym(h, "compression_decode_buffer");
    ssz_fn enc_sz = (ssz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
    ssz_fn dec_sz = (ssz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
    if (!enc || !dec || !enc_sz || !dec_sz) { fprintf(stderr, "dlsym fail\n"); return 2; }

    if (argc < 3) { fprintf(stderr, "usage: c26 scratch|enc|dec ...\n"); return 2; }

    if (!strcmp(argv[1], "scratch")) {
        int algo = (int)strtol(argv[2], 0, 0);
        printf("algo=%#x enc_scratch=%zu dec_scratch=%zu\n", algo, enc_sz(algo), dec_sz(algo));
        return 0;
    }

    if (argc < 6) { fprintf(stderr, "usage: c26 enc|dec <algo> <dstcap> <in> <out>\n"); return 2; }
    int algo = (int)strtol(argv[2], 0, 0);
    size_t dstcap = (size_t)strtoull(argv[3], 0, 0);
    size_t srclen = 0;
    uint8_t *src = read_all(argv[4], &srclen);

    uint8_t *dst = malloc(dstcap ? dstcap : 1);
    if (!dst) { perror("malloc dst"); return 2; }
    memset(dst, 0xCC, dstcap ? dstcap : 1);

    size_t ret;
    if (!strcmp(argv[1], "enc"))
        ret = enc(dst, dstcap, src, srclen, NULL, algo);
    else if (!strcmp(argv[1], "dec"))
        ret = dec(dst, dstcap, src, srclen, NULL, algo);
    else { fprintf(stderr, "bad cmd\n"); return 2; }

    size_t dirty = 0;
    for (size_t i = 0; i < dstcap; i++) if (dst[i] != 0xCC) dirty++;

    FILE *f = fopen(argv[5], "wb");
    if (!f) { perror("fopen out"); return 2; }
    if (dstcap && fwrite(dst, 1, dstcap, f) != dstcap) { perror("fwrite"); return 2; }
    fclose(f);

    printf("ret=%zu srclen=%zu dstcap=%zu dirty=%zu head=", ret, srclen, dstcap, dirty);
    size_t hn = dstcap < 32 ? dstcap : 32;
    for (size_t i = 0; i < hn; i++) printf("%02x", dst[i]);
    printf("\n");
    return 0;
}
