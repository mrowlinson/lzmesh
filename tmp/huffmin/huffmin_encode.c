/* huffmin_encode.c — Apple encoder helper (black-box oracle input gen).
 * build: xcrun clang -g -O0 -o huffmin_encode huffmin_encode.c -lcompression
 * usage: ./huffmin_encode <in> <out> [selector_hex]  (default 0xE05)
 */
#include <compression.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: %s <in> <out> [sel]\n", argv[0]); return 2; }
    compression_algorithm sel = COMPRESSION_LZMESH;
    if (argc >= 4) sel = (compression_algorithm)strtoul(argv[3], 0, 0);
    FILE *f = fopen(argv[1], "rb"); if (!f) { perror("fopen in"); return 2; }
    fseek(f,0,SEEK_END); long n = ftell(f); fseek(f,0,SEEK_SET);
    uint8_t *in = malloc(n>0?n:1);
    if (n>0 && fread(in,1,n,f)!=(size_t)n) { perror("fread"); return 2; }
    fclose(f);
    size_t cap = (size_t)n + 1024 + 64;
    if (cap < 64) cap = 64;
    uint8_t *out = malloc(cap);
    size_t e = compression_encode_buffer(out, cap, in, n>0?n:0, NULL, sel);
    if (e == 0) { fprintf(stderr, "encode ret 0 (cap %zu? try bigger)\n", cap); }
    FILE *g = fopen(argv[2], "wb"); if (!g) { perror("fopen out"); return 2; }
    fwrite(out,1,e,g); fclose(g);
    printf("in=%ld sel=0x%x enc=%zu\n", n, (unsigned)sel, e);
    free(in); free(out);
    return 0;
}
