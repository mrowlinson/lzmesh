#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
int main(int argc, char **argv) {
    if (argc != 5 && argc != 6) {
        fprintf(stderr, "usage: %s <enc> <poison-hex> <pre-out> <post-out> [dec-out]\n", argv[0]);
        return 2;
    }
    const char *encpath = argv[1];
    unsigned poison = (unsigned)strtoul(argv[2], NULL, 0) & 0xFF;
    const char *prepath = argv[3], *postpath = argv[4];
    const char *decpath = argc == 6 ? argv[5] : NULL;
    FILE *f = fopen(encpath, "rb");
    if (!f) { perror("open enc"); return 1; }
    fseek(f, 0, SEEK_END); long en = ftell(f); fseek(f, 0, SEEK_SET);
    uint8_t *enc = malloc(en > 0 ? en : 1);
    if (en > 0 && fread(enc, 1, en, f) != (size_t)en) { perror("read"); return 1; }
    fclose(f);
    size_t scsz = compression_decode_scratch_buffer_size(COMPRESSION_LZMESH);
    uint8_t *scratch = malloc(scsz);
    memset(scratch, poison, scsz);
    FILE *p = fopen(prepath, "wb");
    if (!p) { perror("open pre"); return 1; }
    if (fwrite(scratch, 1, scsz, p) != scsz) { perror("write pre"); return 1; }
    fclose(p);
    size_t dec_cap = 4 * 1024 * 1024;
    uint8_t *dec = malloc(dec_cap);
    memset(dec, 0xCC, dec_cap);
    size_t d = compression_decode_buffer(dec, dec_cap, enc, en, scratch, COMPRESSION_LZMESH);
    fprintf(stderr, "enc=%ld dec_ret=%zu poison=0x%02x scratch=%zu\n", en, d, poison, scsz);
    FILE *q = fopen(postpath, "wb");
    if (!q) { perror("open post"); return 1; }
    if (fwrite(scratch, 1, scsz, q) != scsz) { perror("write post"); return 1; }
    fclose(q);
    if (decpath) {
        FILE *o = fopen(decpath, "wb");
        if (!o) { perror("open dec"); return 1; }
        if (d > 0 && fwrite(dec, 1, d, o) != d) { perror("write dec"); return 1; }
        fclose(o);
    }
    return 0;
}
