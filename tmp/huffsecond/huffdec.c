/* huffsecond harness: Apple decoder/encoder black-box via dlopen or linked.
 * build: xcrun clang -g -O0 -o huffdec huffdec.c -lcompression -ldl
 * usage:
 *   ./huffdec --decode IN OUT [--dylib PATH] [--alg 0xE05]
 *   ./huffdec --encode IN OUT [--dylib PATH] [--alg 0xE05] [--level unused]
 * prints single line to stdout: ACCEPT <n> | REJECT 0
 * details to stderr. exit 0 always unless harness error (exit 2).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <dlfcn.h>

typedef int compression_algorithm;
typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm);
typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm);

static uint8_t* read_file(const char* p, size_t* out_n) {
    FILE* f = fopen(p, "rb");
    if (!f) return NULL;
    fseek(f, 0, SEEK_END);
    long n = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (n < 0) n = 0;
    uint8_t* b = (uint8_t*)malloc((size_t)n ? (size_t)n : 1);
    if (!b) { fclose(f); return NULL; }
    size_t r = n ? fread(b, 1, (size_t)n, f) : 0;
    fclose(f);
    *out_n = r;
    return b;
}
static int write_file(const char* p, uint8_t* b, size_t n) {
    FILE* f = fopen(p, "wb");
    if (!f) return -1;
    if (n) { if (fwrite(b, 1, n, f) != n) { fclose(f); return -1; } }
    fclose(f);
    return 0;
}

int main(int argc, char** argv) {
    if (argc < 4) {
        fprintf(stderr, "usage: %s --decode|--encode IN OUT [--dylib PATH] [--alg HEX]\n", argv[0]);
        return 2;
    }
    int is_dec = !strcmp(argv[1], "--decode");
    int is_enc = !strcmp(argv[1], "--encode");
    if (!is_dec && !is_enc) { fprintf(stderr, "need --decode or --encode\n"); return 2; }
    const char* in_p = argv[2];
    const char* out_p = argv[3];
    const char* dylib = NULL;
    long alg = 0xE05;
    for (int i = 4; i < argc; i++) {
        if (!strcmp(argv[i], "--dylib") && i+1 < argc) dylib = argv[++i];
        else if (!strcmp(argv[i], "--alg") && i+1 < argc) alg = strtol(argv[++i], NULL, 0);
    }
    enc_fn enc = NULL;
    dec_fn dec = NULL;
    void* h = NULL;
    if (dylib) {
        h = dlopen(dylib, RTLD_NOW);
        if (!h) { fprintf(stderr, "dlopen fail %s: %s\n", dylib, dlerror()); return 2; }
        enc = (enc_fn)dlsym(h, "compression_encode_buffer");
        dec = (dec_fn)dlsym(h, "compression_decode_buffer");
        if (!enc || !dec) { fprintf(stderr, "dlsym fail: %s\n", dlerror()); return 2; }
        fprintf(stderr, "dylib=%s enc=%p dec=%p alg=0x%lx\n", dylib, (void*)enc, (void*)dec, alg);
    } else {
        /* linked fallback via dlopen self */
        h = dlopen(NULL, RTLD_NOW);
        enc = (enc_fn)dlsym(h, "compression_encode_buffer");
        dec = (dec_fn)dlsym(h, "compression_decode_buffer");
        if (!enc || !dec) { fprintf(stderr, "dlsym self fail: %s\n", dlerror()); return 2; }
        fprintf(stderr, "dylib=(linked) enc=%p dec=%p alg=0x%lx\n", (void*)enc, (void*)dec, alg);
    }
    size_t in_n = 0;
    uint8_t* in = read_file(in_p, &in_n);
    if (!in) { fprintf(stderr, "read fail %s\n", in_p); return 2; }
    if (is_enc) {
        size_t cap = in_n + 65536 + 16;
        if (cap < 1024) cap = 1024;
        uint8_t* out = (uint8_t*)malloc(cap);
        size_t e = enc(out, cap, in, in_n, NULL, (compression_algorithm)alg);
        fprintf(stderr, "encode in=%zu cap=%zu out=%zu\n", in_n, cap, e);
        if (e == 0) {
            printf("REJECT 0\n"); fflush(stdout);
            /* still write empty for uniformity? no */
            free(out); free(in);
            return 0;
        }
        if (write_file(out_p, out, e)) { fprintf(stderr, "write fail %s\n", out_p); return 2; }
        printf("ACCEPT %zu\n", e); fflush(stdout);
        free(out); free(in);
        return 0;
    } else {
        /* decode: large dst to avoid truncation signal */
        size_t cap = 64u*1024u*1024u;
        uint8_t* out = (uint8_t*)malloc(cap);
        if (!out) { fprintf(stderr, "oom\n"); return 2; }
        size_t d = dec(out, cap, in, in_n, NULL, (compression_algorithm)alg);
        fprintf(stderr, "decode in=%zu cap=%zu out=%zu\n", in_n, cap, d);
        if (d == 0) {
            /* could be empty-stream success (src == FF) vs error; caller disambiguates */
            printf("REJECT 0\n"); fflush(stdout);
            free(out); free(in);
            return 0;
        }
        if (d == cap) {
            fprintf(stderr, "warn: dst saturated, truncated?\n");
        }
        if (write_file(out_p, out, d)) { fprintf(stderr, "write fail %s\n", out_p); return 2; }
        printf("ACCEPT %zu\n", d); fflush(stdout);
        free(out); free(in);
        return 0;
    }
}
