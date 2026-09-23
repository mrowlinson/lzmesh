/* chainedgeC harness: decode one file with Apple LZMESH, print ret. */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
int main(int argc, char **argv) {
    if (argc != 4) { fprintf(stderr, "usage: %s in.bin out.bin dstcap\n", argv[0]); return 2; }
    FILE *f = fopen(argv[1], "rb");
    if (!f) { perror("open in"); return 2; }
    fseek(f, 0, SEEK_END); long slen = ftell(f); fseek(f, 0, SEEK_SET);
    uint8_t *src = malloc(slen ? slen : 1);
    if (slen && fread(src, 1, slen, f) != (size_t)slen) { perror("read"); return 2; }
    fclose(f);
    size_t cap = (size_t)strtoul(argv[3], NULL, 10);
    uint8_t *dst = malloc(cap ? cap : 1);
    memset(dst, 0xAA, cap ? cap : 1);
    size_t ret = compression_decode_buffer(dst, cap, src, (size_t)slen, NULL, COMPRESSION_LZMESH);
    FILE *o = fopen(argv[2], "wb");
    if (!o) { perror("open out"); return 2; }
    if (ret && ret <= cap) fwrite(dst, 1, ret, o);
    fclose(o);
    printf("ret=%zu srclen=%ld dstcap=%zu\n", ret, slen, cap);
    free(src); free(dst);
    return 0;
}
