// boundsrc-A own harness. Build: xcrun clang -g -O0 -o harness harness.c -lcompression
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

#define N 12288
static uint8_t in[N], enc[N + 256], dec[N];

static uint32_t xs = 0x12345678;
static uint32_t rnd(void) { xs ^= xs << 13; xs ^= xs >> 17; xs ^= xs << 5; return xs; }

__attribute__((noinline)) static void mark(int id) {
    __asm__ volatile("" : : : "memory");
}

static void fill_random(void) {
    xs = 0x12345678;
    for (int i = 0; i < N; i++) in[i] = (uint8_t)(rnd() >> 9);
}

// remove accidental ABC occurrences in [lo,hi), then plant ABC at 0 and d
static void plant3(int d) {
    fill_random();
    for (int i = 1; i < d + 3 && i + 2 < N; i++) {
        if (in[i] == 'A' && in[i + 1] == 'B' && in[i + 2] == 'C') in[i] ^= 0xFF;
    }
    in[0] = 'A'; in[1] = 'B'; in[2] = 'C'; in[3] = 'Q';
    in[d] = 'A'; in[d + 1] = 'B'; in[d + 2] = 'C'; in[d + 3] = 'R';
}

// len-4 positive control: ABCD at 0 and d, 5th byte differs
static void plant4(int d) {
    fill_random();
    for (int i = 1; i < d + 4 && i + 3 < N; i++) {
        if (in[i] == 'A' && in[i + 1] == 'B' && in[i + 2] == 'C' && in[i + 3] == 'D') in[i] ^= 0xFF;
    }
    in[0] = 'A'; in[1] = 'B'; in[2] = 'C'; in[3] = 'D'; in[4] = 'Q';
    in[d] = 'A'; in[d + 1] = 'B'; in[d + 2] = 'C'; in[d + 3] = 'D'; in[d + 4] = 'R';
}

// AB-repeat base, CDE plants with distinct guards
static void plantAB(int d) {
    for (int i = 0; i < N; i++) in[i] = (i & 1) ? 'B' : 'A';
    int q = 100;
    in[q] = 'C'; in[q + 1] = 'D'; in[q + 2] = 'E'; in[q + 3] = 'Q';
    in[q + d] = 'C'; in[q + 1 + d] = 'D'; in[q + 2 + d] = 'E'; in[q + 3 + d] = 'R';
}

static void runcase(int id, const char *name, compression_algorithm level, void (*plant)(int), int d) {
    plant(d);
    mark(id);
    size_t e = compression_encode_buffer(enc, sizeof enc, in, N, NULL, level);
    size_t g = compression_decode_buffer(dec, sizeof dec, enc, e, NULL, COMPRESSION_LZMESH);
    int ok = (g == (size_t)N && memcmp(in, dec, N) == 0);
    printf("case %d %-10s level=0x%x d=%d enc=%zu rt=%s\n", id, name, (unsigned)level, d, e,
           ok ? "OK" : "FAIL");
}

int main(void) {
    printf("dec_scratch=%zu enc_scratch=%zu\n",
           compression_decode_scratch_buffer_size(COMPRESSION_LZMESH),
           compression_encode_scratch_buffer_size(COMPRESSION_LZMESH));
    runcase(1, "rnd3", COMPRESSION_LZMESH, plant3, 4095);
    runcase(2, "rnd3", COMPRESSION_LZMESH, plant3, 4096);
    runcase(3, "rnd3", (compression_algorithm)0xE01, plant3, 4095);
    runcase(4, "rnd3", (compression_algorithm)0xE01, plant3, 4096);
    runcase(5, "rnd3", (compression_algorithm)0xE09, plant3, 4095);
    runcase(6, "rnd3", (compression_algorithm)0xE09, plant3, 4096);
    runcase(7, "rnd4ctl", COMPRESSION_LZMESH, plant4, 4095);
    runcase(8, "rnd4ctl", COMPRESSION_LZMESH, plant4, 4096);
    runcase(9, "ab3", COMPRESSION_LZMESH, plantAB, 4095);
    runcase(10, "ab3", COMPRESSION_LZMESH, plantAB, 4096);
    return 0;
}
