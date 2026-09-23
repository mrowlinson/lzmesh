#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

static uint8_t in[1 << 16];
static uint8_t enc[1 << 17];
static uint8_t dec[1 << 16];
static uint8_t dec_scratch[65536];

int main(int argc, char **argv) {
    int doseep = (argc > 1 && strcmp(argv[1], "sleep") == 0);
    if (doseep) {
        fprintf(stderr, "probe-sim pid=%d sleeping 30s for attach\n", (int)getpid());
        sleep(30);
        fprintf(stderr, "probe-sim awake\n");
    }
    size_t n = sizeof in;
    const char *mode = (argc > (doseep ? 2 : 1)) ? argv[doseep ? 2 : 1] : "A1k";
    if (strcmp(mode, "A64k") == 0) {
        n = sizeof in;
        memset(in, 'A', n);
    } else if (strcmp(mode, "AB") == 0) {
        n = sizeof in;
        for (size_t i = 0; i < n; i++) in[i] = (i & 1) ? 'B' : 'A';
    } else if (strcmp(mode, "text") == 0) {
        const char *s = "the quick brown fox jumps over the lazy dog. ";
        size_t sl = strlen(s);
        n = sizeof in;
        for (size_t i = 0; i < n; i++) in[i] = (uint8_t)s[i % sl];
    } else if (strcmp(mode, "rand16") == 0) {
        n = sizeof in;
        uint32_t x = 1;
        for (size_t i = 0; i < n; i++) { x ^= x << 13; x ^= x >> 17; x ^= x << 5; in[i] = (uint8_t)(x & 15); }
    } else if (strcmp(mode, "rand4") == 0) {
        n = sizeof in;
        uint32_t x = 1;
        for (size_t i = 0; i < n; i++) { x ^= x << 13; x ^= x >> 17; x ^= x << 5; in[i] = (uint8_t)(x & 3); }
    } else if (strcmp(mode, "seq") == 0) {
        n = sizeof in;
        for (size_t i = 0; i < n; i++) in[i] = (uint8_t)(i & 255);
    } else { /* A1k default */
        n = 1024;
        memset(in, 'A', n);
    }
    size_t dec_ssz = compression_decode_scratch_buffer_size(COMPRESSION_LZMESH);
    size_t enc_ssz = compression_encode_scratch_buffer_size(COMPRESSION_LZMESH);
    fprintf(stderr, "in=%p enc=%p dec=%p dec_scratch=%p n=%zu dec_scratch_sz=%zu enc_scratch_sz=%zu\n",
            (void *)in, (void *)enc, (void *)dec, (void *)dec_scratch, n, dec_ssz, enc_ssz);
    memset(enc, 0, sizeof enc);
    memset(dec, 0, sizeof dec);
    memset(dec_scratch, 0xA5, sizeof dec_scratch);
    size_t e = compression_encode_buffer(enc, sizeof enc, in, n, NULL, COMPRESSION_LZMESH);
    fprintf(stderr, "enc=%zu tag0=%02x\n", e, e ? enc[0] : 0);
    size_t d = compression_decode_buffer(dec, sizeof dec, enc, e, dec_scratch, COMPRESSION_LZMESH);
    int match = (d == n && memcmp(in, dec, n) == 0);
    fprintf(stderr, "dec=%zu match=%d\n", d, match);
    if (doseep) {
        fprintf(stderr, "probe-sim done pid=%d sleeping 20s for post-attach\n", (int)getpid());
        sleep(20);
    }
    return 0;
}
