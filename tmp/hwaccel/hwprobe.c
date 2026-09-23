/* hwprobe.c — own harness for HW-accel dynamic checks (03 §7.3 shape).
 * build: xcrun clang -g -O0 -o hwprobe hwprobe.c -lcompression
 * usage: ./hwprobe [bytes] [iters]   defaults: 1048576 3
 * Fills input with mixed compressible data, encodes once, decodes iters times.
 * Prints sizes + wall ns per op so profilers have a window to sample. */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <unistd.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static uint64_t now_ns(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return (uint64_t)ts.tv_sec * 1000000000u + (uint64_t)ts.tv_nsec;
}
int main(int argc, char **argv) {
    size_t n = argc > 1 ? strtoull(argv[1], 0, 10) : (1u << 20);
    int iters = argc > 2 ? atoi(argv[2]) : 3;
    uint8_t *in = malloc(n), *enc = malloc(n + 65536), *dec = malloc(n);
    if (!in || !enc || !dec) { fprintf(stderr, "oom\n"); return 2; }
    /* mixed: 60% text-like (low alpha), 30% period-64, 10% random */
    srand(12345);
    for (size_t i = 0; i < n; i++) {
        unsigned r = (unsigned)(i * 100 / (n ? n : 1));
        (void)r;
        if (i % 10 < 6) in[i] = (uint8_t)("the quick brown fox jumps over lazy dogs. 0123456789"[i % 52]);
        else if (i % 10 < 9) in[i] = (uint8_t)(i % 64);
        else in[i] = (uint8_t)rand();
    }
    if (argc > 2 && atoi(argv[2]) < 0) fprintf(stderr, "spin pid=%d\n", (int)getpid());
    uint64_t t0 = now_ns();
    size_t e = compression_encode_buffer(enc, n + 65536, in, n, NULL, COMPRESSION_LZMESH);
    uint64_t t1 = now_ns();
    if (!e) { fprintf(stderr, "encode failed\n"); return 1; }
    size_t d = 0;
    uint64_t t2 = t1, t3 = t1;
    int spin = (iters < 0); /* spin forever until killed: profiler/vmmap window */
    for (int k = 0; spin || k < iters; k++) {
        memset(dec, 0, n);
        t2 = now_ns();
        d = compression_decode_buffer(dec, n, enc, e, NULL, COMPRESSION_LZMESH);
        t3 = now_ns();
        if (d != n || memcmp(in, dec, n)) { fprintf(stderr, "iter %d mismatch d=%zu\n", k, d); return 1; }
    }
    fprintf(stderr, "in=%zu enc=%zu dec=%zu match=1 dec_scratch=%zu enc_scratch=%zu\n",
            n, e, d,
            compression_decode_scratch_buffer_size(COMPRESSION_LZMESH),
            compression_encode_scratch_buffer_size(COMPRESSION_LZMESH));
    fprintf(stderr, "enc_ns=%llu dec_ns_per_iter=%llu\n",
            (unsigned long long)(t1 - t0), (unsigned long long)(t3 - t2));
    return 0;
}
