/* compraw4_enc.c — black-box Apple encoder probe, no link-time compression.
 * dlopen /usr/lib/libcompression.dylib + dlsym 4 fns, NULL scratch.
 * Usage: compraw4_enc <in.bin> <out.lz> <alghex> [decoded_out.bin]
 * Prints: enc=<n> dec=<n> match=<0/1> enc_scratch=<n> dec_scratch=<n> alg=<hex>
 */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef size_t (*enc_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, int);
typedef size_t (*dec_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, int);
typedef size_t (*sz_fn)(int);

int main(int argc, char **argv) {
    if (argc < 4) {
        fprintf(stderr, "usage: %s <in.bin> <out.lz> <alghex> [dec.bin]\n", argv[0]);
        return 2;
    }
    const char *inpath = argv[1];
    const char *outpath = argv[2];
    int alg = (int)strtol(argv[3], NULL, 0);
    const char *decpath = argc >= 5 ? argv[4] : NULL;

    FILE *f = fopen(inpath, "rb");
    if (!f) { perror("fopen in"); return 1; }
    fseek(f, 0, SEEK_END);
    long n = ftell(f);
    fseek(f, 0, SEEK_SET);
    uint8_t *in = malloc(n > 0 ? (size_t)n : 1);
    if (n > 0 && fread(in, 1, (size_t)n, f) != (size_t)n) { perror("fread"); return 1; }
    fclose(f);

    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen fail: %s\n", dlerror()); return 1; }
    enc_fn cenc = (enc_fn)dlsym(h, "compression_encode_buffer");
    dec_fn cdec = (dec_fn)dlsym(h, "compression_decode_buffer");
    sz_fn esz = (sz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
    sz_fn dsz = (sz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
    if (!cenc || !cdec || !esz || !dsz) { fprintf(stderr, "dlsym fail\n"); return 1; }

    size_t cap = (size_t)n + 4096;
    uint8_t *enc = malloc(cap);
    size_t e = cenc(enc, cap, in, (size_t)n, NULL, alg);
    FILE *g = fopen(outpath, "wb");
    if (!g) { perror("fopen out"); return 1; }
    if (e > 0) fwrite(enc, 1, e, g);
    fclose(g);

    uint8_t *dec = malloc(n > 0 ? (size_t)n : 1);
    size_t d = 0;
    int match = 0;
    if (e > 0 && n > 0) {
        d = cdec(dec, (size_t)n, enc, e, NULL, alg);
        match = (d == (size_t)n && memcmp(in, dec, (size_t)n) == 0);
    } else if (e > 0 && n == 0) {
        d = 0;
        match = 1;
    }
    if (decpath && d > 0) {
        FILE *h2 = fopen(decpath, "wb");
        if (h2) { fwrite(dec, 1, d, h2); fclose(h2); }
    }
    printf("enc=%zu dec=%zu match=%d enc_scratch=%zu dec_scratch=%zu alg=0x%x in=%ld\n",
           e, d, match, esz(alg), dsz(alg), alg, n);
    free(in);
    free(enc);
    free(dec);
    return 0;
}
