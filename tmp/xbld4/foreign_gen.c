/* foreign_gen.c — encode stdin with a foreign codec. Usage: foreign_gen <alghex> */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
int main(int argc, char **argv) {
    unsigned alg = 0;
    if (argc < 2 || sscanf(argv[1], "%x", &alg) != 1) return 2;
    size_t cap = 1 << 16, len = 0;
    uint8_t *b = malloc(cap);
    size_t r;
    while ((r = fread(b + len, 1, cap - len, stdin)) > 0) {
        len += r;
        if (len == cap) { cap *= 2; b = realloc(b, cap); }
    }
    uint8_t *dst = malloc(len + 1024);
    size_t o = compression_encode_buffer(dst, len + 1024, b, len, NULL, (compression_algorithm)alg);
    fprintf(stderr, "foreign alg=0x%x in=%zu ret=%zu\n", alg, len, o);
    if (o > 0) fwrite(dst, 1, o, stdout);
    return 0;
}
