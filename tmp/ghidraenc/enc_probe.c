/* enc_probe.c — own black-box probe, ghidra-enc track.
 * Confirms Ghidra-derived scratch-size deswitch + level dispatch {0,1,5,9}.
 * build: xcrun clang -O0 -o enc_probe enc_probe.c -lcompression */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(void) {
    int sels[] = {0xE00, 0xE01, 0xE02, 0xE05, 0xE09};
    for (int i = 0; i < 5; i++) {
        size_t es = compression_encode_scratch_buffer_size((compression_algorithm)sels[i]);
        printf("sel=0x%03x enc_scratch=%zu\n", sels[i], es);
    }
    printf("dec_scratch_E05=%zu\n",
           compression_decode_scratch_buffer_size((compression_algorithm)0xE05));
    size_t n = 65536;
    uint8_t *in = malloc(n), *enc = malloc(n + 16), *scratch = malloc(9000000);
    for (size_t i = 0; i < n; i++) in[i] = (uint8_t)(i * 31 + 7);
    for (int i = 0; i < 5; i++) {
        size_t e = compression_encode_buffer(enc, n + 16, in, n, scratch,
                                             (compression_algorithm)sels[i]);
        printf("sel=0x%03x enc_bytes=%zu\n", sels[i], e);
    }
    /* NULL-scratch path must agree (determinism cross-check) */
    size_t e1 = compression_encode_buffer(enc, n + 16, in, n, NULL,
                                          (compression_algorithm)0xE05);
    printf("sel=0xE05 NULL-scratch enc_bytes=%zu\n", e1);
    free(in); free(enc); free(scratch);
    return 0;
}
