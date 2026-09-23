#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
int main(int argc, char **argv) {
    if (argc < 3) return 2;
    FILE *f = fopen(argv[1], "rb");
    if (!f) return 3;
    fseek(f, 0, SEEK_END);
    long n = ftell(f);
    fseek(f, 0, SEEK_SET);
    uint8_t *src = malloc(n > 0 ? (size_t)n : 1);
    if (n > 0 && fread(src, 1, (size_t)n, f) != (size_t)n) return 4;
    fclose(f);
    size_t cap = (size_t)strtoul(argv[2], NULL, 10);
    uint8_t *dst = malloc(cap > 0 ? cap : 1);
    size_t d = compression_decode_buffer(dst, cap, src, (size_t)n, NULL, COMPRESSION_LZMESH);
    if (d == 0) {
        printf("dec=0 fnv=--------\n");
        return 0;
    }
    uint32_t h = 0x811c9dc5u;
    for (size_t i = 0; i < d; i++) {
        h ^= dst[i];
        h *= 0x01000193u;
    }
    printf("dec=%zu fnv=%08x\n", d, h);
    return 0;
}
