/* dcprobe2.c — own black-box harness for decompcov2 (clean-room).
 * build: xcrun clang -g -O0 -o dcprobe2 dcprobe2.c -lcompression
 * modes: enc <level 0|1|5|9> <infile> <outfile> | dec <infile> <outfile> <cap>
 *        | sizes | <raw bytes on stdin...> (see cells)
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static uint8_t *slurp(const char *p, size_t *n) {
    FILE *f = fopen(p, "rb");
    if (!f) { perror(p); exit(1); }
    fseek(f, 0, SEEK_END); long s = ftell(f); fseek(f, 0, SEEK_SET);
    uint8_t *b = malloc(s ? s : 1); *n = s;
    if (s && fread(b, 1, s, f) != (size_t)s) { perror("read"); exit(1); }
    fclose(f); return b;
}
int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: enc|dec|sizes\n"); return 2; }
    if (!strcmp(argv[1], "sizes")) {
        printf("dec_scratch=%zu enc_scratch=%zu\n",
            compression_decode_scratch_buffer_size(COMPRESSION_LZMESH),
            compression_encode_scratch_buffer_size(COMPRESSION_LZMESH));
        return 0;
    }
    if (!strcmp(argv[1], "enc") && argc == 5) {
        size_t n; uint8_t *in = slurp(argv[3], &n);
        size_t cap = n + 65546 + 16;
        uint8_t *out = malloc(cap);
        compression_algorithm a = (compression_algorithm)(0xE00 + atoi(argv[2]));
        size_t e = compression_encode_buffer(out, cap, in, n, NULL, a);
        printf("enc=%zu\n", e);
        if (e) { FILE *f = fopen(argv[4], "wb"); fwrite(out, 1, e, f); fclose(f); }
        return 0;
    }
    if (!strcmp(argv[1], "dec") && argc == 5) {
        size_t n; uint8_t *in = slurp(argv[2], &n);
        size_t cap = (size_t)atoll(argv[4]);
        uint8_t *out = malloc(cap ? cap : 1);
        memset(out, 0xCC, cap);
        size_t d = compression_decode_buffer(out, cap, in, n, NULL, COMPRESSION_LZMESH);
        printf("dec=%zu\n", d);
        if (d) { FILE *f = fopen(argv[3], "wb"); fwrite(out, 1, d > cap ? cap : d, f); fclose(f); }
        return 0;
    }
    fprintf(stderr, "bad args\n"); return 2;
}
