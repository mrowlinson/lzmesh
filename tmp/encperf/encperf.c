/* encperf.c — clean-room black-box encode-perf harness (own code, no Apple code).
 * dlopen TARGET_DYLIB, call compression_encode_buffer/decode_buffer, time via clock_gettime.
 * Thread count via task_threads on OWN process only (sampler thread during encode/decode).
 * Build: xcrun clang -O2 -o ep encperf.c -ldl -lpthread
 * Usage: ./ep <sel_hex> <in_path> <out_path> [trials] [sample]
 *   sel_hex: e.g. 0xE05, E05, 3589
 *   trials: timed encode trials (default 5)
 *   sample: 0/1 enable thread sampler during one extra encode+decode (default 0)
 * Output: key=value lines on stdout. Writes first successful encode bytes to out_path.
 */
#include <dlfcn.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>
#include <pthread.h>
#include <mach/mach.h>
#include <unistd.h>
#include <errno.h>

typedef size_t (*enc_fn_t)(uint8_t*,size_t,const uint8_t*,size_t,void*,int);
typedef size_t (*dec_fn_t)(uint8_t*,size_t,const uint8_t*,size_t,void*,int);
typedef size_t (*scratch_fn_t)(int);

static volatile int g_sampling = 0;
static volatile int g_max_threads = 0;

static void *sampler_main(void *arg) {
    (void)arg;
    int mx = 0;
    while (g_sampling) {
        thread_act_array_t list = NULL;
        mach_msg_type_number_t count = 0;
        kern_return_t kr = task_threads(mach_task_self(), &list, &count);
        if (kr == KERN_SUCCESS) {
            if ((int)count > mx) mx = (int)count;
            vm_size_t sz = count * sizeof(thread_act_t);
            if (list && sz) vm_deallocate(mach_task_self(), (vm_address_t)list, sz);
        }
        // tight loop: no sleep, catch short-lived workers
    }
    g_max_threads = mx;
    return NULL;
}

static int baseline_threads(void) {
    thread_act_array_t list = NULL;
    mach_msg_type_number_t count = 0;
    if (task_threads(mach_task_self(), &list, &count) != KERN_SUCCESS) return -1;
    vm_size_t sz = count * sizeof(thread_act_t);
    if (list && sz) vm_deallocate(mach_task_self(), (vm_address_t)list, sz);
    return (int)count;
}

static uint64_t now_ns(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return (uint64_t)ts.tv_sec * 1000000000ull + (uint64_t)ts.tv_nsec;
}

static int cmp_u64(const void *a, const void *b) {
    uint64_t x = *(const uint64_t*)a, y = *(const uint64_t*)b;
    return (x > y) - (x < y);
}

static long parse_sel(const char *s) {
    // accept 0xE05, E05, 3589
    char *end = NULL;
    long v = strtol(s, &end, 0);
    if (end != s && *end == '\0') return v;
    // try hex without 0x
    v = strtol(s, &end, 16);
    if (end != s && *end == '\0') return v;
    return -1;
}

int main(int argc, char **argv) {
    if (argc < 4) {
        fprintf(stderr, "usage: %s <sel_hex> <in_path> <out_path> [trials] [sample]\n", argv[0]);
        return 2;
    }
    long sel = parse_sel(argv[1]);
    const char *in_path = argv[2];
    const char *out_path = argv[3];
    int trials = (argc >= 5) ? atoi(argv[4]) : 5;
    int dosample = (argc >= 6) ? atoi(argv[5]) : 0;
    if (trials < 1) trials = 1;
    if (trials > 101) trials = 101;

    // read input
    FILE *f = fopen(in_path, "rb");
    if (!f) { fprintf(stderr, "open in failed %s: %s\n", in_path, strerror(errno)); return 3; }
    fseek(f, 0, SEEK_END);
    long in_len_l = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (in_len_l < 0) in_len_l = 0;
    size_t in_len = (size_t)in_len_l;
    uint8_t *src = (uint8_t*)malloc(in_len ? in_len : 1);
    if (!src) return 4;
    if (in_len && fread(src, 1, in_len, f) != in_len) { fprintf(stderr, "short read\n"); return 4; }
    fclose(f);

    // dlopen
    const char *candidates[] = {
        "/usr/lib/libcompression.dylib",
        NULL
    };
    void *h = NULL;
    const char *used = NULL;
    for (int i = 0; candidates[i]; i++) {
        h = dlopen(candidates[i], RTLD_NOW);
        if (h) { used = candidates[i]; break; }
    }
    if (!h) {
        // fallback: current process image (if linked)
        h = dlopen(NULL, RTLD_NOW);
        used = "(self)";
    }
    if (!h) { fprintf(stderr, "dlopen failed: %s\n", dlerror()); return 5; }
    enc_fn_t c_encode = (enc_fn_t)dlsym(h, "compression_encode_buffer");
    dec_fn_t c_decode = (dec_fn_t)dlsym(h, "compression_decode_buffer");
    scratch_fn_t c_enc_scratch = (scratch_fn_t)dlsym(h, "compression_encode_scratch_buffer_size");
    scratch_fn_t c_dec_scratch = (scratch_fn_t)dlsym(h, "compression_decode_scratch_buffer_size");
    if (!c_encode || !c_decode) { fprintf(stderr, "dlsym encode/decode failed: %s\n", dlerror()); return 5; }

    size_t enc_scratch_sz = c_enc_scratch ? c_enc_scratch((int)sel) : 0;
    size_t dec_scratch_sz = c_dec_scratch ? c_dec_scratch((int)sel) : 0;

    size_t dst_cap = in_len + 65536;
    if (dst_cap < 1024) dst_cap = 1024;
    // cap dst for huge inputs: +64k enough (worst +6 observed)
    uint8_t *dst = (uint8_t*)malloc(dst_cap);
    uint8_t *dec = (uint8_t*)malloc(in_len ? in_len : 1);
    if (!dst || !dec) return 6;
    memset(dst, 0xA5, dst_cap);

    // warmup (untimed): fault pages, mallocs, branch predictors
    { memset(dst, 0xA5, dst_cap); (void)c_encode(dst, dst_cap, src, in_len, NULL, (int)sel); }
    // timed encode trials
    uint64_t *ns = (uint64_t*)malloc(sizeof(uint64_t) * (size_t)trials);
    size_t out_len_first = 0;
    size_t out_len_last = 0;
    int ok_trials = 0;
    uint8_t *first_out = NULL;
    size_t first_out_cap = 0;
    for (int t = 0; t < trials; t++) {
        memset(dst, 0xA5, dst_cap);
        uint64_t a = now_ns();
        size_t o = c_encode(dst, dst_cap, src, in_len, NULL, (int)sel);
        uint64_t b = now_ns();
        ns[t] = b - a;
        out_len_last = o;
        if (o > 0) {
            ok_trials++;
            if (out_len_first == 0) {
                out_len_first = o;
                first_out_cap = o;
                first_out = (uint8_t*)malloc(o);
                if (first_out) memcpy(first_out, dst, o);
            } else {
                // determinism check: compare to first
                if (o != out_len_first || memcmp(dst, first_out, o) != 0) {
                    // mark nondeterministic via stderr, keep first
                    fprintf(stderr, "WARN trial %d output differs: len %zu vs %zu\n", t, o, out_len_first);
                }
            }
        } else {
            // encode returned 0 (invalid selector or dst too small)
        }
    }
    qsort(ns, (size_t)trials, sizeof(uint64_t), cmp_u64);
    uint64_t ns_min = ns[0];
    uint64_t ns_med = ns[(size_t)trials / 2];
    uint64_t ns_max = ns[(size_t)trials - 1];
    // mean
    __uint128_t acc = 0;
    for (int t = 0; t < trials; t++) acc += ns[t];
    uint64_t ns_mean = (uint64_t)(acc / (uint64_t)trials);

    // decode + roundtrip on first output
    uint64_t dec_ns = 0;
    size_t dec_len = 0;
    int roundtrip = 0;
    if (out_len_first > 0) {
        memset(dec, 0x5A, in_len ? in_len : 1);
        uint64_t a = now_ns();
        dec_len = c_decode(dec, in_len ? in_len : 1, first_out, out_len_first, NULL, (int)sel);
        uint64_t b = now_ns();
        dec_ns = b - a;
        if (in_len == 0) {
            roundtrip = (dec_len == 0) ? 1 : 0;
        } else {
            roundtrip = (dec_len == in_len && memcmp(dec, src, in_len) == 0) ? 1 : 0;
        }
        // write output file
        FILE *of = fopen(out_path, "wb");
        if (of) { fwrite(first_out, 1, out_len_first, of); fclose(of); }
    } else {
        // write empty file for invalid
        FILE *of = fopen(out_path, "wb");
        if (of) fclose(of);
    }

    // thread sampling: one extra encode + one decode under sampler
    int base_thr = baseline_threads();
    int max_thr_enc = -1, max_thr_dec = -1;
    if (dosample) {
        pthread_t th;
        // encode sample
        g_sampling = 1; g_max_threads = 0;
        if (pthread_create(&th, NULL, sampler_main, NULL) == 0) {
            // small spin to let sampler start
            for (volatile int i = 0; i < 100000; i++) {}
            memset(dst, 0xA5, dst_cap);
            (void)c_encode(dst, dst_cap, src, in_len, NULL, (int)sel);
            g_sampling = 0;
            pthread_join(th, NULL);
            max_thr_enc = g_max_threads;
        }
        // decode sample (only if valid output)
        if (out_len_first > 0) {
            g_sampling = 1; g_max_threads = 0;
            if (pthread_create(&th, NULL, sampler_main, NULL) == 0) {
                for (volatile int i = 0; i < 100000; i++) {}
                (void)c_decode(dec, in_len ? in_len : 1, first_out, out_len_first, NULL, (int)sel);
                g_sampling = 0;
                pthread_join(th, NULL);
                max_thr_dec = g_max_threads;
            }
        }
    }

    printf("sel=0x%lX sel_dec=%ld\n", sel & 0xFFFFFFFFL, sel);
    printf("dylib=%s\n", used ? used : "?");
    printf("in=%zu\n", in_len);
    printf("out=%zu\n", out_len_first);
    printf("out_last=%zu\n", out_len_last);
    printf("ok_trials=%d/%d\n", ok_trials, trials);
    printf("enc_ns_min=%llu\n", (unsigned long long)ns_min);
    printf("enc_ns_med=%llu\n", (unsigned long long)ns_med);
    printf("enc_ns_mean=%llu\n", (unsigned long long)ns_mean);
    printf("enc_ns_max=%llu\n", (unsigned long long)ns_max);
    printf("enc_scratch=%zu\n", enc_scratch_sz);
    printf("dec_scratch=%zu\n", dec_scratch_sz);
    printf("dec_len=%zu\n", dec_len);
    printf("dec_ns=%llu\n", (unsigned long long)dec_ns);
    printf("roundtrip=%d\n", roundtrip);
    printf("threads_base=%d\n", base_thr);
    printf("threads_max_enc=%d\n", max_thr_enc);
    printf("threads_max_dec=%d\n", max_thr_dec);
    // raw trial list for variance
    printf("trials_ns=");
    for (int t = 0; t < trials; t++) {
        printf("%llu%s", (unsigned long long)ns[t], (t + 1 < trials) ? "," : "\n");
    }

    free(src); free(dst); free(dec); free(ns); free(first_out);
    return 0;
}
