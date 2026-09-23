/* compraw3_enc.c — cleanroom black-box probe, no link-time compression.
 * build: cc -O2 -o compraw3_enc compraw3_enc.c -ldl
 * usage: ./compraw3_enc <algo_hex> <in_file> <out_file>
 * dlopen /usr/lib/libcompression.dylib, dlsym 4 fns, NULL scratch encode.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <dlfcn.h>

typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);
typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);
typedef size_t (*sz_fn)(int);

static uint8_t *read_all(const char *path, size_t *out_n) {
    FILE *f = fopen(path, "rb");
    if (!f) { perror("fopen in"); exit(2); }
    fseek(f, 0, SEEK_END);
    long n = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (n < 0) n = 0;
    uint8_t *b = (uint8_t*)malloc((size_t)n ? (size_t)n : 1);
    if (n > 0 && fread(b, 1, (size_t)n, f) != (size_t)n) { perror("fread"); exit(2); }
    fclose(f);
    *out_n = (size_t)n;
    return b;
}

int main(int argc, char **argv) {
    if (argc != 4) {
        fprintf(stderr, "usage: %s <algo_hex> <in> <out>\n", argv[0]);
        return 2;
    }
    int algo = (int)strtol(argv[1], NULL, 16);
    size_t in_n = 0;
    uint8_t *in = read_all(argv[2], &in_n);

    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen fail: %s\n", dlerror()); return 3; }
    enc_fn cenc = (enc_fn)dlsym(h, "compression_encode_buffer");
    dec_fn cdec = (dec_fn)dlsym(h, "compression_decode_buffer");
    sz_fn esz = (sz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
    sz_fn dsz = (sz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
    if (!cenc || !cdec || !esz || !dsz) { fprintf(stderr, "dlsym fail\n"); return 3; }

    size_t ds = dsz(algo);
    size_t es = esz(algo);
    size_t cap = in_n + 65536;
    if (cap < 65536) cap = 65536;
    uint8_t *enc = (uint8_t*)malloc(cap);
    size_t e = cenc(enc, cap, in, in_n, NULL, algo);

    if (e > 0) {
        FILE *f = fopen(argv[3], "wb");
        if (!f) { perror("fopen out"); return 2; }
        if (fwrite(enc, 1, e, f) != e) { perror("fwrite"); return 2; }
        fclose(f);
    } else {
        /* still truncate/create empty out for accounting */
        FILE *f = fopen(argv[3], "wb");
        if (f) fclose(f);
    }

    /* round-trip check (decode with NULL scratch, exact-size dst) */
    int match = -1;
    size_t d = 0;
    if (e > 0 && in_n > 0) {
        uint8_t *dec = (uint8_t*)malloc(in_n);
        d = cdec(dec, in_n, enc, e, NULL, algo);
        if (d == in_n) match = (memcmp(in, dec, in_n) == 0) ? 1 : 0;
        else match = 0;
        free(dec);
    } else if (e > 0 && in_n == 0) {
        match = 1; d = 0;
    } else {
        match = 0;
    }

    printf("enc=%zu dec=%zu match=%d dec_scratch=%zu enc_scratch=%zu algo=0x%x in=%zu\n",
           e, d, match, ds, es, algo, in_n);
    free(in);
    free(enc);
    return 0;
}
