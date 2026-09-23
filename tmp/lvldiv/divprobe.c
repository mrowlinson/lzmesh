/* divprobe.c — own dlopen harness, black-box only. Apple API shapes per docs/03 §7.3 (allowed read). */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef unsigned int compression_algorithm;
typedef void *dispatch_data_t;
typedef int compression_status;

static size_t (*p_enc)(uint8_t *, size_t, const uint8_t *, size_t, void *, compression_algorithm);
static size_t (*p_dec)(uint8_t *, size_t, const uint8_t *, size_t, void *, compression_algorithm);
static size_t (*p_ess)(compression_algorithm);
static size_t (*p_dss)(compression_algorithm);

static uint64_t fnv(const uint8_t *b, size_t n) {
    uint64_t h = 14695981039346656037ULL;
    for (size_t i = 0; i < n; i++) { h ^= b[i]; h *= 1099511628211ULL; }
    return h;
}

static uint8_t *slurp(const char *p, size_t *n) {
    FILE *f = fopen(p, "rb");
    if (!f) { perror("fopen in"); exit(1); }
    fseek(f, 0, SEEK_END); long s = ftell(f); fseek(f, 0, SEEK_SET);
    if (s < 0) s = 0;
    uint8_t *b = malloc((size_t)s + 1);
    if (s > 0 && fread(b, 1, (size_t)s, f) != (size_t)s) { perror("fread"); exit(1); }
    fclose(f); *n = (size_t)s; return b;
}

static void dump(const char *p, const uint8_t *b, size_t n) {
    FILE *f = fopen(p, "wb");
    if (!f) { perror("fopen out"); exit(1); }
    if (n > 0 && fwrite(b, 1, n, f) != n) { perror("fwrite"); exit(1); }
    fclose(f);
}

int main(int argc, char **argv) {
    /* args: in level_hex enc dec */
    if (argc != 5) { fprintf(stderr, "usage: divprobe in level_hex enc dec\n"); return 2; }
    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen: %s\n", dlerror()); return 3; }
    p_enc = dlsym(h, "compression_encode_buffer");
    p_dec = dlsym(h, "compression_decode_buffer");
    p_ess = dlsym(h, "compression_encode_scratch_buffer_size");
    p_dss = dlsym(h, "compression_decode_scratch_buffer_size");
    if (!p_enc || !p_dec || !p_ess || !p_dss) { fprintf(stderr, "dlsym fail\n"); return 3; }

    size_t in_n = 0; uint8_t *in = slurp(argv[1], &in_n);
    unsigned lv = (unsigned)strtoul(argv[2], NULL, 0);
    size_t enc_cap = in_n + 1024 + 64;
    if (enc_cap < 64) enc_cap = 64;
    uint8_t *enc = malloc(enc_cap);
    size_t e = p_enc(enc, enc_cap, in, in_n, NULL, (compression_algorithm)lv);
    dump(argv[3], enc, e);
    size_t dec_cap = in_n == 0 ? 16 : in_n;
    uint8_t *dec = malloc(dec_cap + 1);
    memset(dec, 0xA5, dec_cap);
    size_t d = 0;
    if (e > 0) d = p_dec(dec, dec_cap, enc, e, NULL, (compression_algorithm)0xE05);
    dump(argv[4], dec, d);
    int mok = (d == in_n) && (in_n == 0 || memcmp(dec, in, in_n) == 0);
    printf("%zu %zu %zu %d %016llx %016llx %016llx %zu %zu\n",
           in_n, e, d, mok,
           (unsigned long long)fnv(in, in_n),
           (unsigned long long)fnv(enc, e),
           (unsigned long long)fnv(dec, d),
           p_ess((compression_algorithm)lv), p_dss((compression_algorithm)lv));
    return 0;
}
