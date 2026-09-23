/* qh4.c — own dlopen harness, no Apple headers, manual dlsym. No copy. */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

typedef uint32_t calg;
typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, calg);
typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, calg);
typedef size_t (*sz_fn)(calg);

static uint64_t ns_now(void) {
    struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t);
    return (uint64_t)t.tv_sec*1000000000ull + (uint64_t)t.tv_nsec;
}

static uint8_t* slurp(const char* p, size_t* n) {
    FILE* f = fopen(p, "rb");
    if (!f) return 0;
    fseek(f, 0, SEEK_END); long s = ftell(f); fseek(f, 0, SEEK_SET);
    uint8_t* b = (uint8_t*)malloc(s > 0 ? (size_t)s : 1);
    if (s > 0 && fread(b, 1, (size_t)s, f) != (size_t)s) { fclose(f); free(b); return 0; }
    fclose(f); *n = (size_t)(s > 0 ? s : 0); return b;
}

static int dump(const char* p, uint8_t* b, size_t n) {
    FILE* f = fopen(p, "wb");
    if (!f) return -1;
    if (n && fwrite(b, 1, n, f) != n) { fclose(f); return -1; }
    fclose(f); return 0;
}

int main(int argc, char** argv) {
    /* usage: qh4 enc <in> <out.lz> <dec.bin> [level-hex] [trials] [encscratch.dump] [decscratch.dump] */
    if (argc < 5) { fprintf(stderr, "usage: qh4 enc in out dec [lvl] [trials] [escr] [dscr]\n"); return 2; }
    const char* mode = argv[1];
    if (strcmp(mode, "enc") != 0) { fprintf(stderr, "only enc\n"); return 2; }
    const char* pin = argv[2]; const char* pout = argv[3]; const char* pdec = argv[4];
    calg lvl = 0xE05;
    if (argc > 5) lvl = (calg)strtoul(argv[5], 0, 0);
    int trials = 7;
    if (argc > 6) trials = atoi(argv[6]);
    const char* pescr = argc > 7 ? argv[7] : 0;
    const char* pdscr = argc > 8 ? argv[8] : 0;

    void* h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen fail %s\n", dlerror()); return 3; }
    enc_fn fenc = (enc_fn)dlsym(h, "compression_encode_buffer");
    dec_fn fdec = (dec_fn)dlsym(h, "compression_decode_buffer");
    sz_fn fesz = (sz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
    sz_fn fdsz = (sz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
    if (!fenc || !fdec || !fesz || !fdsz) { fprintf(stderr, "dlsym fail\n"); return 3; }

    size_t n = 0; uint8_t* in = slurp(pin, &n);
    if (!in) { fprintf(stderr, "slurp %s fail\n", pin); return 3; }
    size_t cap = n + 1024 + 16;
    uint8_t* enc = (uint8_t*)malloc(cap);
    uint8_t* dec = (uint8_t*)malloc(n > 0 ? n : 1);
    size_t esz = fesz(lvl), dsz = fdsz(lvl);
    void* es = esz ? malloc(esz) : 0;
    void* ds = dsz ? malloc(dsz) : 0;
    if (es) memset(es, 0xA5, esz);
    if (ds) memset(ds, 0x5A, dsz);

    /* warmup once with NULL scratch (determinism check needs own scratch too) */
    size_t e0 = fenc(enc, cap, in, n, 0, lvl);
    /* timed trials with own scratch */
    uint64_t best = ~0ull; size_t e = 0;
    for (int t = -1; t < trials; t++) {
        if (es) memset(es, 0xA5, esz);
        uint64_t s = ns_now();
        e = fenc(enc, cap, in, n, es, lvl);
        uint64_t d = ns_now() - s;
        if (t >= 0 && d < best) best = d;
    }
    size_t d = 0;
    if (e > 0) {
        if (ds) memset(ds, 0x5A, dsz);
        d = fdec(dec, n, enc, e, ds, lvl);
    }
    int match = (d == n && (n == 0 || memcmp(in, dec, n) == 0));
    /* NULL-scratch determinism: re-encode NULL, compare bytes */
    uint8_t* enc2 = (uint8_t*)malloc(cap);
    size_t e2 = fenc(enc2, cap, in, n, 0, lvl);
    int det = (e2 == e && memcmp(enc, enc2, e) == 0);
    printf("lvl=0x%x n=%zu enc=%zu dec=%zu match=%d det=%d bestns=%llu esz=%zu dsz=%zu e0=%zu\n",
        lvl, n, e, d, match, det, (unsigned long long)(best == ~0ull ? 0 : best), esz, dsz, e0);
    fflush(stdout);
    if (dump(pout, enc, e)) return 4;
    if (dump(pdec, dec, d)) return 4;
    if (pescr && es) { if (dump(pescr, (uint8_t*)es, esz)) return 4; }
    if (pdscr && ds) { if (dump(pdscr, (uint8_t*)ds, dsz)) return 4; }
    return 0;
}
