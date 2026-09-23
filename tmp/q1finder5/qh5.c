/* qh5.c — own probe harness, no Apple headers. dlopen cache copy. */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/time.h>

typedef int32_t calg;
typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, calg);
typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, calg);
typedef size_t (*ssz_fn)(calg);

static long long us_now(void) {
    struct timeval tv; gettimeofday(&tv, 0);
    return (long long)tv.tv_sec * 1000000LL + tv.tv_usec;
}
static uint8_t* slurp(const char* p, size_t* n) {
    FILE* f = fopen(p, "rb"); if (!f) return 0;
    fseek(f, 0, SEEK_END); long s = ftell(f); fseek(f, 0, SEEK_SET);
    uint8_t* b = malloc(s > 0 ? (size_t)s : 1);
    if (s > 0 && fread(b, 1, (size_t)s, f) != (size_t)s) { fclose(f); free(b); return 0; }
    fclose(f); *n = (size_t)(s > 0 ? s : 0); return b;
}
static int dump(const char* p, const uint8_t* b, size_t n) {
    FILE* f = fopen(p, "wb"); if (!f) return -1;
    if (n && fwrite(b, 1, n, f) != n) { fclose(f); return -1; }
    fclose(f); return 0;
}

int main(int argc, char** argv) {
    if (argc < 2) { fprintf(stderr, "usage: qh5 sizes|enc|dec ...\n"); return 2; }
    void* h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) h = dlopen("libcompression.dylib", RTLD_NOW);
    if (!h) h = dlopen(NULL, RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen fail %s\n", dlerror()); return 1; }
    enc_fn E = (enc_fn)dlsym(h, "compression_encode_buffer");
    dec_fn D = (dec_fn)dlsym(h, "compression_decode_buffer");
    ssz_fn DS = (ssz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
    ssz_fn ES = (ssz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
    if (!E || !D || !DS || !ES) { fprintf(stderr, "dlsym fail\n"); return 1; }

    if (!strcmp(argv[1], "sizes")) {
        calg a = argc > 2 ? (calg)strtol(argv[2], 0, 0) : (calg)0xE05;
        printf("dec_scratch=%zu enc_scratch=%zu\n", DS(a), ES(a));
        return 0;
    }
    if (!strcmp(argv[1], "enc")) {
        /* qh5 enc <in> <out> [alg=0xE05] [reps=1] */
        if (argc < 4) return 2;
        size_t n = 0; uint8_t* in = slurp(argv[2], &n); if (!in && n) return 1;
        calg a = argc > 4 ? (calg)strtol(argv[4], 0, 0) : (calg)0xE05;
        int reps = argc > 5 ? atoi(argv[5]) : 1;
        size_t cap = n + 1024 + n / 100;
        if (cap < 1024) cap = 1024;
        uint8_t* out = malloc(cap);
        size_t e = 0; long long t0 = us_now();
        for (int i = 0; i < reps; i++) e = E(out, cap, in, n, NULL, a);
        long long dt = us_now() - t0;
        /* determinism: second encode */
        size_t cap2 = cap; uint8_t* out2 = malloc(cap2);
        size_t e2 = E(out2, cap2, in, n, NULL, a);
        int det = (e == e2 && !memcmp(out, out2, e));
        /* roundtrip */
        uint8_t* dec = malloc(n > 0 ? n : 1);
        size_t d = D(dec, n, out, e, NULL, a);
        int match = (d == n && (n == 0 || !memcmp(in, dec, n)));
        if (dump(argv[3], out, e)) return 1;
        printf("in=%zu enc=%zu dec=%zu match=%d det=%d ns=%lld\n",
               n, e, d, match, det, reps > 0 ? dt * 1000LL / reps : 0);
        return 0;
    }
    if (!strcmp(argv[1], "dec")) {
        if (argc < 4) return 2;
        size_t n = 0; uint8_t* in = slurp(argv[2], &n); if (!in && n) return 1;
        size_t cap = argc > 4 ? (size_t)strtoul(argv[4], 0, 0) : 65536;
        calg a = argc > 5 ? (calg)strtol(argv[5], 0, 0) : (calg)0xE05;
        uint8_t* out = malloc(cap > 0 ? cap : 1);
        size_t d = D(out, cap, in, n, NULL, a);
        if (dump(argv[3], out, d > cap ? cap : d)) return 1;
        printf("in=%zu dec=%zu cap=%zu\n", n, d, cap);
        return 0;
    }
    fprintf(stderr, "unknown cmd\n");
    return 2;
}
