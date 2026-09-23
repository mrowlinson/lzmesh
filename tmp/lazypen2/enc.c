/* enc.c — black-box encode/decode probe for COMPRESSION_LZMESH (0xE05).
 * build: xcrun clang -O2 -o enc enc.c -lcompression
 * usage: ./enc <infile> <outfile> [selector-hex]  — encodes, then roundtrip-decodes to verify.
 * prints: in_len enc_len dec_len match dec_scratch enc_scratch
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

static uint8_t *readfile(const char *p, size_t *n) {
    FILE *f = fopen(p, "rb");
    if (!f) { perror("fopen in"); exit(1); }
    fseek(f, 0, SEEK_END); long sz = ftell(f); fseek(f, 0, SEEK_SET);
    uint8_t *b = malloc(sz > 0 ? sz : 1);
    if (sz > 0 && fread(b, 1, sz, f) != (size_t)sz) { perror("fread"); exit(1); }
    fclose(f); *n = sz; return b;
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: %s in out [selhex]\n", argv[0]); return 2; }
    compression_algorithm sel = COMPRESSION_LZMESH;
    if (argc >= 4) sel = (compression_algorithm)strtoul(argv[3], NULL, 0);
    size_t n = 0; uint8_t *in = readfile(argv[1], &n);
    size_t cap = n + 1024 + n / 100;
    if (cap < 64) cap = 64;
    uint8_t *enc = malloc(cap), *dec = malloc(n > 0 ? n : 1);
    size_t e = compression_encode_buffer(enc, cap, in, n, NULL, sel);
    if (e == 0) { printf("enc=0 FAIL in=%zu sel=0x%x\n", n, (unsigned)sel); return 1; }
    FILE *f = fopen(argv[2], "wb");
    if (!f) { perror("fopen out"); return 1; }
    fwrite(enc, 1, e, f); fclose(f);
    size_t d = 0; int match = -1;
    if (n == 0) { d = 0; match = 1; }
    else { d = compression_decode_buffer(dec, n, enc, e, NULL, sel); match = (d == n && memcmp(in, dec, n) == 0); }
    printf("in=%zu enc=%zu dec=%zu match=%d sel=0x%x dec_scratch=%zu enc_scratch=%zu\n",
        n, e, d, match, (unsigned)sel,
        compression_decode_scratch_buffer_size(sel),
        compression_encode_scratch_buffer_size(sel));
    return match == 1 ? 0 : 3;
}
