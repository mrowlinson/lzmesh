/* gapf4l9_probe.c — own dlopen harness, Apple libcompression only.
 * build: cc -O2 -o gapf4l9_probe gapf4l9_probe.c -ldl
 * usage: ./gapf4l9_probe <in.bin> <out.lz> <level:5|9> [dec.bin]
 * encodes via dlopen /usr/lib/libcompression.dylib, NULL scratch.
 * prints: enc=<n> dec=<m> mok=<0/1> walk=<summary> (walk done in python; here enc/dec only)
 * clean-room: own code, Apple TEXT only, no third-party reads.
 */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef int compression_algorithm;
typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm);
typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm);

static uint8_t *readfile(const char *p, size_t *n) {
    FILE *f = fopen(p, "rb");
    if (!f) { perror("fopen in"); exit(2); }
    fseek(f, 0, SEEK_END); long s = ftell(f); fseek(f, 0, SEEK_SET);
    if (s < 0) s = 0;
    uint8_t *b = (uint8_t*)malloc((size_t)s > 0 ? (size_t)s : 1);
    if (s > 0 && fread(b, 1, (size_t)s, f) != (size_t)s) { perror("fread"); exit(2); }
    fclose(f); *n = (size_t)s; return b;
}
static void writefile(const char *p, const uint8_t *b, size_t n) {
    FILE *f = fopen(p, "wb");
    if (!f) { perror("fopen out"); exit(2); }
    if (n > 0 && fwrite(b, 1, n, f) != n) { perror("fwrite"); exit(2); }
    fclose(f);
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: %s <in> <out.lz> <5|9> [dec]\n", argv[0]); return 2; }
    int level = atoi(argv[3]);
    compression_algorithm algo = (level == 9) ? (compression_algorithm)0xE09 : (compression_algorithm)0xE05;

    size_t in_n = 0;
    uint8_t *in = readfile(argv[1], &in_n);

    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen fail: %s\n", dlerror()); return 3; }
    enc_fn enc = (enc_fn)dlsym(h, "compression_encode_buffer");
    dec_fn dec = (dec_fn)dlsym(h, "compression_decode_buffer");
    if (!enc || !dec) { fprintf(stderr, "dlsym fail\n"); return 3; }

    size_t enc_cap = in_n + 1024 + 64;
    uint8_t *encb = (uint8_t*)malloc(enc_cap);
    size_t e = enc(encb, enc_cap, in, in_n, NULL, algo);
    if (e == 0) { printf("enc=0 dec=0 mok=0 level=%d algo=0x%x in_n=%zu\n", level, algo, in_n); return 0; }
    writefile(argv[2], encb, e);

    size_t dec_cap = in_n > 0 ? in_n : 1;
    uint8_t *decb = (uint8_t*)malloc(dec_cap);
    size_t d = 0;
    if (in_n > 0) d = dec(decb, dec_cap, encb, e, NULL, algo);
    int mok = (d == in_n) && (in_n == 0 || memcmp(in, decb, in_n) == 0);
    if (argc >= 5) writefile(argv[4], decb, d);

    printf("enc=%zu dec=%zu mok=%d level=%d algo=0x%x in_n=%zu\n", e, d, mok, level, algo, in_n);
    free(in); free(encb); free(decb);
    return 0;
}
