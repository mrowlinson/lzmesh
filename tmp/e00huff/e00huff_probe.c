/* e00huff_probe.c — own dlopen harness, black-box Apple codec only.
 * TARGET: /usr/lib/libcompression.dylib (host).
 * build: xcrun clang -O2 -o e00huff_probe e00huff_probe.c -ldl
 * usage:
 *   ./e00huff_probe scratch <selector-hex>
 *   ./e00huff_probe enc <in> <out> <selector-hex>
 *   ./e00huff_probe dec <in> <out> <selector-hex> <dst-capacity>
 * exit 0 ok; prints sizes on stdout; errors on stderr.
 */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef int compression_algorithm_t;
typedef size_t (*enc_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *,
                         compression_algorithm_t);
typedef size_t (*dec_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *,
                         compression_algorithm_t);
typedef size_t (*sz_fn)(compression_algorithm_t);

static void *read_all(const char *path, size_t *out_n) {
    FILE *f = fopen(path, "rb");
    if (!f) { fprintf(stderr, "open-in %s fail\n", path); exit(1); }
    fseek(f, 0, SEEK_END);
    long n = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (n < 0) n = 0;
    uint8_t *b = malloc((size_t)n > 0 ? (size_t)n : 1);
    if (!b) { fprintf(stderr, "oom\n"); exit(1); }
    if (n > 0 && fread(b, 1, (size_t)n, f) != (size_t)n) {
        fprintf(stderr, "read %s fail\n", path); exit(1);
    }
    fclose(f);
    *out_n = (size_t)n;
    return b;
}

static void write_all(const char *path, const uint8_t *b, size_t n) {
    FILE *f = fopen(path, "wb");
    if (!f) { fprintf(stderr, "open-out %s fail\n", path); exit(1); }
    if (n > 0 && fwrite(b, 1, n, f) != n) {
        fprintf(stderr, "write %s fail\n", path); exit(1);
    }
    fclose(f);
}

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr, "usage: %s scratch <sel> | enc <in> <out> <sel> | dec <in> <out> <sel> <cap>\n",
                argv[0]);
        return 2;
    }
    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen fail %s\n", dlerror()); return 1; }
    enc_fn enc = (enc_fn)dlsym(h, "compression_encode_buffer");
    dec_fn dec = (dec_fn)dlsym(h, "compression_decode_buffer");
    sz_fn encsz = (sz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
    sz_fn decsz = (sz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
    if (!enc || !dec || !encsz || !decsz) {
        fprintf(stderr, "dlsym fail\n"); return 1;
    }

    if (!strcmp(argv[1], "scratch")) {
        compression_algorithm_t sel = (compression_algorithm_t)strtoul(argv[2], 0, 0);
        printf("enc_scratch(%#x)=%zu dec_scratch(%#x)=%zu\n",
               (unsigned)sel, encsz(sel), (unsigned)sel, decsz(sel));
        return 0;
    }
    if (!strcmp(argv[1], "enc")) {
        if (argc < 5) { fprintf(stderr, "enc needs in out sel\n"); return 2; }
        compression_algorithm_t sel = (compression_algorithm_t)strtoul(argv[4], 0, 0);
        size_t in_n = 0;
        uint8_t *in = read_all(argv[2], &in_n);
        size_t cap = in_n * 2 + 1024;
        if (cap < 4096) cap = 4096;
        uint8_t *out = malloc(cap);
        if (!out) { fprintf(stderr, "oom\n"); return 1; }
        size_t r = enc(out, cap, in, in_n, NULL, sel);
        printf("enc sel=%#x in=%zu out=%zu\n", (unsigned)sel, in_n, r);
        if (r > 0) write_all(argv[3], out, r);
        else fprintf(stderr, "encode returned 0\n");
        free(in); free(out);
        return 0;
    }
    if (!strcmp(argv[1], "dec")) {
        if (argc < 6) { fprintf(stderr, "dec needs in out sel cap\n"); return 2; }
        compression_algorithm_t sel = (compression_algorithm_t)strtoul(argv[4], 0, 0);
        size_t cap = strtoull(argv[5], 0, 0);
        size_t in_n = 0;
        uint8_t *in = read_all(argv[2], &in_n);
        if (cap == 0) cap = 1;
        uint8_t *out = malloc(cap);
        if (!out) { fprintf(stderr, "oom\n"); return 1; }
        size_t r = dec(out, cap, in, in_n, NULL, sel);
        printf("dec sel=%#x in=%zu cap=%zu out=%zu\n", (unsigned)sel, in_n, cap, r);
        if (r > 0) write_all(argv[3], out, r);
        else fprintf(stderr, "decode returned 0\n");
        free(in); free(out);
        return 0;
    }
    fprintf(stderr, "unknown cmd %s\n", argv[1]);
    return 2;
}
