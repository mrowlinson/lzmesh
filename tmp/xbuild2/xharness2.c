/* xbuild2 harness: explicit-path dlopen, 4 entry points, timed encode+decode.
 * Usage: prog <selhex: E00/E01/E05/E09 or 0xE05> <in> <out> [trials] [sample]
 * dlopen path: $LIBCOMPRESSION_PATH or /usr/lib/libcompression.dylib.
 * Under DYLD_ROOT_PATH (sim) resolves inside sim root; host cache untouched for sim cells.
 * Prints single RESULT line to stdout. Writes encoded bytes to <out>.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <dlfcn.h>
#include <time.h>
#include <pthread.h>
#include <unistd.h>

#ifdef __APPLE__
#include <mach/mach.h>
#endif

typedef int compression_algorithm;
typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm);
typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm);
typedef size_t (*sz_fn)(compression_algorithm);

static uint64_t now_ns(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return (uint64_t)ts.tv_sec * 1000000000ull + (uint64_t)ts.tv_nsec;
}
static int cmp_u64(const void *a, const void *b) {
    uint64_t x = *(const uint64_t*)a, y = *(const uint64_t*)b;
    return (x > y) - (x < y);
}

/* thread sampler: tight task_threads loop, records max count */
static volatile int sampler_run = 0;
static volatile unsigned sampler_max = 0;
static void *sampler_loop(void *arg) {
    (void)arg;
#ifdef __APPLE__
    while (sampler_run) {
        thread_act_array_t th = NULL;
        mach_msg_type_number_t n = 0;
        if (task_threads(mach_task_self(), &th, &n) == KERN_SUCCESS) {
            if (n > sampler_max) sampler_max = n;
            vm_deallocate(mach_task_self(), (vm_address_t)th, n * sizeof(thread_act_t));
        }
    }
#endif
    return NULL;
}
static unsigned current_threads(void) {
#ifdef __APPLE__
    thread_act_array_t th = NULL;
    mach_msg_type_number_t n = 0;
    if (task_threads(mach_task_self(), &th, &n) == KERN_SUCCESS) {
        vm_deallocate(mach_task_self(), (vm_address_t)th, n * sizeof(thread_act_t));
        return n;
    }
#endif
    return 0;
}

static uint8_t *read_file(const char *p, size_t *out_n) {
    FILE *f = fopen(p, "rb");
    if (!f) return NULL;
    fseek(f, 0, SEEK_END);
    long n = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (n < 0) n = 0;
    uint8_t *b = (uint8_t*)malloc((size_t)n > 0 ? (size_t)n : 1);
    if (!b) { fclose(f); return NULL; }
    size_t r = n > 0 ? fread(b, 1, (size_t)n, f) : 0;
    fclose(f);
    *out_n = r;
    return b;
}

int main(int argc, char **argv) {
    if (argc < 4) {
        fprintf(stderr, "usage: %s <selhex> <in> <out> [trials] [sample]\n", argv[0]);
        return 2;
    }
    unsigned sel = 0;
    {
        const char *s = argv[1];
        if (s[0] == '0' && (s[1] == 'x' || s[1] == 'X')) s += 2;
        if (s[0] == 'E' || s[0] == 'e') { /* E05 form */ }
        sel = (unsigned)strtoul(s, NULL, 16);
    }
    const char *in_p = argv[2], *out_p = argv[3];
    int trials = argc >= 5 ? atoi(argv[4]) : 5;
    if (trials < 1) trials = 1;
    if (trials > 50) trials = 50;
    int sample = argc >= 6 ? atoi(argv[5]) : 0;

    const char *dpath = getenv("LIBCOMPRESSION_PATH");
    if (!dpath || !dpath[0]) dpath = "/usr/lib/libcompression.dylib";
    void *h = dlopen(dpath, RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen fail %s: %s\n", dpath, dlerror()); return 3; }
    enc_fn f_enc = (enc_fn)dlsym(h, "compression_encode_buffer");
    dec_fn f_dec = (dec_fn)dlsym(h, "compression_decode_buffer");
    sz_fn f_esz = (sz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
    sz_fn f_dsz = (sz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
    if (!f_enc || !f_dec || !f_esz || !f_dsz) {
        fprintf(stderr, "dlsym fail\n");
        return 3;
    }
    compression_algorithm algo = (compression_algorithm)sel;
    size_t esz = f_esz(algo), dsz = f_dsz(algo);

    size_t in_n = 0;
    uint8_t *in_b = read_file(in_p, &in_n);
    if (!in_b) { fprintf(stderr, "read fail %s\n", in_p); return 3; }
    size_t out_cap = in_n + 4096;
    if (out_cap < 4096) out_cap = 4096;
    uint8_t *out_b = (uint8_t*)malloc(out_cap);
    uint8_t *out_prev = (uint8_t*)malloc(out_cap);
    if (!out_b || !out_prev) return 3;

    /* warmup untimed */
    size_t warm = f_enc(out_b, out_cap, in_b, in_n, NULL, algo);
    (void)warm;

    uint64_t *ts = (uint64_t*)malloc(sizeof(uint64_t) * (size_t)trials);
    size_t out_n = 0;
    int det = 1;
    size_t first_n = 0;
    for (int i = 0; i < trials; i++) {
        uint64_t t0 = now_ns();
        size_t n = f_enc(out_b, out_cap, in_b, in_n, NULL, algo);
        uint64_t t1 = now_ns();
        ts[i] = t1 - t0;
        out_n = n;
        if (i == 0) {
            first_n = n;
            if (n > 0 && n <= out_cap) memcpy(out_prev, out_b, n);
        } else {
            if (n != first_n) det = 0;
            else if (n > 0 && memcmp(out_b, out_prev, n) != 0) det = 0;
        }
    }
    qsort(ts, (size_t)trials, sizeof(uint64_t), cmp_u64);
    uint64_t mn = ts[0], md = ts[(size_t)trials / 2];
    uint64_t mx = ts[(size_t)trials - 1];
    __uint128_t acc = 0;
    for (int i = 0; i < trials; i++) acc += ts[i];
    uint64_t mean = (uint64_t)(acc / (unsigned)trials);

    /* write output */
    {
        FILE *f = fopen(out_p, "wb");
        if (f) {
            if (out_n > 0) fwrite(out_b, 1, out_n, f);
            fclose(f);
        }
    }

    /* decode + roundtrip */
    size_t dec_cap = in_n > 0 ? in_n : 1;
    uint8_t *dec_b = (uint8_t*)malloc(dec_cap);
    uint64_t d0 = now_ns();
    size_t dec_n = f_dec(dec_b, dec_cap, out_b, out_n, NULL, algo);
    uint64_t d1 = now_ns();
    uint64_t dec_ns = d1 - d0;
    int rt = (dec_n == in_n && (in_n == 0 || memcmp(dec_b, in_b, in_n) == 0)) ? 1 : 0;
    /* empty-input edge: enc 1B ff, dec 0 bytes -> rt requires dec_n==0 */
    if (in_n == 0) rt = (dec_n == 0) ? 1 : 0;

    /* thread sample during one more encode */
    unsigned base_th = 0, max_enc = 0;
    if (sample) {
        base_th = current_threads();
        sampler_max = 0;
        sampler_run = 1;
        pthread_t th;
        pthread_create(&th, NULL, sampler_loop, NULL);
        /* give sampler a moment to start */
        usleep(2000);
        sampler_max = 0;
        size_t sn = f_enc(out_b, out_cap, in_b, in_n, NULL, algo);
        (void)sn;
        /* also sample decode once */
        size_t dn2 = f_dec(dec_b, dec_cap, out_b, out_n, NULL, algo);
        (void)dn2;
        sampler_run = 0;
        pthread_join(th, NULL);
        max_enc = sampler_max;
    }

    printf("RESULT sel=%03X in=%zu out=%zu enc_min=%llu enc_med=%llu enc_mean=%llu enc_max=%llu dec=%zu dec_ns=%llu rt=%d det=%d escratch=%zu dscratch=%zu base_th=%u max_th=%u trials=%d\n",
        sel, in_n, out_n,
        (unsigned long long)mn, (unsigned long long)md,
        (unsigned long long)mean, (unsigned long long)mx,
        dec_n, (unsigned long long)dec_ns, rt, det, esz, dsz, base_th, max_enc, trials);
    free(ts);
    free(in_b); free(out_b); free(out_prev); free(dec_b);
    return 0;
}
