/* mesh_probe.c — own harness, live host codec 0xE05.
 * build: xcrun clang -g -O0 -o mesh_probe mesh_probe.c -lcompression
 * usage: mesh_probe <infile> <outfile> [selector-hex]
 * prints: in_len enc_len dec_len roundtrip_ok dec_scratch enc_scratch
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
    if (argc < 3) { fprintf(stderr, "usage: %s in out [selhex]\n", argv[0]); return 2; }
    compression_algorithm sel = COMPRESSION_LZMESH;
    if (argc >= 4) sel = (compression_algorithm)strtoul(argv[3], NULL, 16);

    FILE *f = fopen(argv[1], "rb");
    if (!f) { perror("fopen in"); return 2; }
    fseek(f, 0, SEEK_END); long n = ftell(f); fseek(f, 0, SEEK_SET);
    uint8_t *in = malloc(n ? n : 1);
    if (n && fread(in, 1, n, f) != (size_t)n) { perror("fread"); return 2; }
    fclose(f);

    size_t ecap = (size_t)n + 1024;
    uint8_t *enc = malloc(ecap ? ecap : 1);
    size_t e = compression_encode_buffer(enc, ecap, in, n, NULL, sel);

    size_t d = 0; int ok = -1;
    uint8_t *dec = malloc(n ? n : 1);
    if (e > 0) {
        d = compression_decode_buffer(dec, n ? n : 1, enc, e, NULL, COMPRESSION_LZMESH);
        ok = (d == (size_t)n && (n == 0 || memcmp(in, dec, n) == 0));
    }
    FILE *g = fopen(argv[2], "wb");
    if (!g) { perror("fopen out"); return 2; }
    if (e && fwrite(enc, 1, e, g) != e) { perror("fwrite"); return 2; }
    fclose(g);

    printf("in=%ld enc=%zu dec=%zu ok=%d dec_scratch=%zu enc_scratch=%zu sel=0x%x\n",
           n, e, d, ok,
           compression_decode_scratch_buffer_size(COMPRESSION_LZMESH),
           compression_encode_scratch_buffer_size(COMPRESSION_LZMESH),
           (unsigned)sel);
    return 0;
}
