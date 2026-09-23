/* scratchprobe: decode/encode scratch sizes for selectors 0xE00..0xE0F */
#include <compression.h>
#include <stdio.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
int main(void) {
    for (int s = 0xE00; s <= 0xE0F; s++) {
        size_t d = compression_decode_scratch_buffer_size((compression_algorithm)s);
        size_t e = compression_encode_scratch_buffer_size((compression_algorithm)s);
        printf("sel=0x%03x dec_scratch=%zu enc_scratch=%zu\n", s, d, e);
    }
    return 0;
}
