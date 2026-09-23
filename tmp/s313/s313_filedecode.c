/* s313_filedecode.c — decode enc.bin from DISK via live host decoder.
 * Independent of s313_encode's in-memory roundtrip: proves bytes on disk decode.
 * Build: xcrun clang -O2 -o s313_filedecode s313_filedecode.c -lcompression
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
    FILE *f = fopen("enc.bin", "rb");
    if (!f) { perror("enc.bin"); return 2; }
    fseek(f, 0, SEEK_END); long elen = ftell(f); fseek(f, 0, SEEK_SET);
    uint8_t *enc = malloc(elen);
    if (!enc) return 2;
    if (fread(enc, 1, elen, f) != (size_t)elen) { fprintf(stderr, "short read\n"); return 2; }
    fclose(f);
    printf("file_len=%ld\nfile_hex:", elen);
    for (long i = 0; i < elen; i++) printf(" %02x", enc[i]);
    printf("\n");
    const size_t N = 16777216u;
    uint8_t *dec = malloc(N);
    if (!dec) return 2;
    size_t d = compression_decode_buffer(dec, N, enc, elen, NULL, COMPRESSION_LZMESH);
    printf("filedecode_len=%zu expected=%zu\n", d, N);
    size_t cntA = 0, first_bad = N;
    for (size_t i = 0; i < d; i++) {
        if (dec[i] == 0x41) cntA++;
        else if (first_bad == N) first_bad = i;
    }
    printf("count_A=%zu first_bad=%zu match=%d\n", cntA, first_bad, (d == N && cntA == N));
    free(enc); free(dec);
    return (d == N && cntA == N) ? 0 : 4;
}
