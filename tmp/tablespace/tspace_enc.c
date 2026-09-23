#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
int main(int argc, char **argv) {
    if (argc != 4) { fprintf(stderr, "usage: %s <in> <out> <selector-hex>\n", argv[0]); return 2; }
    const char *inpath = argv[1], *outpath = argv[2];
    unsigned sel = (unsigned)strtoul(argv[3], NULL, 0);
    FILE *f = fopen(inpath, "rb");
    if (!f) { perror("open in"); return 1; }
    fseek(f, 0, SEEK_END); long n = ftell(f); fseek(f, 0, SEEK_SET);
    uint8_t *in = malloc(n > 0 ? n : 1);
    if (n > 0 && fread(in, 1, n, f) != (size_t)n) { perror("read"); return 1; }
    fclose(f);
    size_t enc_cap = (size_t)n + 1024 + 128;
    if (enc_cap < 1024) enc_cap = 1024;
    uint8_t *enc = malloc(enc_cap);
    size_t e = compression_encode_buffer(enc, enc_cap, in, n, NULL, (compression_algorithm)sel);
    fprintf(stderr, "in=%ld enc=%zu sel=0x%x dec_scratch=%zu enc_scratch=%zu\n",
        n, e,
        sel,
        compression_decode_scratch_buffer_size((compression_algorithm)sel),
        compression_encode_scratch_buffer_size((compression_algorithm)sel));
    if (e == 0) { fprintf(stderr, "encode returned 0\n"); return 3; }
    FILE *o = fopen(outpath, "wb");
    if (!o) { perror("open out"); return 1; }
    if (fwrite(enc, 1, e, o) != e) { perror("write"); return 1; }
    fclose(o);
    return 0;
}
