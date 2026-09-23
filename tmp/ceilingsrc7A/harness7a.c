/* ceilingsrc7A harness: E00 250KB zeros -> 6 blocks; prints enc size + block walk. */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
#define SEL ((compression_algorithm)0xE00)
int main(void) {
    size_t n = 250000;
    uint8_t *in = malloc(n), *enc = malloc(n + 1024);
    memset(in, 0, n);
    size_t e = compression_encode_buffer(enc, n + 1024, in, n, NULL, SEL);
    printf("enc=%zu\n", e);
    size_t pos = 0, bi = 0;
    while (pos < e) {
        uint8_t tag = enc[pos];
        if (tag == 0xFF) { printf("blk%zu END @%zu\n", bi, pos); break; }
        if (tag == 0x00) {
            uint32_t ds; memcpy(&ds, enc + pos + 1, 4);
            printf("blk%zu RAW ds=%u blen=%u\n", bi, ds, ds + 5); pos += 5 + ds;
        } else if (tag == 0x01) {
            uint32_t ds; uint16_t bo, fo;
            memcpy(&ds, enc + pos + 1, 4); memcpy(&bo, enc + pos + 5, 2); memcpy(&fo, enc + pos + 7, 2);
            printf("blk%zu COMP ds=%u bo=%u fo=%u blen=%u\n", bi, ds, bo, fo, fo + 10); pos += fo + 10;
        } else { printf("BADTAG %02x @%zu\n", tag, pos); break; }
        bi++;
        if (bi > 200) break;
    }
    printf("dec_scratch=%zu enc_scratch=%zu\n",
        compression_decode_scratch_buffer_size(SEL), compression_encode_scratch_buffer_size(SEL));
    return 0;
}
