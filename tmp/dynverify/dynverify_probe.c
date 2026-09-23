/* dynverify_probe.c — independent Stage-3 verification probe (clean-room).
 * Modes mirror sibling dyn_probe.c (A64k/rand64k/pat4k/A4k/alpha4) so runs are
 * comparable; written fresh in this dir. Build:
 * xcrun clang -g -O0 -o dynverify_probe dynverify_probe.c -lcompression
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static uint8_t in[1 << 16], enc[1 << 17], dec[1 << 16];
static uint8_t dec_scratch[65536];
static uint8_t enc_scratch[1388428];
static uint64_t lcg_state = 0x12345678u;
static uint8_t lcg_next(void) {
    lcg_state = lcg_state * 6364136223846793005ULL + 1442695040888963407ULL;
    return (uint8_t)(lcg_state >> 33);
}
int main(int argc, char **argv) {
    const char *mode = argc > 1 ? argv[1] : "A64k";
    size_t n = sizeof in;
    if (!strcmp(mode, "A64k")) {
        memset(in, 'A', n);
    } else if (!strcmp(mode, "rand64k")) {
        for (size_t i = 0; i < n; i++) in[i] = lcg_next();
    } else if (!strcmp(mode, "pat4k")) {
        n = 4096;
        for (size_t i = 0; i < n; i++) in[i] = (uint8_t)(0x41 + (i % 8));
    } else if (!strcmp(mode, "A4k")) {
        n = 4096;
        memset(in, 'A', n);
    } else if (!strcmp(mode, "alpha4")) {
        for (size_t i = 0; i < n; i++) in[i] = (uint8_t)(0x41 + (lcg_next() % 4));
    } else {
        fprintf(stderr, "unknown mode %s\n", mode);
        return 2;
    }
    size_t e = compression_encode_buffer(enc, sizeof enc, in, n, &enc_scratch[0], COMPRESSION_LZMESH);
    memset(dec_scratch, 0xA5, sizeof dec_scratch);
    memset(dec, 0x5A, sizeof dec);
    size_t d = compression_decode_buffer(dec, sizeof dec, enc, e, &dec_scratch[0], COMPRESSION_LZMESH);
    int match = (d == n) && (memcmp(in, dec, n) == 0);
    fprintf(stderr, "mode=%s enc=%zu dec=%zu match=%d dec_scratch=%zu enc_scratch=%zu\n",
            mode, e, d, match,
            compression_decode_scratch_buffer_size(COMPRESSION_LZMESH),
            compression_encode_scratch_buffer_size(COMPRESSION_LZMESH));
    fprintf(stderr, "enc_ptr=%p dec_ptr=%p src_ptr=%p scratch_ptr=%p\n",
            (void*)enc, (void*)dec, (void*)enc, (void*)dec_scratch);
    return match ? 0 : 1;
}
