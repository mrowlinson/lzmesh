/* xo.c — radix vs stock crossover timing (scratch). */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#include "var/enc-d1.c"

static void stock_ins(const uint32_t *freq, uint16_t *q1, unsigned n1) {
    unsigned i;
    for (i = 1u; i < n1; i++) {
        uint16_t x = q1[i];
        unsigned j = i;
        while (j > 0u && freq[x] < freq[q1[j - 1u]]) {
            q1[j] = q1[j - 1u];
            j--;
        }
        q1[j] = x;
    }
}

static uint64_t now_ns(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return (uint64_t)ts.tv_sec * 1000000000u + (uint64_t)ts.tv_nsec;
}

int main(void) {
    static uint32_t freq[64][256];
    static uint16_t init[256];
    unsigned n, k, r;
    uint64_t t0;
    srand(42);
    for (k = 0u; k < 64u; k++)
        for (r = 0u; r < 256u; r++)
            freq[k][r] = 1u + (uint32_t)rand() % 65535u;
    for (r = 0u; r < 256u; r++)
        init[r] = (uint16_t)r;
    for (n = 16u; n <= 256u; n += 16u) {
        uint16_t w[256], t[256];
        uint64_t dt_ins, dt_rad;
        int it = 20000;
        uint64_t ck = 0u;
        t0 = now_ns();
        for (r = 0u; r < (unsigned)it; r++) {
            memcpy(w, init, n * 2);
            stock_ins(freq[r & 63u], w, n);
            ck += w[0] + w[n - 1u];
        }
        dt_ins = now_ns() - t0;
        t0 = now_ns();
        for (r = 0u; r < (unsigned)it; r++) {
            memcpy(w, init, n * 2);
            lzmesh_u35_radix_idx(freq[r & 63u], w, t, n);
            ck += w[0] + w[n - 1u];
        }
        dt_rad = now_ns() - t0;
        printf("n=%u ins=%.1fns radix=%.1fns ratio=%.2f ck=%llu\n", n,
               (double)dt_ins / it, (double)dt_rad / it,
               (double)dt_ins / (double)dt_rad, (unsigned long long)ck);
    }
    return 0;
}
