/* compraw7_enc.c — cleanroom black-box harness, own build.
 * dlopen TARGET_DYLIB, dlsym 4 fns, NULL scratch, no link-time compression.
 * usage: compraw7_enc <algo_hex> <in_path> <out_lz_path>
 * prints: enc=<n> dec=<n> match=<0/1> dec_scratch=<n> enc_scratch=<n> in=<n>
 */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);
typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);
typedef size_t (*scratch_fn)(int);

int main(int argc, char **argv) {
    if (argc != 4) {
        fprintf(stderr, "usage: %s <algo_hex> <in> <out_lz>\n", argv[0]);
        return 2;
    }
    char *endp = NULL;
    long algo_l = strtol(argv[1], &endp, 16);
    if (endp == argv[1]) { fprintf(stderr, "bad algo\n"); return 2; }
    int algo = (int)algo_l;

    const char *in_path = argv[2];
    const char *out_path = argv[3];

    FILE *f = fopen(in_path, "rb");
    if (!f) { perror("fopen in"); return 3; }
    fseek(f, 0, SEEK_END);
    long in_n = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (in_n < 0) { perror("ftell"); fclose(f); return 3; }
    uint8_t *in = (uint8_t*)malloc((size_t)in_n ? (size_t)in_n : 1);
    if (!in) { fclose(f); return 3; }
    if (in_n > 0 && fread(in, 1, (size_t)in_n, f) != (size_t)in_n) { perror("fread"); fclose(f); return 3; }
    fclose(f);

    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen fail: %s\n", dlerror()); return 4; }
    enc_fn f_enc = (enc_fn)dlsym(h, "compression_encode_buffer");
    dec_fn f_dec = (dec_fn)dlsym(h, "compression_decode_buffer");
    scratch_fn f_enc_sz = (scratch_fn)dlsym(h, "compression_encode_scratch_buffer_size");
    scratch_fn f_dec_sz = (scratch_fn)dlsym(h, "compression_decode_scratch_buffer_size");
    if (!f_enc || !f_dec || !f_enc_sz || !f_dec_sz) { fprintf(stderr, "dlsym fail\n"); return 4; }

    size_t dec_scratch = f_dec_sz(algo);
    size_t enc_scratch = f_enc_sz(algo);

    size_t enc_cap = (size_t)in_n + 4096;
    if (enc_cap < 4096) enc_cap = 4096;
    uint8_t *enc = (uint8_t*)malloc(enc_cap);
    uint8_t *dec = (uint8_t*)malloc((size_t)in_n ? (size_t)in_n : 1);
    if (!enc || !dec) return 5;

    size_t e = f_enc(enc, enc_cap, in, (size_t)in_n, NULL, algo);
    size_t d = 0;
    int match = 0;
    if (e > 0 && e <= enc_cap) {
        FILE *o = fopen(out_path, "wb");
        if (!o) { perror("fopen out"); return 6; }
        if (fwrite(enc, 1, e, o) != e) { perror("fwrite"); fclose(o); return 6; }
        fclose(o);
        if (in_n == 0) {
            match = 1;
            d = 0;
        } else {
            d = f_dec(dec, (size_t)in_n, enc, e, NULL, algo);
            if (d == (size_t)in_n && memcmp(in, dec, (size_t)in_n) == 0) match = 1;
        }
    } else {
        /* encode-zero: still report, no out file */
        e = 0;
        d = 0;
        match = 0;
    }
    printf("enc=%zu dec=%zu match=%d dec_scratch=%zu enc_scratch=%zu in=%ld algo=0x%x\n",
        e, d, match, dec_scratch, enc_scratch, in_n, algo);
    free(in); free(enc); free(dec);
    dlclose(h);
    return 0;
}
