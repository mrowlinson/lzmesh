/* g10_codec: dlopen Apple libcompression, raw encode/decode files. No Apple logic copied. */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef int32_t compression_algorithm;
typedef size_t (*enc_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, compression_algorithm);
typedef size_t (*dec_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, compression_algorithm);
typedef size_t (*sz_fn)(compression_algorithm);

static void *readfile(const char *p, size_t *n) {
    FILE *f = fopen(p, "rb");
    if (!f) { perror(p); exit(2); }
    fseek(f, 0, SEEK_END);
    long s = ftell(f);
    fseek(f, 0, SEEK_SET);
    uint8_t *b = malloc(s > 0 ? (size_t)s : 1);
    if (s > 0 && fread(b, 1, (size_t)s, f) != (size_t)s) { perror("read"); exit(2); }
    fclose(f);
    *n = (size_t)s;
    return b;
}

static void writefile(const char *p, const uint8_t *b, size_t n) {
    FILE *f = fopen(p, "wb");
    if (!f) { perror(p); exit(2); }
    if (n && fwrite(b, 1, n, f) != n) { perror("write"); exit(2); }
    fclose(f);
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: enc|dec|encsz|decsz ...\n"); return 2; }
    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen: %s\n", dlerror()); return 2; }
    enc_fn enc = (enc_fn)dlsym(h, "compression_encode_buffer");
    dec_fn dec = (dec_fn)dlsym(h, "compression_decode_buffer");
    sz_fn encsz = (sz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
    sz_fn decsz = (sz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
    if (!enc || !dec || !encsz || !decsz) { fprintf(stderr, "dlsym fail\n"); return 2; }

    if (!strcmp(argv[1], "encsz")) {
        printf("%zu\n", encsz((compression_algorithm)strtol(argv[2], 0, 0)));
        return 0;
    }
    if (!strcmp(argv[1], "decsz")) {
        printf("%zu\n", decsz((compression_algorithm)strtol(argv[2], 0, 0)));
        return 0;
    }
    if (!strcmp(argv[1], "enc")) {
        /* enc <alg> <in> <out> [scratchdump_prefix] */
        compression_algorithm a = (compression_algorithm)strtol(argv[2], 0, 0);
        size_t inlen = 0;
        uint8_t *in = readfile(argv[3], &inlen);
        size_t cap = inlen + 1024 + inlen / 100; /* +6 worst case per spec S2.2.b; margin */
        if (cap < 64) cap = 64;
        uint8_t *out = malloc(cap);
        size_t esz = encsz(a);
        void *scratch = NULL;
        uint8_t *spost = NULL;
        if (argc >= 6) {
            scratch = malloc(esz ? esz : 1);
            memset(scratch, 0xA5, esz);
            writefile(argv[5], scratch, esz); /* pre (pattern-filled) */
        }
        /* retry loop: grow dst until stable (encoder may need dst >= src+6 only, but be safe) */
        size_t e = 0;
        for (int t = 0; t < 4; t++) {
            e = enc(out, cap, in, inlen, scratch, a);
            if (e > 0 || inlen == 0) break;
            cap *= 2;
            out = realloc(out, cap);
        }
        if (argc >= 6 && esz) {
            char p[1024];
            snprintf(p, sizeof p, "%s.post", argv[5]);
            writefile(p, scratch, esz);
        }
        /* empty input -> expect 1 byte ff; e==0 with inlen==0 still write nothing? record e */
        if (e) writefile(argv[4], out, e);
        else writefile(argv[4], out, 0);
        printf("enc in=%zu out=%zu esz=%zu\n", inlen, e, esz);
        return 0;
    }
    if (!strcmp(argv[1], "dec")) {
        /* dec <alg> <enc> <dstcap> <out> */
        compression_algorithm a = (compression_algorithm)strtol(argv[2], 0, 0);
        size_t enclen = 0;
        uint8_t *encb = readfile(argv[3], &enclen);
        size_t cap = (size_t)strtoull(argv[4], 0, 0);
        uint8_t *out = malloc(cap > 0 ? cap : 1);
        size_t d = dec(out, cap, encb, enclen, NULL, a);
        if (d) writefile(argv[5], out, d);
        else writefile(argv[5], out, 0);
        printf("dec enc=%zu dst=%zu cap=%zu\n", enclen, d, cap);
        return 0;
    }
    fprintf(stderr, "unknown op\n");
    return 2;
}
