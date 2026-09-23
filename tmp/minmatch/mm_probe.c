/* minmatch probe harness — own code, clean-room black-box only.
 * Encodes input file with given selector, writes output file, verifies decode.
 * Usage: ./mm_probe <alg_hex> <in_file> <out_file>
 * Prints: enc_size dec_size roundtrip_ok dec_scratch enc_scratch
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static void *xmalloc(size_t n) {
    void *p = malloc(n ? n : 1);
    if (!p) { fprintf(stderr, "oom\n"); exit(2); }
    return p;
}

int main(int argc, char **argv) {
    if (argc != 4) {
        fprintf(stderr, "usage: %s <alg_hex> <in> <out>\n", argv[0]);
        return 2;
    }
    unsigned alg_u = 0;
    if (sscanf(argv[1], "%x", &alg_u) != 1) { fprintf(stderr, "bad alg\n"); return 2; }
    compression_algorithm alg = (compression_algorithm)alg_u;

    FILE *fin = fopen(argv[2], "rb");
    if (!fin) { perror("fopen in"); return 2; }
    fseek(fin, 0, SEEK_END);
    long in_len = ftell(fin);
    fseek(fin, 0, SEEK_SET);
    uint8_t *in = xmalloc((size_t)in_len);
    if (in_len > 0 && fread(in, 1, (size_t)in_len, fin) != (size_t)in_len) { perror("fread"); return 2; }
    fclose(fin);

    size_t enc_cap = (size_t)in_len + 65536 + 64;
    uint8_t *enc = xmalloc(enc_cap);
    size_t e = compression_encode_buffer(enc, enc_cap, in, (size_t)in_len, NULL, alg);
    /* e==0 could mean error OR empty-output? record as 0 */
    FILE *fout = fopen(argv[3], "wb");
    if (!fout) { perror("fopen out"); return 2; }
    if (e > 0 && fwrite(enc, 1, e, fout) != e) { perror("fwrite"); return 2; }
    fclose(fout);

    size_t dec_cap = (size_t)in_len + 64;
    uint8_t *dec = xmalloc(dec_cap);
    size_t d = 0;
    int ok = 0;
    if (e > 0 || in_len == 0) {
        d = compression_decode_buffer(dec, dec_cap ? dec_cap : 1, enc, e, NULL, alg);
        ok = (d == (size_t)in_len && (in_len == 0 || memcmp(in, dec, (size_t)in_len) == 0));
    }
    size_t ds = compression_decode_scratch_buffer_size(alg);
    size_t es = compression_encode_scratch_buffer_size(alg);
    printf("%zu %zu %d %zu %zu\n", e, d, ok, ds, es);
    free(in); free(enc); free(dec);
    return 0;
}
