/* l1probe.c — OWN harness: L6-miss vs L7-hit cells at L1 (0xE01) on host codec.
 * Build: xcrun clang -g -O0 -o l1probe l1probe.c -lcompression
 * Usage: ./l1probe 6|7   (match length; d=28 P=500 seed fixed)
 * Prints enc sizes + FNV1a64. Exit 0.
 * No token decode: TAKE/SKIP observed via lldb at L1 take-site (see l1lldb.txt).
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
#define ALG_L1 ((compression_algorithm)0xE01)
#define ALG_L5 ((compression_algorithm)0xE05)

static uint64_t rng_state;
static uint32_t next_u32(void) {
    uint64_t x = rng_state;
    x ^= x >> 12; x ^= x << 25; x ^= x >> 27;
    rng_state = x;
    return (uint32_t)(x * 0x2545F4914F6CDD1DULL >> 32);
}

static uint64_t fnv1a64(const uint8_t *b, size_t n) {
    uint64_t h = 0xcbf29ce484222325ULL;
    for (size_t i = 0; i < n; i++) { h ^= b[i]; h *= 0x100000001b3ULL; }
    return h;
}

/* count occurrences of V[0..L) in buf[0..n) */
static int count_occ(const uint8_t *buf, size_t n, const uint8_t *V, int L) {
    int c = 0;
    for (size_t i = 0; i + (size_t)L <= n; i++)
        if (!memcmp(buf + i, V, L)) c++;
    return c;
}

int main(int argc, char **argv) {
    int L = (argc > 1) ? atoi(argv[1]) : 6;
    int P = (argc > 2) ? atoi(argv[2]) : 500;
    const int d = 28, TAIL = 1000;
    const size_t n = (size_t)P + L + TAIL;
    static uint8_t src[8192], enc[16384], dec[8192];
    if (n > sizeof src) { fprintf(stderr, "too big\n"); return 2; }

    rng_state = 0x62060007ULL ^ ((uint64_t)L * 0x9E3779B97F4A7C15ULL);
    /* random pre, nonzero bytes to keep guards simple */
    for (int i = 0; i < P + L; i++) {
        uint8_t v;
        do { v = (uint8_t)(next_u32() & 0xFF); } while (v == 0);
        src[i] = v;
    }
    /* test = copy of source bytes at distance d */
    memcpy(src + P, src + P - d, L);
    memset(src + P + L, 0, TAIL);
    /* guards: no forward extension at source (8th-byte differ for L7),
     * no backward extension, V unique to source+test */
    if (src[P - d + L] == 0) src[P - d + L] = 0x7F;       /* 8th byte differs */
    if (src[P - d - 1] == src[P - 1]) src[P - d - 1] ^= 0xFF;
    if (src[P - d - 1] == 0) src[P - d - 1] = 0x3F;
    int occ = count_occ(src, P + L, src + P, L);
    if (occ != 2) {
        /* re-roll pre bytes outside V to break accidental 3rd occurrence */
        for (int tries = 0; tries < 50 && occ != 2; tries++) {
            for (int i = 0; i < P - d; i++) {
                uint8_t v;
                do { v = (uint8_t)(next_u32() & 0xFF); } while (v == 0);
                src[i] = v;
            }
            memcpy(src + P - d, src + P, L); /* keep source V */
            if (src[P - d + L] == 0) src[P - d + L] = 0x7F;
            occ = count_occ(src, P + L, src + P, L);
        }
    }
    printf("L=%d d=%d P=%d n=%zu occ=%d src8=0x%02x test8=0x%02x back=%d\n",
           L, d, P, n, occ, src[P - d + L], src[P + L],
           src[P - d - 1] != src[P - 1]);

    size_t el1 = compression_encode_buffer(enc, sizeof enc, src, n, NULL, ALG_L1);
    uint64_t f1 = fnv1a64(enc, el1);
    size_t dl1 = compression_decode_buffer(dec, sizeof dec, enc, el1, NULL, ALG_L1);
    int ok1 = (dl1 == n && !memcmp(dec, src, n));
    printf("L1 enc=%zu fnv=%016llx dec=%zu roundtrip=%d\n",
           el1, (unsigned long long)f1, dl1, ok1);

    size_t el5 = compression_encode_buffer(enc, sizeof enc, src, n, NULL, ALG_L5);
    uint64_t f5 = fnv1a64(enc, el5);
    size_t dl5 = compression_decode_buffer(dec, sizeof dec, enc, el5, NULL, ALG_L5);
    int ok5 = (dl5 == n && !memcmp(dec, src, n));
    printf("L5 enc=%zu fnv=%016llx dec=%zu roundtrip=%d\n",
           el5, (unsigned long long)f5, dl5, ok5);
    printf("DS=%zu ES-L1=%zu ES-L5=%zu\n",
           compression_decode_scratch_buffer_size(ALG_L5),
           compression_encode_scratch_buffer_size(ALG_L1),
           compression_encode_scratch_buffer_size(ALG_L5));
    return 0;
}
