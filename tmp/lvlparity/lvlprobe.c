/* lvlprobe — cleanroom black-box probe, own dlopen harness.
 * target: /usr/lib/libcompression.dylib (Apple shipping codec, host build).
 * usage: lvlprobe <alg_hex> <in_path> <enc_path> <dec_path>
 * encodes in->enc with alg, decodes enc->dec with 0xE05, prints one TSV line:
 * in_len enc_len dec_len mok fnv_in fnv_enc fnv_dec enc_scratch dec_scratch
 * mok = (dec_len==in_len && memcmp==0) ? 1 : 0. encode_len 0 = rejected (selector or error).
 * no Apple headers. no LZMESH repo reads. dlopen only.
 */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef int compression_algorithm;
typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm);
typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm);
typedef size_t (*ssz_fn)(compression_algorithm);

static uint64_t fnv1a(const uint8_t *b, size_t n) {
    uint64_t h = 1469598103934665603ULL;
    for (size_t i = 0; i < n; i++) { h ^= b[i]; h *= 1099511628211ULL; }
    return h;
}
static uint8_t *slurp(const char *p, size_t *out_n) {
    FILE *f = fopen(p, "rb");
    if (!f) return NULL;
    fseek(f, 0, SEEK_END); long n = ftell(f); fseek(f, 0, SEEK_SET);
    if (n < 0) n = 0;
    uint8_t *b = (uint8_t*)malloc((size_t)n ? (size_t)n : 1);
    if (!b) { fclose(f); return NULL; }
    size_t r = n ? fread(b, 1, (size_t)n, f) : 0;
    fclose(f);
    *out_n = r;
    return b;
}
static int spew(const char *p, const uint8_t *b, size_t n) {
    FILE *f = fopen(p, "wb");
    if (!f) return -1;
    if (n && fwrite(b, 1, n, f) != n) { fclose(f); return -1; }
    fclose(f);
    return 0;
}
int main(int argc, char **argv) {
    if (argc != 5) { fprintf(stderr, "usage: %s <alg_hex> <in> <enc> <dec>\n", argv[0]); return 2; }
    unsigned alg = 0;
    if (sscanf(argv[1], "%x", &alg) != 1) { fprintf(stderr, "bad alg\n"); return 2; }
    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen fail: %s\n", dlerror()); return 3; }
    enc_fn enc = (enc_fn)dlsym(h, "compression_encode_buffer");
    dec_fn dec = (dec_fn)dlsym(h, "compression_decode_buffer");
    ssz_fn ess = (ssz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
    ssz_fn dss = (ssz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
    if (!enc || !dec) { fprintf(stderr, "dlsym fail\n"); return 3; }
    size_t in_n = 0;
    uint8_t *in = slurp(argv[2], &in_n);
    if (!in) { fprintf(stderr, "slurp in fail\n"); return 3; }
    size_t enc_cap = in_n + 1024 + 16;
    if (enc_cap < 1024) enc_cap = 1024;
    uint8_t *encb = (uint8_t*)malloc(enc_cap);
    uint8_t *decb = (uint8_t*)malloc(in_n ? in_n : 1);
    if (!encb || !decb) { fprintf(stderr, "oom\n"); return 3; }
    size_t esz = ess ? ess((compression_algorithm)alg) : 0;
    size_t dsz = dss ? dss((compression_algorithm)0xE05) : 0;
    size_t e = enc(encb, enc_cap, in, in_n, NULL, (compression_algorithm)alg);
    size_t d = 0;
    int mok = 0;
    uint64_t f_in = fnv1a(in, in_n);
    uint64_t f_enc = 0, f_dec = 0;
    if (e > 0) {
        f_enc = fnv1a(encb, e);
        if (spew(argv[3], encb, e) != 0) { fprintf(stderr, "spew enc fail\n"); return 3; }
        d = dec(decb, in_n, encb, e, NULL, (compression_algorithm)0xE05);
        if (d > 0) {
            f_dec = fnv1a(decb, d);
            if (d == in_n && memcmp(in, decb, in_n) == 0) mok = 1;
            if (spew(argv[4], decb, d) != 0) { fprintf(stderr, "spew dec fail\n"); return 3; }
        } else {
            /* decode returned 0: still write empty dec for transcript */
            FILE *f = fopen(argv[4], "wb"); if (f) fclose(f);
        }
    } else {
        FILE *f = fopen(argv[3], "wb"); if (f) fclose(f);
        FILE *g = fopen(argv[4], "wb"); if (g) fclose(g);
    }
    printf("%zu\t%zu\t%zu\t%d\t%016llx\t%016llx\t%016llx\t%zu\t%zu\n",
        in_n, e, d, mok,
        (unsigned long long)f_in, (unsigned long long)f_enc, (unsigned long long)f_dec,
        esz, dsz);
    free(in); free(encb); free(decb);
    return 0;
}
