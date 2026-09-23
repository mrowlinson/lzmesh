/* sw2_dec.c — decode crafted file. usage: sw2_dec <enc_in> <decap> [dylib] [selector] */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <dlfcn.h>
typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);
int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: %s <enc_in> <decap> [dylib] [algo]\n", argv[0]); return 2; }
    const char *pin = argv[1];
    size_t decap = (size_t)strtoull(argv[2], 0, 0);
    const char *dylib = argc > 3 ? argv[3] : "/usr/lib/libcompression.dylib";
    int algo = argc > 4 ? (int)strtol(argv[4], 0, 0) : 0xE05;
    FILE *f = fopen(pin, "rb");
    if (!f) { printf("READ-FAIL\n"); return 6; }
    fseek(f, 0, SEEK_END); long elen = ftell(f); fseek(f, 0, SEEK_SET);
    uint8_t *eb = malloc(elen > 0 ? elen : 1);
    if (!eb) { printf("HOST-LIMIT malloc-eb\n"); fclose(f); return 10; }
    size_t r = fread(eb, 1, elen, f); fclose(f);
    if ((long)r != elen) { printf("READ-SHORT\n"); free(eb); return 6; }
    uint8_t *dec = malloc(decap > 0 ? decap : 1);
    if (!dec) { printf("HOST-LIMIT malloc-dec %zu\n", decap); free(eb); return 10; }
    void *h = dlopen(dylib, RTLD_NOW);
    if (!h) { printf("DLOPEN-FAIL\n"); free(eb); free(dec); return 3; }
    dec_fn fdec = (dec_fn)dlsym(h, "compression_decode_buffer");
    if (!fdec) { printf("SYM-FAIL\n"); free(eb); free(dec); return 3; }
    size_t dd = fdec(dec, decap, eb, elen, NULL, algo);
    printf("elen=%ld decap=%zu dec=%zu\n", elen, decap, dd);
    if (dd > 0 && dd <= 64) {
        printf("bytes:");
        for (size_t i = 0; i < dd; i++) printf(" %02x", dec[i]);
        printf("\n");
    }
    free(eb); free(dec);
    return 0;
}
