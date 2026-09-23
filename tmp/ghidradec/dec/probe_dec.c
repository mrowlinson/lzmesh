#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static uint8_t in[4096], enc[8192], dec[4096];
int main(void) {
    memset(in, 'A', sizeof in);
    size_t ds = compression_decode_scratch_buffer_size(COMPRESSION_LZMESH);
    size_t es = compression_encode_scratch_buffer_size(COMPRESSION_LZMESH);
    size_t e = compression_encode_buffer(enc, sizeof enc, in, sizeof in, NULL, COMPRESSION_LZMESH);
    size_t d = compression_decode_buffer(dec, sizeof dec, enc, e, NULL, COMPRESSION_LZMESH);
    printf("dec_scratch=%zu enc_scratch=%zu enc=%zu dec=%zu match=%d\n",
           ds, es, e, d, memcmp(in, dec, sizeof in) == 0);
    printf("tag0=%02x ds0=%u\n", enc[0],
           (unsigned)(enc[1] | (enc[2] << 8) | (enc[3] << 16) | (enc[4] << 24)));
    return 0;
}
