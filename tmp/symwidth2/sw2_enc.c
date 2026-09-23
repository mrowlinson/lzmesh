/* sw2_enc.c — top-hunter U1 generate+encode+verify. dlopen only. malloc-checked. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <dlfcn.h>
#include <sys/stat.h>

typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);
typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);
typedef size_t (*sz_fn)(int);

static void fill_u1(uint8_t *b, size_t n, uint64_t d, int L) {
    /* P(0xA0+i)[L] + CC*(d-L) + P[L] + DD*tail ; n = d+L+tail */
    size_t tail = n - (size_t)(d + L);
    for (int i = 0; i < L; i++) b[i] = (uint8_t)(0xA0 + i);
    memset(b + L, 0xCC, (size_t)(d - L));
    for (int i = 0; i < L; i++) b[d] = 0; /* placeholder, fixed below */
    for (int i = 0; i < L; i++) b[(size_t)d + i] = (uint8_t)(0xA0 + i);
    memset(b + (size_t)d + L, 0xDD, tail);
}

static int verify_u1(const uint8_t *b, size_t n, uint64_t d, int L) {
    size_t tail = n - (size_t)(d + L);
    for (int i = 0; i < L; i++) if (b[i] != (uint8_t)(0xA0 + i)) return 0;
    for (size_t i = L; i < (size_t)d; i++) if (b[i] != 0xCC) return 0;
    for (int i = 0; i < L; i++) if (b[(size_t)d + i] != (uint8_t)(0xA0 + i)) return 0;
    for (size_t i = 0; i < tail; i++) if (b[(size_t)d + L + i] != 0xDD) return 0;
    return 1;
}

int main(int argc, char **argv) {
    if (argc < 5) {
        fprintf(stderr, "usage: %s <d> <L> <tail> <enc_out> [dylib] [selector]\n", argv[0]);
        return 2;
    }
    uint64_t d = strtoull(argv[1], 0, 0);
    int L = atoi(argv[2]);
    size_t tail = (size_t)strtoull(argv[3], 0, 0);
    const char *enc_out = argv[4];
    const char *dylib = argc > 5 ? argv[5] : "/usr/lib/libcompression.dylib";
    int algo = argc > 6 ? (int)strtol(argv[6], 0, 0) : 0xE05;
    size_t n = (size_t)(d + L + tail);
    printf("U1 d=%llu L=%d tail=%zu n=%zu algo=0x%x dylib=%s\n",
        (unsigned long long)d, L, tail, n, algo, dylib);
    fflush(stdout);

    uint8_t *in = (uint8_t*)malloc(n);
    if (!in) { printf("HOST-LIMIT malloc-in %zu\n", n); return 10; }
    fill_u1(in, n, d, L);

    /* dst small: encoded U1 tiny. 4MB covers; avoids 2G dst. */
    size_t dstcap = 4 * 1024 * 1024;
    uint8_t *enc = (uint8_t*)malloc(dstcap);
    if (!enc) { printf("HOST-LIMIT malloc-enc %zu\n", dstcap); free(in); return 10; }

    void *h = dlopen(dylib, RTLD_NOW);
    if (!h) { printf("DLOPEN-FAIL %s\n", dlerror()); free(in); free(enc); return 3; }
    enc_fn fenc = (enc_fn)dlsym(h, "compression_encode_buffer");
    dec_fn fdec = (dec_fn)dlsym(h, "compression_decode_buffer");
    sz_fn fesz = (sz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
    sz_fn fdsz = (sz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
    if (!fenc || !fdec) { printf("SYM-FAIL\n"); free(in); free(enc); return 3; }
    size_t esz = fesz ? fesz(algo) : 0, dsz = fdsz ? fdsz(algo) : 0;
    printf("scratch enc=%zu dec=%zu\n", esz, dsz); fflush(stdout);

    size_t e = fenc(enc, dstcap, in, n, NULL, algo);
    printf("enc=%zu\n", e); fflush(stdout);
    if (e == 0) {
        printf("REFUSAL encode-returned-0\n");
        free(in); free(enc);
        return 4;
    }
    if (e > dstcap) { printf("OVERFLOW e>dstcap\n"); free(in); free(enc); return 5; }
    FILE *f = fopen(enc_out, "wb");
    if (!f) { printf("WRITE-FAIL %s\n", enc_out); free(in); free(enc); return 6; }
    size_t w = fwrite(enc, 1, e, f); fclose(f);
    printf("wrote=%zu %s\n", w, enc_out); fflush(stdout);
    free(enc); enc = NULL;

    /* free input before decode alloc: peak 1 giant at a time */
    free(in); in = NULL;

    /* decode verify: alloc dec n, decode from file bytes */
    f = fopen(enc_out, "rb");
    if (!f) { printf("READ-FAIL\n"); return 6; }
    fseek(f, 0, SEEK_END); long elen = ftell(f); fseek(f, 0, SEEK_SET);
    uint8_t *eb = (uint8_t*)malloc(elen > 0 ? elen : 1);
    if (!eb) { printf("HOST-LIMIT malloc-eb\n"); fclose(f); return 10; }
    size_t r = fread(eb, 1, elen, f); fclose(f);
    if ((long)r != elen) { printf("READ-SHORT\n"); free(eb); return 6; }

    uint8_t *dec = (uint8_t*)malloc(n);
    if (!dec) { printf("HOST-LIMIT malloc-dec %zu\n", n); free(eb); return 10; }
    size_t dd = fdec(dec, n, eb, elen, NULL, algo);
    printf("dec=%zu expect=%zu\n", dd, n); fflush(stdout);
    int ok = 0;
    if (dd == n) ok = verify_u1(dec, n, d, L);
    printf("RT=%s\n", ok ? "OK" : "FAIL");
    free(dec); free(eb);
    return ok ? 0 : 7;
}
