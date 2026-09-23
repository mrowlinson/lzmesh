/* enc.c — own black-box harness for OF-08 hash-size probe.
 * build: xcrun clang -O2 -o enc enc.c -lcompression
 * usage: ./enc <selector_hex> <input_path> <output_path>
 * encodes input with given selector, writes output, verifies decode with 0xE05.
 * prints: IN <n> OUT <m> DEC <k> MATCH <0/1> on stdout.
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static void *read_file(const char *path, size_t *out_n) {
    FILE *f = fopen(path, "rb");
    if (!f) { perror("fopen input"); exit(1); }
    fseek(f, 0, SEEK_END);
    long sz = ftell(f);
    if (sz < 0) sz = 0;
    fseek(f, 0, SEEK_SET);
    size_t n = (size_t)sz;
    uint8_t *buf = (uint8_t*)malloc(n ? n : 1);
    if (!buf) { fprintf(stderr, "malloc fail\n"); exit(1); }
    if (n) {
        size_t r = fread(buf, 1, n, f);
        if (r != n) { fprintf(stderr, "short read %zu vs %zu\n", r, n); exit(1); }
    }
    fclose(f);
    *out_n = n;
    return buf;
}

int main(int argc, char **argv) {
    if (argc != 4) {
        fprintf(stderr, "usage: %s <selector_hex> <input> <output>\n", argv[0]);
        return 2;
    }
    unsigned sel = 0;
    if (sscanf(argv[1], "%x", &sel) != 1) {
        fprintf(stderr, "bad selector %s\n", argv[1]);
        return 2;
    }
    size_t in_n = 0;
    uint8_t *in = (uint8_t*)read_file(argv[2], &in_n);

    size_t enc_cap = in_n + 65536 + 16;
    if (enc_cap < 64) enc_cap = 64;
    uint8_t *enc = (uint8_t*)malloc(enc_cap);
    if (!enc) { fprintf(stderr, "malloc enc fail\n"); return 1; }

    size_t e = compression_encode_buffer(enc, enc_cap, in, in_n, NULL, (compression_algorithm)sel);
    if (e == 0 && in_n != 0) {
        /* encode failed; still report */
        fprintf(stdout, "IN %zu OUT 0 DEC 0 MATCH 0 SEL 0x%x ENCFAIL 1\n", in_n, sel);
        return 1;
    }
    /* empty input: expect 1 byte ff; e may be 1 */
    FILE *out = fopen(argv[3], "wb");
    if (!out) { perror("fopen output"); return 1; }
    if (e) {
        size_t w = fwrite(enc, 1, e, out);
        if (w != e) { fprintf(stderr, "short write\n"); return 1; }
    }
    fclose(out);

    /* decode-verify with canonical 0xE05 */
    size_t dec_cap = in_n ? in_n : 1;
    uint8_t *dec = (uint8_t*)malloc(dec_cap);
    if (!dec) { fprintf(stderr, "malloc dec fail\n"); return 1; }
    size_t d = 0;
    if (e > 0) {
        d = compression_decode_buffer(dec, in_n, enc, e, NULL, (compression_algorithm)0xE05);
    } else {
        d = 0;
    }
    int match = (d == in_n && (in_n == 0 || memcmp(in, dec, in_n) == 0)) ? 1 : 0;
    /* also try decode with same selector for comparison */
    size_t d2 = 0;
    if (e > 0) {
        d2 = compression_decode_buffer(dec, in_n, enc, e, NULL, (compression_algorithm)sel);
    }
    int match2 = (d2 == in_n && (in_n == 0 || memcmp(in, dec, in_n) == 0)) ? 1 : 0;
    fprintf(stdout, "IN %zu OUT %zu DEC_E05 %zu MATCH_E05 %d DEC_SEL %zu MATCH_SEL %d SEL 0x%x\n",
            in_n, e, d, match, d2, match2, sel);
    free(in); free(enc); free(dec);
    return match ? 0 : 3;
}
