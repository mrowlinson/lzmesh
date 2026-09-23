/* compraw11_enc.c — cleanroom black-box encode harness, own build.
 * dlopen TARGET_DYLIB + dlsym encode only, NULL scratch, no compression.h.
 * usage: ./enc <in> <out> [algo_hex]  (default e05)
 */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);

static uint8_t *read_all(const char *p, size_t *out_n) {
    FILE *f = fopen(p, "rb");
    if (!f) { perror("fopen in"); exit(1); }
    fseek(f, 0, SEEK_END);
    long n = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (n < 0) n = 0;
    uint8_t *b = (uint8_t*)malloc((size_t)n > 0 ? (size_t)n : 1);
    if (n > 0 && fread(b, 1, (size_t)n, f) != (size_t)n) { perror("fread"); exit(1); }
    fclose(f);
    *out_n = (size_t)n;
    return b;
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: %s <in> <out> [algo_hex]\n", argv[0]); return 2; }
    const char *in_p = argv[1];
    const char *out_p = argv[2];
    int algo = 0xE05;
    if (argc >= 4) algo = (int)strtol(argv[3], NULL, 16);
    size_t in_n = 0;
    uint8_t *in = read_all(in_p, &in_n);
    size_t out_cap = in_n + 4096;
    if (out_cap < 65536) out_cap = 65536;
    uint8_t *out = (uint8_t*)malloc(out_cap);
    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen fail %s\n", dlerror()); return 3; }
    dlerror();
    enc_fn enc = (enc_fn)dlsym(h, "compression_encode_buffer");
    const char *e = dlerror();
    if (e || !enc) { fprintf(stderr, "dlsym fail %s\n", e ? e : "?"); return 4; }
    size_t r = enc(out, out_cap, in, in_n, NULL, algo);
    FILE *f = fopen(out_p, "wb");
    if (!f) { perror("fopen out"); return 5; }
    if (r > 0 && fwrite(out, 1, r, f) != r) { perror("fwrite"); return 6; }
    fclose(f);
    printf("%zu\n", r);
    fflush(stdout);
    fprintf(stderr, "enc in=%zu out=%zu algo=%x\n", in_n, r, algo);
    return 0;
}
