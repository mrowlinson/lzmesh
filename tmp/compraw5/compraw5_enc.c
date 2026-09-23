/* compraw5_enc.c — black-box Apple encoder CLI, dlopen only, no link-time compression.
 * Usage: ./compraw5_enc <in.bin> <out.lz> <algo_hex> [dec.bin]
 * Prints: enc=<n> dec=<m> match=<0/1> enc_scratch=<a> dec_scratch=<b> algo=<hex>
 * Scratch NULL (Apple allocates internally). Dylib: /usr/lib/libcompression.dylib
 */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef size_t (*enc_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, int);
typedef size_t (*dec_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, int);
typedef size_t (*sz_fn)(int);

static uint8_t *read_file(const char *p, size_t *out_n) {
    FILE *f = fopen(p, "rb");
    if (!f) { perror("fopen in"); exit(2); }
    fseek(f, 0, SEEK_END);
    long n = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (n < 0) { perror("ftell"); exit(2); }
    uint8_t *b = malloc((size_t)n ? (size_t)n : 1);
    if (!b) { perror("malloc"); exit(2); }
    if (n > 0 && fread(b, 1, (size_t)n, f) != (size_t)n) { perror("fread"); exit(2); }
    fclose(f);
    *out_n = (size_t)n;
    return b;
}

int main(int argc, char **argv) {
    if (argc < 4) {
        fprintf(stderr, "usage: %s <in.bin> <out.lz> <algo_hex> [dec.bin]\n", argv[0]);
        return 2;
    }
    const char *in_p = argv[1], *out_p = argv[2];
    char *end = NULL;
    long algo_l = strtol(argv[3], &end, 0);
    if (end == argv[3]) { fprintf(stderr, "bad algo %s\n", argv[3]); return 2; }
    int algo = (int)algo_l;
    const char *dec_p = argc >= 5 ? argv[4] : NULL;

    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen fail %s\n", dlerror()); return 3; }
    enc_fn enc = (enc_fn)dlsym(h, "compression_encode_buffer");
    dec_fn dec = (dec_fn)dlsym(h, "compression_decode_buffer");
    sz_fn enc_sz = (sz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
    sz_fn dec_sz = (sz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
    if (!enc || !dec || !enc_sz || !dec_sz) { fprintf(stderr, "dlsym fail\n"); return 3; }

    size_t in_n = 0;
    uint8_t *in = read_file(in_p, &in_n);
    size_t esz = enc_sz(algo), dsz = dec_sz(algo);

    size_t enc_cap = in_n + 65536;
    if (enc_cap < 65536) enc_cap = 65536;
    uint8_t *encb = malloc(enc_cap);
    if (!encb) { perror("malloc enc"); return 2; }
    size_t e = enc(encb, enc_cap, in, in_n, NULL, algo);

    FILE *f = fopen(out_p, "wb");
    if (!f) { perror("fopen out"); return 2; }
    if (e > 0 && fwrite(encb, 1, e, f) != e) { perror("fwrite"); return 2; }
    fclose(f);

    size_t d = 0;
    int match = 0;
    uint8_t *decb = NULL;
    if (e > 0 && in_n > 0) {
        decb = malloc(in_n);
        if (!decb) { perror("malloc dec"); return 2; }
        d = dec(decb, in_n, encb, e, NULL, algo);
        match = (d == in_n && memcmp(decb, in, in_n) == 0);
        if (dec_p) {
            FILE *g = fopen(dec_p, "wb");
            if (g) { if (d > 0) fwrite(decb, 1, d, g); fclose(g); }
        }
    } else if (e > 0 && in_n == 0) {
        /* empty input: decode with 1-byte buf, expect 0 */
        uint8_t tmp[1];
        d = dec(tmp, sizeof tmp, encb, e, NULL, algo);
        match = (d == 0);
    }
    printf("enc=%zu dec=%zu match=%d enc_scratch=%zu dec_scratch=%zu algo=0x%x\n",
           e, d, match, esz, dsz, algo);
    free(in); free(encb); if (decb) free(decb);
    return 0;
}
