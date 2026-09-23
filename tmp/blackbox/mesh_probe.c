/* tmp/re/blackbox/mesh_probe.c — 03 §7.3 probe, absolute paths in build cmd only.
 * build: xcrun clang -g -O0 -o /Users/mrowlinson/Projects/LZMESH/tmp/re/blackbox/mesh_probe /Users/mrowlinson/Projects/LZMESH/tmp/re/blackbox/mesh_probe.c -lcompression
 */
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
    memset(in, 'A', n);                     /* start degenerate, escalate from here */
    size_t e = compression_encode_buffer(enc, sizeof enc, in, n, NULL, COMPRESSION_LZMESH);
    size_t d = compression_decode_buffer(dec, sizeof dec, enc, e, NULL, COMPRESSION_LZMESH);
    fprintf(stderr, "enc=%zu dec=%zu match=%d dec_scratch=%zu enc_scratch=%zu\n",
            e, d, memcmp(in, dec, n) == 0,
            compression_decode_scratch_buffer_size(COMPRESSION_LZMESH),
            compression_encode_scratch_buffer_size(COMPRESSION_LZMESH));
    return 0;
}
