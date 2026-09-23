#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <dlfcn.h>
#include <stdint.h>
typedef int compression_algorithm;
typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm);
typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm);
static uint8_t* readall(const char* p, size_t* n) {
    FILE* f = fopen(p, "rb");
    if (!f) { perror(p); exit(1); }
    fseek(f, 0, SEEK_END); long s = ftell(f); fseek(f, 0, SEEK_SET);
    uint8_t* b = malloc(s ? s : 1);
    if (s && fread(b, 1, s, f) != (size_t)s) { perror("read"); exit(1); }
    fclose(f); *n = s; return b;
}
int main(int argc, char** argv) {
    if (argc != 5) { fprintf(stderr, "usage: %s <dylib|ENV> <alghex> <in> <out>\n", argv[0]); return 2; }
    const char* dyp = argv[1];
    if (!strcmp(dyp, "ENV")) {
        dyp = getenv("TARGET_DYLIB");
        if (!dyp || !*dyp) dyp = "/usr/lib/libcompression.dylib";
    }
    void* h = dlopen(dyp, RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen %s: %s\n", dyp, dlerror()); return 1; }
    enc_fn enc = (enc_fn)dlsym(h, "compression_encode_buffer");
    dec_fn dec = (dec_fn)dlsym(h, "compression_decode_buffer");
    if (!enc || !dec) { fprintf(stderr, "dlsym fail: %s\n", dlerror()); return 1; }
    unsigned alg = 0;
    sscanf(argv[2], "%x", &alg);
    size_t sn = 0; uint8_t* src = readall(argv[3], &sn);
    size_t cap = sn + 65536 + 16;
    uint8_t* dst = malloc(cap);
    size_t e = enc(dst, cap, src, sn, NULL, (compression_algorithm)alg);
    if (!e) { printf("enc=0 FAIL alg=%x dylib=%s\n", alg, dyp); return 3; }
    FILE* f = fopen(argv[4], "wb");
    if (!f) { perror(argv[4]); return 1; }
    fwrite(dst, 1, e, f); fclose(f);
    uint8_t* back = malloc(sn ? sn : 1);
    size_t d = dec(back, sn, dst, e, NULL, (compression_algorithm)alg);
    int match = (d == sn && (sn == 0 || !memcmp(src, back, sn)));
    printf("enc=%zu dec=%zu match=%d alg=%x dylib=%s in=%s out=%s\n", e, d, match, alg, dyp, argv[3], argv[4]);
    return match ? 0 : 4;
}
