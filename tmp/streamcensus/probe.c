/* streamcensus probe: live host codec 0xE05 exists? scratch sizes? */
#include <compression.h>
#include <stdio.h>
#include <string.h>
#include <stdint.h>
#include <stdlib.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
int main(void) {
    size_t ds = compression_decode_scratch_buffer_size(COMPRESSION_LZMESH);
    size_t es = compression_encode_scratch_buffer_size(COMPRESSION_LZMESH);
    printf("dec_scratch=%zu enc_scratch=%zu\n", ds, es);
    static uint8_t in[256], enc[8192], dec[256];
    for (int i=0;i<256;i++) in[i]=(uint8_t)i;
    size_t e = compression_encode_buffer(enc, sizeof enc, in, sizeof in, NULL, COMPRESSION_LZMESH);
    printf("enc256=%zu\n", e);
    if (e>0) {
        printf("first16:");
        for (size_t i=0;i<e && i<16;i++) printf(" %02x", enc[i]);
        printf("\n");
        size_t d = compression_decode_buffer(dec, sizeof dec, enc, e, NULL, COMPRESSION_LZMESH);
        printf("dec=%zu match=%d\n", d, d==sizeof in && memcmp(in,dec,sizeof in)==0);
    }
    /* empty */
    uint8_t enc0[16];
    size_t e0 = compression_encode_buffer(enc0, sizeof enc0, in, 0, NULL, COMPRESSION_LZMESH);
    printf("enc0=%zu bytes:", e0);
    for (size_t i=0;i<e0;i++) printf(" %02x", enc0[i]);
    printf("\n");
    return 0;
}
