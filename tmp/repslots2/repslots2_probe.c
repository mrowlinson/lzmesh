/* repslots2_probe.c — black-box dlopen CLI for Apple libcompression.
 * build: clang -O2 -o probe repslots2_probe.c -ldl
 * usage:
 *   probe info <algohex>
 *   probe enc <algohex> <infile> <outfile>
 *   probe dec <algohex> <infile> <outfile>
 * algohex like E05 (no 0x needed, hex parsed).
 * All paths explicit. No other I/O.
 */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef int compression_algorithm;
typedef size_t (*enc_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, compression_algorithm);
typedef size_t (*dec_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, compression_algorithm);
typedef size_t (*sz_fn)(compression_algorithm);

static int read_file(const char *p, uint8_t **out, size_t *n) {
    FILE *f = fopen(p, "rb");
    if (!f) { perror(p); return -1; }
    fseek(f, 0, SEEK_END);
    long sz = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (sz < 0) sz = 0;
    uint8_t *b = (uint8_t *)malloc(sz > 0 ? (size_t)sz : 1);
    if (!b) { fclose(f); return -1; }
    size_t r = sz > 0 ? fread(b, 1, (size_t)sz, f) : 0;
    fclose(f);
    *out = b; *n = r;
    return 0;
}

static int write_file(const char *p, const uint8_t *b, size_t n) {
    FILE *f = fopen(p, "wb");
    if (!f) { perror(p); return -1; }
    size_t w = n > 0 ? fwrite(b, 1, n, f) : 0;
    fclose(f);
    return (w == n) ? 0 : -1;
}

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr, "usage: %s info <algohex> | enc <algohex> <in> <out> | dec <algohex> <in> <out>\n", argv[0]);
        return 2;
    }
    const char *dylib = "/usr/lib/libcompression.dylib";
    void *h = dlopen(dylib, RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen fail: %s\n", dlerror()); return 1; }
    enc_fn enc = (enc_fn)dlsym(h, "compression_encode_buffer");
    dec_fn dec = (dec_fn)dlsym(h, "compression_decode_buffer");
    sz_fn enc_sz = (sz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
    sz_fn dec_sz = (sz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
    if (!enc || !dec || !enc_sz || !dec_sz) { fprintf(stderr, "dlsym fail\n"); return 1; }
    fprintf(stderr, "dylib=%s enc=%p dec=%p\n", dylib, (void*)enc, (void*)dec);

    unsigned algo = 0;
    const char *mode = argv[1];
    if (strcmp(mode, "info") == 0) {
        if (argc != 3) return 2;
        algo = (unsigned)strtoul(argv[2], NULL, 16);
        size_t e = enc_sz((compression_algorithm)algo);
        size_t d = dec_sz((compression_algorithm)algo);
        printf("algo=0x%X enc_scratch=%zu dec_scratch=%zu\n", algo, e, d);
        return 0;
    }
    if (argc != 5) return 2;
    algo = (unsigned)strtoul(argv[2], NULL, 16);
    const char *in = argv[3], *out = argv[4];
    uint8_t *ib = NULL; size_t ilen = 0;
    if (read_file(in, &ib, &ilen)) return 1;
    /* output buffer: generous bound */
    size_t olen = ilen + 1024 + 16;
    if (olen < 65536) olen = 65536;
    /* for decode, input may be small but output large; grow */
    if (strcmp(mode, "dec") == 0 && olen < (1u << 22)) olen = (1u << 22);
    uint8_t *ob = (uint8_t *)malloc(olen);
    if (!ob) return 1;
    size_t r = 0;
    if (strcmp(mode, "enc") == 0) {
        r = enc(ob, olen, ib, ilen, NULL, (compression_algorithm)algo);
        printf("enc algo=0x%X in=%zu out=%zu\n", algo, ilen, r);
    } else if (strcmp(mode, "dec") == 0) {
        r = dec(ob, olen, ib, ilen, NULL, (compression_algorithm)algo);
        printf("dec algo=0x%X in=%zu out=%zu\n", algo, ilen, r);
    } else {
        fprintf(stderr, "bad mode\n");
        return 2;
    }
    if (r > 0) {
        if (write_file(out, ob, r)) return 1;
    } else {
        /* write nothing on failure but report */
        fprintf(stderr, "codec returned 0\n");
    }
    free(ib); free(ob);
    return 0;
}
