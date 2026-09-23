#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>

#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

static uint8_t in[1024];
static uint8_t enc[2048];
static uint8_t dec[1024];

int main(void) {
    size_t n = sizeof in;
    memset(in, 'A', n);
    size_t e = compression_encode_buffer(enc, sizeof enc, in, n, NULL, COMPRESSION_LZMESH);
    size_t d = 0;
    int match = 0;
    if (e > 0) {
        d = compression_decode_buffer(dec, sizeof dec, enc, e, NULL, COMPRESSION_LZMESH);
        match = (d == n && memcmp(in, dec, n) == 0);
    }
    size_t ds = compression_decode_scratch_buffer_size(COMPRESSION_LZMESH);
    size_t es = compression_encode_scratch_buffer_size(COMPRESSION_LZMESH);
    printf("enc=%zu dec=%zu match=%d dec_scratch=%zu enc_scratch=%zu\n", e, d, match, ds, es);
    fflush(stdout);
    return (e > 0 && match) ? 0 : 1;
}
