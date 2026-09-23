/* lenbound enc_dump — own harness, Apple black-box measurement only.
 * Encodes 'A' x N with COMPRESSION_LZMESH (0xE05), dumps hex, round-trip checks.
 * Usage: ./enc_dump N [out.bin]
 * Writes enc file, prints sizes + hex to stdout.
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: %s N [out.bin]\n", argv[0]); return 2; }
    long N = atol(argv[1]);
    if (N <= 0 || N > 40000000) { fprintf(stderr, "bad N=%ld\n", N); return 2; }
    size_t n = (size_t)N;
    uint8_t *in = malloc(n);
    size_t enc_cap = n + 4096;
    uint8_t *enc = malloc(enc_cap);
    uint8_t *dec = malloc(n ? n : 1);
    if (!in || !enc || !dec) { fprintf(stderr, "oom\n"); return 1; }
    memset(in, 'A', n);
    size_t dec_scratch = compression_decode_scratch_buffer_size(COMPRESSION_LZMESH);
    size_t enc_scratch = compression_encode_scratch_buffer_size(COMPRESSION_LZMESH);
    size_t e = compression_encode_buffer(enc, enc_cap, in, n, NULL, COMPRESSION_LZMESH);
    fprintf(stderr, "N=%zu enc=%zu dec_scratch=%zu enc_scratch=%zu\n", n, e, dec_scratch, enc_scratch);
    if (e == 0) { fprintf(stderr, "encode returned 0\n"); return 1; }
    size_t d = compression_decode_buffer(dec, n, enc, e, NULL, COMPRESSION_LZMESH);
    int match = (d == n && memcmp(in, dec, n) == 0);
    fprintf(stderr, "dec=%zu match=%d\n", d, match);
    const char *out = (argc >= 3) ? argv[2] : NULL;
    if (out) {
        FILE *f = fopen(out, "wb");
        if (!f) { perror("fopen"); return 1; }
        if (fwrite(enc, 1, e, f) != e) { perror("fwrite"); return 1; }
        fclose(f);
        fprintf(stderr, "wrote %s (%zu bytes)\n", out, e);
    }
    /* hex to stdout, space-separated lowercase */
    for (size_t i = 0; i < e; i++) {
        printf("%02x%s", enc[i], (i + 1 < e) ? " " : "\n");
    }
    free(in); free(enc); free(dec);
    return 0;
}
