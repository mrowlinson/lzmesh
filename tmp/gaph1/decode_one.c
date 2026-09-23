#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: %s cell.bin\n", argv[0]); return 2; }
    FILE *f = fopen(argv[1], "rb");
    if (!f) { perror("fopen"); return 2; }
    fseek(f, 0, SEEK_END); long n = ftell(f); fseek(f, 0, SEEK_SET);
    uint8_t *src = malloc(n); fread(src, 1, n, f); fclose(f);
    size_t cap = 32*1024*1024;
    uint8_t *dst = calloc(1, cap);
    size_t r = compression_decode_buffer(dst, cap, src, n, NULL, COMPRESSION_LZMESH);
    fprintf(stderr, "ret=%zu src=%ld dstcap=%zu\n", r, n, cap);
    if (r && r < 256) { fprintf(stderr, "dst: "); for (size_t i=0;i<r;i++) fprintf(stderr, "%02x", dst[i]); fprintf(stderr, "\n"); }
    return 0;
}
