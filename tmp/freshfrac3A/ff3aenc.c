/* ff3aenc: black-box Apple encoder probe. dlopen TARGET_DYLIB, enc+verify.
 * usage: ff3aenc <input> [dylib] [selector-hex] [encout]
 * out: enc=<n> dec=<m> match=<0/1> enc_cap=<c>
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <dlfcn.h>
#include <stdint.h>

typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);
typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: ff3aenc <input> [dylib] [sel]\n"); return 2; }
    const char *dylib = argc >= 3 ? argv[2] : "/usr/lib/libcompression.dylib";
    int sel = argc >= 4 ? (int)strtol(argv[3], 0, 0) : 0xE05;
    FILE *f = fopen(argv[1], "rb");
    if (!f) { perror("fopen"); return 2; }
    fseek(f, 0, SEEK_END); long n = ftell(f); fseek(f, 0, SEEK_SET);
    if (n < 0) { perror("ftell"); return 2; }
    uint8_t *in = malloc(n ? n : 1);
    if (n && fread(in, 1, n, f) != (size_t)n) { perror("fread"); return 2; }
    fclose(f);
    void *h = dlopen(dylib, RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen fail: %s\n", dlerror()); return 2; }
    enc_fn enc = (enc_fn)dlsym(h, "compression_encode_buffer");
    dec_fn dec = (dec_fn)dlsym(h, "compression_decode_buffer");
    if (!enc || !dec) { fprintf(stderr, "dlsym fail\n"); return 2; }
    size_t enc_cap = (size_t)n + 4096;
    uint8_t *encb = malloc(enc_cap ? enc_cap : 1);
    size_t e = enc(encb, enc_cap, in, n, NULL, sel);
    size_t d = 0; int match = 0;
    if (e > 0 && e < enc_cap) {
        uint8_t *decb = malloc(n ? n : 1);
        d = dec(decb, n, encb, e, NULL, sel);
        match = (d == (size_t)n && (n == 0 || memcmp(in, decb, n) == 0)) ? 1 : 0;
        free(decb);
    }
    if (argc >= 5 && e > 0) {
        FILE *g = fopen(argv[4], "wb");
        if (g) { fwrite(encb, 1, e, g); fclose(g); }
    }
    printf("enc=%zu dec=%zu match=%d enc_cap=%zu in=%ld sel=0x%x dylib=%s\n",
        e, d, match, enc_cap, n, sel, dylib);
    free(in); free(encb);
    return 0;
}
