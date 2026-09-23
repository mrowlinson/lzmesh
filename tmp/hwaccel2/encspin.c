/* encspin.c — U-HW2 encode spin for sample attribution (own harness).
 * Spins compression_encode_buffer on 1MB alpha4 @L9. Prints iters.
 * Build: xcrun clang -O2 -o encspin encspin.c -lcompression
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#define SEL_L9 ((compression_algorithm)0xE09)
static uint64_t rng = 0xdeadbeef;
static uint64_t xs(void) { uint64_t x=rng; x^=x<<13; x^=x>>7; x^=x<<17; rng=x; return x; }
static uint64_t now_ns(void){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return (uint64_t)t.tv_sec*1000000000u+(uint64_t)t.tv_nsec;}
int main(int argc, char **argv) {
    double secs = argc > 1 ? atof(argv[1]) : 8.0;
    size_t n = 1048576;
    uint8_t *in = malloc(n), *enc = malloc(n + 65536);
    rng = 0xdeadbeef ^ (uint64_t)n;
    for (size_t i = 0; i < n; i++) in[i] = (uint8_t)('A' + (xs() >> 33) % 4);
    // warmup
    size_t e0 = compression_encode_buffer(enc, n + 65536, in, n, NULL, SEL_L9);
    printf("warmup enc=%zu\n", e0); fflush(stdout);
    uint64_t t0 = now_ns(); long it = 0;
    while ((now_ns() - t0) < (uint64_t)(secs * 1e9)) {
        volatile size_t e = compression_encode_buffer(enc, n + 65536, in, n, NULL, SEL_L9);
        (void)e; it++;
    }
    uint64_t t1 = now_ns();
    printf("iters=%ld total_ms=%.1f ms_per_iter=%.2f\n", it, (t1-t0)/1e6, (t1-t0)/1e6/it);
    return 0;
}
