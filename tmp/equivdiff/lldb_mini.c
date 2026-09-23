/* lldb_mini.c — minimal deterministic target for lldb spot-logging.
 * Encodes two inputs (run + text), decodes both, prints sizes. Fast (<1s).
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
int main(void) {
    static uint8_t in[65536], enc[131072], dec[65536];
    memset(in, 'A', 10000);
    size_t e1 = compression_encode_buffer(enc, sizeof enc, in, 10000, NULL, COMPRESSION_LZMESH);
    size_t d1 = compression_decode_buffer(dec, sizeof dec, enc, e1, NULL, COMPRESSION_LZMESH);
    printf("run e=%zu d=%zu ok=%d\n", e1, d1, d1==10000&&memcmp(in,dec,10000)==0);
    const char *t="The quick brown fox jumps over the lazy dog. ";
    size_t tl=strlen(t);
    for (size_t i=0;i<50000;i++) in[i]=t[i%tl];
    size_t e2 = compression_encode_buffer(enc, sizeof enc, in, 50000, NULL, COMPRESSION_LZMESH);
    size_t d2 = compression_decode_buffer(dec, sizeof dec, enc, e2, NULL, COMPRESSION_LZMESH);
    printf("text e=%zu d=%zu ok=%d\n", e2, d2, d2==50000&&memcmp(in,dec,50000)==0);
    printf("scratch d=%zu e=%zu\n",
        compression_decode_scratch_buffer_size(COMPRESSION_LZMESH),
        compression_encode_scratch_buffer_size(COMPRESSION_LZMESH));
    return 0;
}
