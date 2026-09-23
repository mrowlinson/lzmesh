/* mesh_enc.c — own black-box probe harness (clean-room RE track).
 * build: xcrun clang -g -O2 -o mesh_enc mesh_enc.c -lcompression
 * usage: ./mesh_enc <algo_hex> <infile> <outfile>
 * prints: in_len enc_len dec_len roundtrip_ok enc_scratch dec_scratch
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(int argc, char **argv) {
    if (argc != 4) { fprintf(stderr, "usage: %s <algo_hex> <in> <out>\n", argv[0]); return 2; }
    unsigned algo = 0;
    if (sscanf(argv[1], "%x", &algo) != 1) { fprintf(stderr, "bad algo\n"); return 2; }
    FILE *f = fopen(argv[2], "rb");
    if (!f) { perror("fopen in"); return 1; }
    fseek(f, 0, SEEK_END); long in_len = ftell(f); fseek(f, 0, SEEK_SET);
    uint8_t *in = malloc(in_len ? in_len : 1);
    if (in_len && fread(in, 1, in_len, f) != (size_t)in_len) { perror("fread"); return 1; }
    fclose(f);
    size_t enc_cap = (size_t)in_len + 1024 + 64;
    if (enc_cap < 1024) enc_cap = 1024;
    uint8_t *enc = malloc(enc_cap);
    size_t e = compression_encode_buffer(enc, enc_cap, in, in_len, NULL, (compression_algorithm)algo);
    size_t enc_scratch = compression_encode_scratch_buffer_size((compression_algorithm)algo);
    size_t dec_scratch = compression_decode_scratch_buffer_size((compression_algorithm)algo);
    size_t d = 0;
    int ok = 0;
    if (e > 0) {
        uint8_t *dec = malloc(in_len ? in_len : 1);
        d = compression_decode_buffer(dec, in_len ? in_len : 1, enc, e, NULL, (compression_algorithm)algo);
        ok = (d == (size_t)in_len) && (in_len == 0 || memcmp(in, dec, in_len) == 0);
        free(dec);
        FILE *o = fopen(argv[3], "wb");
        if (!o) { perror("fopen out"); return 1; }
        if (e && fwrite(enc, 1, e, o) != e) { perror("fwrite"); return 1; }
        fclose(o);
    }
    printf("in=%ld enc=%zu dec=%zu ok=%d enc_scratch=%zu dec_scratch=%zu\n",
           in_len, e, d, ok, enc_scratch, dec_scratch);
    free(in); free(enc);
    return 0;
}
