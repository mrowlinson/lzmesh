/* s313_encode.c — S3.13 worked-example verification harness (own code).
 * Encodes 'A' x 16777216 via live host COMPRESSION_LZMESH (0xE05),
 * dumps bytes, verifies decode round-trip.
 * Build: xcrun clang -O2 -o s313_encode s313_encode.c -lcompression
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
    const size_t N = 16777216u; /* 0x1000000 */
    uint8_t *in = (uint8_t *)malloc(N);
    if (!in) { fprintf(stderr, "malloc in failed\n"); return 2; }
    memset(in, 0x41, N);

    size_t enc_cap = N + 1024;
    uint8_t *enc = (uint8_t *)malloc(enc_cap);
    if (!enc) { fprintf(stderr, "malloc enc failed\n"); return 2; }

    size_t e1 = compression_encode_buffer(enc, enc_cap, in, N, NULL, COMPRESSION_LZMESH);
    printf("enc1_len=%zu\n", e1);
    printf("dec_scratch=%zu enc_scratch=%zu\n",
        compression_decode_scratch_buffer_size(COMPRESSION_LZMESH),
        compression_encode_scratch_buffer_size(COMPRESSION_LZMESH));

    if (e1 == 0) { fprintf(stderr, "encode returned 0\n"); return 3; }
    if (e1 > 4096) {
        printf("enc too large to dump fully, first 64 bytes:\n");
        for (size_t i = 0; i < 64; i++) printf("%02x%s", enc[i], (i+1)%16==0?"\n":" ");
        printf("... total %zu bytes\n", e1);
    } else {
        printf("enc_hex: ");
        for (size_t i = 0; i < e1; i++) printf("%02x%s", enc[i], i+1==e1?"\n":" ");
    }

    FILE *f = fopen("enc.bin", "wb");
    if (f) { fwrite(enc, 1, e1, f); fclose(f); printf("wrote enc.bin %zu bytes\n", e1); }
    else { perror("fopen enc.bin"); }

    /* determinism: encode again, compare */
    uint8_t *enc2 = (uint8_t *)malloc(enc_cap);
    if (!enc2) return 2;
    size_t e2 = compression_encode_buffer(enc2, enc_cap, in, N, NULL, COMPRESSION_LZMESH);
    printf("enc2_len=%zu identical=%d\n", e2, (e1==e2 && memcmp(enc, enc2, e1)==0));

    /* decode round-trip */
    uint8_t *dec = (uint8_t *)malloc(N);
    if (!dec) { fprintf(stderr, "malloc dec failed\n"); return 2; }
    memset(dec, 0x00, N);
    size_t d = compression_decode_buffer(dec, N, enc, e1, NULL, COMPRESSION_LZMESH);
    printf("dec_len=%zu expected=%zu\n", d, N);
    int match = (d == N && memcmp(in, dec, N) == 0);
    printf("roundtrip_match=%d\n", match);
    if (!match) {
        size_t bad = 0;
        size_t first = N;
        for (size_t i = 0; i < (d < N ? d : N); i++) {
            if (dec[i] != 0x41) { if (first == N) first = i; bad++; }
        }
        printf("nonA_count=%zu first_bad=%zu\n", bad, first);
        if (d > 0) {
            printf("dec head 16: ");
            for (size_t i = 0; i < 16 && i < d; i++) printf("%02x ", dec[i]);
            printf("\ndec tail 16: ");
            size_t s = d > 16 ? d - 16 : 0;
            for (size_t i = s; i < d; i++) printf("%02x ", dec[i]);
            printf("\n");
        }
        return 4;
    }
    /* verify all A's explicitly */
    size_t cntA = 0;
    for (size_t i = 0; i < N; i++) if (dec[i] == 0x41) cntA++;
    printf("count_A=%zu\n", cntA);

    free(in); free(enc); free(enc2); free(dec);
    return 0;
}
