/* glob_probe.c (own) — lldb spot-confirm for ghidra-glob signatures.
 * build: xcrun clang -g -O0 -o glob_probe glob_probe.c -lcompression */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static uint8_t in[1 << 16], enc[1 << 17], dec[1 << 16];
int main(void) {
    size_t n = sizeof in;
    memset(in, 'A', n);
    size_t ds = compression_decode_scratch_buffer_size(COMPRESSION_LZMESH);
    size_t es = compression_encode_scratch_buffer_size(COMPRESSION_LZMESH);
    size_t e = compression_encode_buffer(enc, sizeof enc, in, n, NULL, COMPRESSION_LZMESH);
    size_t d = compression_decode_buffer(dec, sizeof dec, enc, e, NULL, COMPRESSION_LZMESH);
    fprintf(stderr, "dec_scratch=%zu enc_scratch=%zu enc=%zu dec=%zu match=%d\n",
            ds, es, e, d, memcmp(in, dec, n) == 0);
    return 0;
}
