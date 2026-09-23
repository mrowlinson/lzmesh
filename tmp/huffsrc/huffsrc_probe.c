/* huffsrc_probe.c — own harness, E00 cells for Huffman-source lldb probe.
 * build: xcrun clang -g -O0 -o huffsrc_probe huffsrc_probe.c -lcompression */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define E00 ((compression_algorithm)0xE00)
#define E05 ((compression_algorithm)COMPRESSION_LZMESH)

static uint8_t *in, *enc, *dec;
static size_t IN_SZ = 70000, ENC_SZ;

static size_t run_one(const char *name, uint8_t *buf, size_t n, compression_algorithm al) {
    size_t e = compression_encode_buffer(enc, ENC_SZ, buf, n, NULL, al);
    size_t d = 0;
    int match = 0;
    if (e > 0) {
        d = compression_decode_buffer(dec, IN_SZ, enc, e, NULL, E05);
        match = (d == n && memcmp(buf, dec, n) == 0);
    }
    fprintf(stderr, "cell=%s alg=0x%x n=%zu enc=%zu dec=%zu match=%d\n",
            name, (unsigned)al, n, e, d, match);
    return e;
}

int main(void) {
    IN_SZ = 70000;
    ENC_SZ = IN_SZ + 70000;
    in = malloc(IN_SZ); enc = malloc(ENC_SZ); dec = malloc(IN_SZ);
    fprintf(stderr, "enc_scratch_E00=%zu dec_scratch=%zu enc_scratch_E05=%zu\n",
            compression_encode_scratch_buffer_size(E00),
            compression_decode_scratch_buffer_size(E05),
            compression_encode_scratch_buffer_size(E05));

    /* cell 1: small alpha (period-8, forces HUFFMAN lit table) */
    for (size_t i = 0; i < 1000; i++) in[i] = 'A' + (i % 8);
    run_one("alpha8_1k", in, 1000, E00);

    /* cell 2: 255-boundary tails: D=257 (extra=254, 1B) and D=258 (extra=255, 5B) */
    for (size_t i = 0; i < 300; i++) in[i] = 'A' + (i % 8);
    run_one("tail257", in, 257, E00);
    run_one("tail258", in, 258, E00);

    /* cell 3: budget-cut shape: 64KB zeros (D1=16385,D2=32768,tail) */
    memset(in, 0, 65536);
    run_one("zeros64k", in, 65536, E00);

    /* cell 4: mixed text prefix (skewed table, maxlen probe) */
    const char *words = "The quick brown fox jumps over the lazy dog. ";
    size_t wl = strlen(words);
    for (size_t i = 0; i < 16385; i++) in[i] = words[i % wl];
    run_one("mixed16385", in, 16385, E00);

    /* cell 5: AB alphabet (2-symbol table, L=1) */
    for (size_t i = 0; i < 5000; i++) in[i] = 'A' + (i & 1);
    run_one("ab5k", in, 5000, E00);

    /* control: E05 on same mixed input */
    for (size_t i = 0; i < 16385; i++) in[i] = words[i % wl];
    run_one("mixed16385", in, 16385, E05);
    return 0;
}
