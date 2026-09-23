/* selprobe: which selectors 0xE00..0xE0F encode nonzero; decode under 0xE05? */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
int main(void) {
    static uint8_t in[4096], enc[8192], dec[4096];
    for (int i = 0; i < 4096; i++) in[i] = (uint8_t)("the quick brown fox jumps over the lazy dog. "[i % 45]);
    for (int s = 0xE00; s <= 0xE0F; s++) {
        size_t e = compression_encode_buffer(enc, sizeof enc, in, sizeof in, NULL, (compression_algorithm)s);
        size_t d05 = 0, dself = 0; int ok05 = 0, okself = 0;
        if (e > 0) {
            d05 = compression_decode_buffer(dec, sizeof dec, enc, e, NULL, COMPRESSION_LZMESH);
            ok05 = (d05 == sizeof in && memcmp(dec, in, sizeof in) == 0);
            dself = compression_decode_buffer(dec, sizeof dec, enc, e, NULL, (compression_algorithm)s);
            okself = (dself == sizeof in && memcmp(dec, in, sizeof in) == 0);
        }
        printf("sel=0x%03x enc=%zu dec05=%zu(ok=%d) decself=%zu(ok=%d)\n", s, e, d05, ok05, dself, okself);
    }
    printf("dec_scratch_E05=%zu enc_scratch_E05=%zu\n",
           compression_decode_scratch_buffer_size(COMPRESSION_LZMESH),
           compression_encode_scratch_buffer_size(COMPRESSION_LZMESH));
    printf("dec_scratch_E09=%zu enc_scratch_E09=%zu\n",
           compression_decode_scratch_buffer_size((compression_algorithm)0xE09),
           compression_encode_scratch_buffer_size((compression_algorithm)0xE09));
    return 0;
}
