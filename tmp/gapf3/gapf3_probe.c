// gapf3_probe.c — own dlopen harness, Apple libcompression only.
// build: xcrun clang -g -O0 -o gapf3_probe gapf3_probe.c
// No third-party source. Oracle = host dyld cache libcompression.
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef int compression_algorithm;
typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm);
typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm);
typedef size_t (*sz_fn)(compression_algorithm);

static enc_fn p_enc; static dec_fn p_dec; static sz_fn p_encsz, p_decsz;

static uint8_t *readfile(const char *p, size_t *n) {
    FILE *f = fopen(p, "rb");
    if (!f) { fprintf(stderr, "open-fail %s\n", p); exit(2); }
    fseek(f, 0, SEEK_END); long L = ftell(f); fseek(f, 0, SEEK_SET);
    uint8_t *b = malloc(L ? L : 1);
    if (L && fread(b, 1, L, f) != (size_t)L) exit(2);
    fclose(f); *n = L; return b;
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: enc|sizes|scan|state ...\n"); return 2; }
    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) h = dlopen("libcompression.dylib", RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen-fail %s\n", dlerror()); return 3; }
    p_enc = (enc_fn)dlsym(h, "compression_encode_buffer");
    p_dec = (dec_fn)dlsym(h, "compression_decode_buffer");
    p_encsz = (sz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
    p_decsz = (sz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
    if (!p_enc || !p_dec || !p_encsz || !p_decsz) { fprintf(stderr, "dlsym-fail\n"); return 3; }

    if (!strcmp(argv[1], "sizes") && argc == 3) {
        compression_algorithm a = (compression_algorithm)strtoul(argv[2], 0, 0);
        printf("algo=0x%x enc_scratch=%zu dec_scratch=%zu\n", a, p_encsz(a), p_decsz(a));
        return 0;
    }
    if ((!strcmp(argv[1], "enc") && argc == 5) || (!strcmp(argv[1], "state") && argc == 5) || (!strcmp(argv[1], "es") && argc == 5)) {
        compression_algorithm a = (compression_algorithm)strtoul(argv[2], 0, 0);
        size_t nl; uint8_t *in = readfile(argv[3], &nl);
        size_t cap = nl + 65536 + 64;
        uint8_t *enc = malloc(cap), *dec = malloc(nl ? nl : 1);
        int want_state = !strcmp(argv[1], "state");
        void *es = NULL; size_t esz = 0;
        uint64_t pre30 = 0, prec0 = 0;
        if (want_state) {
            esz = p_encsz(a); es = malloc(esz ? esz : 1); memset(es, 0, esz);
            if (esz >= 0x38) pre30 = *(uint64_t*)((uint8_t*)es + 0x30);
            if (esz >= 0xC8) prec0 = *(uint64_t*)((uint8_t*)es + 0xC0);
        }
        size_t e = p_enc(enc, cap, in, nl, es, a);
        uint64_t post30 = 0, postc0 = 0;
        if (want_state && esz >= 0x38) post30 = *(uint64_t*)((uint8_t*)es + 0x30);
        if (want_state && esz >= 0xC8) postc0 = *(uint64_t*)((uint8_t*)es + 0xC0);
        size_t d = 0; int mok = 0;
        if (e > 0 && e <= cap) {
            void *ds2 = NULL;
            size_t dsz = 0;
            if (!strcmp(argv[1], "es")) {
                dsz = p_decsz(a); ds2 = malloc(dsz ? dsz : 1); memset(ds2, 0, dsz);
                fprintf(stderr, "decscratch=%p\n", ds2);
            }
            d = p_dec(dec, nl, enc, e, ds2, a);
            mok = (d == nl && (nl == 0 || !memcmp(in, dec, nl))) ? 1 : 0;
            FILE *f = fopen(argv[4], "wb");
            if (f) { fwrite(enc, 1, e, f); fclose(f); }
        }
        printf("in=%zu enc=%zu dec=%zu mok=%d\n", nl, e, d, mok);
        if (want_state)
            printf("esz=%zu pre30=%llx prec0=%llx post30=%llx postc0=%llx\n",
                esz, (unsigned long long)pre30, (unsigned long long)prec0,
                (unsigned long long)post30, (unsigned long long)postc0);
        return 0;
    }
    if (!strcmp(argv[1], "scan") && argc == 5) {
        unsigned lo = strtoul(argv[2], 0, 0), hi = strtoul(argv[3], 0, 0);
        size_t nl; uint8_t *in = readfile(argv[4], &nl);
        size_t cap = nl + 65536 + 64;
        uint8_t *enc = malloc(cap), *dec = malloc(nl ? nl : 1);
        for (unsigned a = lo; a <= hi; a++) {
            size_t e = p_enc(enc, cap, in, nl, NULL, (compression_algorithm)a);
            size_t d = 0; int mok = 0;
            if (e > 0 && e <= cap) {
                d = p_dec(dec, nl, enc, e, NULL, (compression_algorithm)a);
                mok = (d == nl && (nl == 0 || !memcmp(in, dec, nl))) ? 1 : 0;
            }
            printf("algo=0x%x enc=%zu dec=%zu mok=%d\n", a, e, d, mok);
        }
        return 0;
    }
    fprintf(stderr, "bad-args\n");
    return 2;
}
