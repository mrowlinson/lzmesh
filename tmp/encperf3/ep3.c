/* ep3.c — clean-room black-box probe (own code, no sibling reads).
 * dlopen Apple /usr/lib/libcompression.dylib, call compression_encode_buffer.
 * build: xcrun clang -O2 -o ep3 ep3.c -ldl
 * usage: ep3 <selhex> <in> <out> [trials]
 * selhex parsed base-16 (e05, e09, 0xe05 all ok).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <dlfcn.h>
#include <time.h>

typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);
typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);

static int cmp_u64(const void *a, const void *b) {
    uint64_t x = *(const uint64_t*)a, y = *(const uint64_t*)b;
    if (x < y) return -1; if (x > y) return 1; return 0;
}
static uint64_t now_ns(void) {
    struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t);
    return (uint64_t)t.tv_sec * 1000000000ull + (uint64_t)t.tv_nsec;
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: ep3 <selhex> <in> <out> [trials]\n"); return 2; }
    int sel = (int)strtol(argv[1], NULL, 16);
    const char *in_path = argv[2], *out_path = argv[3];
    int trials = argc >= 5 ? atoi(argv[4]) : 7;
    if (trials < 1) trials = 1; if (trials > 100) trials = 100;

    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen fail %s\n", dlerror()); return 3; }
    enc_fn enc = (enc_fn)dlsym(h, "compression_encode_buffer");
    dec_fn dec = (dec_fn)dlsym(h, "compression_decode_buffer");
    if (!enc || !dec) { fprintf(stderr, "dlsym fail\n"); return 3; }

    FILE *f = fopen(in_path, "rb");
    if (!f) { perror("fopen in"); return 4; }
    fseek(f, 0, SEEK_END); long in_len = ftell(f); fseek(f, 0, SEEK_SET);
    if (in_len < 0) in_len = 0;
    uint8_t *inb = malloc(in_len ? (size_t)in_len : 1);
    if (in_len && fread(inb, 1, (size_t)in_len, f) != (size_t)in_len) { perror("fread"); return 4; }
    fclose(f);

    size_t enc_cap = (size_t)in_len + 65536 + 16;
    uint8_t *encb = malloc(enc_cap);
    uint8_t *decb = malloc(in_len ? (size_t)in_len : 1);
    if (!encb || !decb) { fprintf(stderr, "oom\n"); return 5; }

    /* warmup */
    size_t out_len = enc(encb, enc_cap, inb, (size_t)in_len, NULL, sel);
    if (in_len >= 0 && out_len == 0 && in_len != 0) {
        /* encode failed; still report */
    }
    uint64_t *ns = malloc(sizeof(uint64_t) * (size_t)trials);
    for (int i = 0; i < trials; i++) {
        uint64_t t0 = now_ns();
        out_len = enc(encb, enc_cap, inb, (size_t)in_len, NULL, sel);
        uint64_t t1 = now_ns();
        ns[i] = t1 - t0;
    }
    qsort(ns, (size_t)trials, sizeof(uint64_t), cmp_u64);
    uint64_t mn = ns[0], mx = ns[trials-1], med = ns[trials/2];
    double mean = 0; for (int i = 0; i < trials; i++) mean += (double)ns[i];
    mean /= trials;

    /* roundtrip on last encode */
    int rt = 0;
    if (out_len > 0) {
        size_t d = 0;
        if (in_len == 0) { rt = (out_len == 1 && encb[0] == 0xFF); }
        else {
            d = dec(decb, (size_t)in_len, encb, out_len, NULL, sel);
            rt = (d == (size_t)in_len && memcmp(inb, decb, (size_t)in_len) == 0);
        }
    } else if (in_len == 0) { rt = 0; }

    FILE *o = fopen(out_path, "wb");
    if (o && out_len) fwrite(encb, 1, out_len, o);
    if (o) fclose(o);

    printf("sel=%x in=%ld out=%zu rt=%d trials=%d min=%llu med=%llu mean=%.0f max=%llu\n",
        sel, in_len, out_len, rt, trials,
        (unsigned long long)mn, (unsigned long long)med, mean, (unsigned long long)mx);
    fflush(stdout);
    free(ns); free(inb); free(encb); free(decb);
    return 0;
}
