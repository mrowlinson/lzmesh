/* qh.c — cleanroom black-box harness, no Apple headers.
 * dlopen /usr/lib/libcompression.dylib, time compression_encode_buffer.
 * usage: ./qh <sel_hex> <in> <out> [trials]
 */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);
typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);
typedef size_t (*sz_fn)(int);

static uint64_t now_ns(void) {
    struct timespec t;
    clock_gettime(CLOCK_MONOTONIC, &t);
    return (uint64_t)t.tv_sec * 1000000000ull + (uint64_t)t.tv_nsec;
}
static int cmp_u64(const void *a, const void *b) {
    uint64_t x = *(const uint64_t*)a, y = *(const uint64_t*)b;
    return (x > y) - (x < y);
}

int main(int argc, char **argv) {
    if (argc < 4) {
        fprintf(stderr, "usage: %s <sel_hex> <in> <out> [trials]\n", argv[0]);
        return 2;
    }
    int sel = (int)strtol(argv[1], NULL, 0);
    const char *in_path = argv[2];
    const char *out_path = argv[3];
    int trials = argc > 4 ? atoi(argv[4]) : 11;
    if (trials < 1) trials = 1;
    if (trials > 101) trials = 101;

    FILE *f = fopen(in_path, "rb");
    if (!f) { perror("fopen in"); return 3; }
    fseek(f, 0, SEEK_END);
    long in_sz = ftell(f);
    fseek(f, 0, SEEK_SET);
    uint8_t *inb = malloc(in_sz > 0 ? (size_t)in_sz : 16);
    if (in_sz > 0 && fread(inb, 1, (size_t)in_sz, f) != (size_t)in_sz) { perror("fread"); return 3; }
    fclose(f);

    const char *dylib = "/usr/lib/libcompression.dylib";
    void *h = dlopen(dylib, RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen fail %s\n", dlerror()); return 4; }
    enc_fn enc = (enc_fn)dlsym(h, "compression_encode_buffer");
    dec_fn dec = (dec_fn)dlsym(h, "compression_decode_buffer");
    sz_fn enc_sz = (sz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
    sz_fn dec_sz = (sz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
    if (!enc || !dec || !enc_sz || !dec_sz) { fprintf(stderr, "dlsym fail\n"); return 4; }

    size_t esz = enc_sz(sel);
    size_t dsz = dec_sz(sel);
    size_t enc_cap = (size_t)in_sz + 1024;
    if (enc_cap < 1024) enc_cap = 1024;
    uint8_t *encb = malloc(enc_cap);
    uint8_t *decb = malloc(in_sz > 0 ? (size_t)in_sz + 64 : 64);
    memset(encb, 0, enc_cap);

    /* warmup */
    size_t e0 = enc(encb, enc_cap, inb, (size_t)(in_sz > 0 ? in_sz : 0), NULL, sel);
    (void)e0;
    uint64_t *ns = malloc(sizeof(uint64_t) * (size_t)trials);
    size_t e_last = 0;
    for (int i = 0; i < trials; i++) {
        memset(encb, 0, enc_cap);
        uint64_t t0 = now_ns();
        e_last = enc(encb, enc_cap, inb, (size_t)(in_sz > 0 ? in_sz : 0), NULL, sel);
        uint64_t t1 = now_ns();
        ns[i] = t1 - t0;
    }
    qsort(ns, (size_t)trials, sizeof(uint64_t), cmp_u64);
    uint64_t mn = ns[0], md = ns[trials/2], mx = ns[trials-1];
    unsigned __int128 acc = 0;
    for (int i = 0; i < trials; i++) acc += ns[i];
    uint64_t mean = (uint64_t)(acc / (unsigned)trials);

    /* decode check */
    size_t d_out = 0;
    uint64_t dec_ns = 0;
    int match = 0;
    if (e_last > 0 && in_sz >= 0) {
        memset(decb, 0, in_sz > 0 ? (size_t)in_sz + 64 : 64);
        uint64_t t0 = now_ns();
        d_out = dec(decb, (size_t)(in_sz > 0 ? in_sz : 0), encb, e_last, NULL, sel);
        uint64_t t1 = now_ns();
        dec_ns = t1 - t0;
        if (d_out == (size_t)in_sz && (in_sz == 0 || memcmp(decb, inb, (size_t)in_sz) == 0))
            match = 1;
    } else if (e_last == 0 && in_sz == 0) {
        match = 0;
    }

    FILE *o = fopen(out_path, "wb");
    if (!o) { perror("fopen out"); return 3; }
    if (e_last > 0) fwrite(encb, 1, e_last, o);
    fclose(o);

    printf("sel=0x%x in=%ld out=%zu dec=%zu match=%d enc_min=%llu enc_med=%llu enc_mean=%llu enc_max=%llu dec_ns=%llu esc=%zu dsc=%zu via=%s trials=%d\n",
        sel, in_sz, e_last, d_out, match,
        (unsigned long long)mn, (unsigned long long)md, (unsigned long long)mean, (unsigned long long)mx,
        (unsigned long long)dec_ns, esz, dsz, dylib, trials);
    free(inb); free(encb); free(decb); free(ns);
    return 0;
}
