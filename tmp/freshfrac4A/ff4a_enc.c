/* ff4a_enc.c — minimal black-box LZMESH enc/dec probe.
 * build: xcrun clang -g -O0 -o ff4a_enc ff4a_enc.c -lcompression
 * usage: ./ff4a_enc <in> <enc_out> [selector_hex] [dylib_path]
 * selector default E05. dylib_path optional: dlopen + dlsym encode/decode/scratch.
 * reads <in>, encodes via compression_encode_buffer, writes enc bytes,
 * decodes back, verifies memcmp, prints one line to stdout.
 */
#include <compression.h>
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

typedef size_t (*enc_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, compression_algorithm);
typedef size_t (*dec_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, compression_algorithm);
typedef size_t (*scr_fn)(compression_algorithm);

static uint8_t *read_file(const char *p, size_t *n) {
    FILE *f = fopen(p, "rb");
    if (!f) { perror("fopen in"); return NULL; }
    fseek(f, 0, SEEK_END);
    long sz = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (sz < 0) sz = 0;
    uint8_t *b = (uint8_t *)malloc((size_t)sz > 0 ? (size_t)sz : 1);
    if (!b) { fclose(f); return NULL; }
    size_t r = sz > 0 ? fread(b, 1, (size_t)sz, f) : 0;
    fclose(f);
    *n = r;
    return b;
}

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr, "usage: %s <in> <enc_out> [selector_hex] [dylib]\n", argv[0]);
        return 2;
    }
    const char *in_p = argv[1];
    const char *enc_p = argv[2];
    unsigned sel = 0xE05;
    if (argc >= 4) sel = (unsigned)strtoul(argv[3], NULL, 16);
    const char *dylib = (argc >= 5) ? argv[4] : NULL;
    if (dylib && (!strcmp(dylib, "-") || !strcmp(dylib, "system"))) dylib = NULL;

    enc_fn f_enc = compression_encode_buffer;
    dec_fn f_dec = compression_decode_buffer;
    scr_fn f_es = compression_encode_scratch_buffer_size;
    scr_fn f_ds = compression_decode_scratch_buffer_size;
    void *h = NULL;
    if (dylib) {
        h = dlopen(dylib, RTLD_NOW);
        if (!h) { fprintf(stderr, "dlopen fail %s: %s\n", dylib, dlerror()); return 3; }
        f_enc = (enc_fn)dlsym(h, "compression_encode_buffer");
        f_dec = (dec_fn)dlsym(h, "compression_decode_buffer");
        f_es = (scr_fn)dlsym(h, "compression_encode_scratch_buffer_size");
        f_ds = (scr_fn)dlsym(h, "compression_decode_scratch_buffer_size");
        if (!f_enc || !f_dec) { fprintf(stderr, "dlsym fail: %s\n", dlerror()); return 3; }
    }

    size_t in_n = 0;
    uint8_t *in_b = read_file(in_p, &in_n);
    if (!in_b) return 4;

    size_t enc_cap = in_n + 65536 + 16;
    uint8_t *enc_b = (uint8_t *)malloc(enc_cap);
    if (!enc_b) return 5;
    size_t enc_n = f_enc(enc_b, enc_cap, in_b, in_n, NULL, (compression_algorithm)sel);

    size_t dec_n = 0;
    int match = 0;
    if (enc_n > 0 && in_n > 0) {
        uint8_t *dec_b = (uint8_t *)malloc(in_n);
        if (dec_b) {
            dec_n = f_dec(dec_b, in_n, enc_b, enc_n, NULL, (compression_algorithm)sel);
            match = (dec_n == in_n && memcmp(in_b, dec_b, in_n) == 0) ? 1 : 0;
            free(dec_b);
        }
    } else if (enc_n > 0 && in_n == 0) {
        match = 1;
    }

    if (enc_n > 0) {
        FILE *f = fopen(enc_p, "wb");
        if (f) { fwrite(enc_b, 1, enc_n, f); fclose(f); }
        else perror("fopen out");
    }

    size_t es = f_es ? f_es((compression_algorithm)sel) : 0;
    size_t ds = f_ds ? f_ds((compression_algorithm)sel) : 0;
    printf("in=%zu enc=%zu dec=%zu match=%d enc_scratch=%zu dec_scratch=%zu sel=0x%x dylib=%s\n",
           in_n, enc_n, dec_n, match, es, ds, sel, dylib ? dylib : "system");
    free(in_b);
    free(enc_b);
    if (h) dlclose(h);
    return (enc_n > 0) ? 0 : 6;
}
