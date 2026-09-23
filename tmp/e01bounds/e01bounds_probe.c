/* e01bounds_probe.c — own dlopen harness, Apple libcompression only.
 * build: xcrun clang -g -O0 -o e01bounds_probe e01bounds_probe.c -ldl
 * usage:
 *   ./e01bounds_probe --scratch
 *   ./e01bounds_probe <infile> <enc_selector_hex> <outfile> [dec_selector_hex]
 * prints: in=N enc=X dec=Y match=0/1 enc_selector dec_selector
 * decodes with dec_selector (default 0xE05) into buffer sized in+64, checks byte-exact.
 * exit 0 always unless IO/dlopen fail (encode ret 0 still prints, exit 0).
 * no other libs. reads only args-named files. writes only outfile.
 */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef int compression_algorithm;
typedef void *compression_stream;

static size_t (*p_enc)(uint8_t *, size_t, const uint8_t *, size_t, void *, compression_algorithm);
static size_t (*p_dec)(uint8_t *, size_t, const uint8_t *, size_t, void *, compression_algorithm);
static size_t (*p_enc_scratch)(compression_algorithm);
static size_t (*p_dec_scratch)(compression_algorithm);

static int load_syms(void) {
    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen fail %s\n", dlerror()); return 1; }
    p_enc = dlsym(h, "compression_encode_buffer");
    p_dec = dlsym(h, "compression_decode_buffer");
    p_enc_scratch = dlsym(h, "compression_encode_scratch_buffer_size");
    p_dec_scratch = dlsym(h, "compression_decode_scratch_buffer_size");
    if (!p_enc || !p_dec || !p_enc_scratch || !p_dec_scratch) {
        fprintf(stderr, "dlsym fail\n"); return 1;
    }
    return 0;
}

static uint8_t *read_file(const char *path, size_t *out_n) {
    FILE *f = fopen(path, "rb");
    if (!f) { perror("fopen in"); return NULL; }
    fseek(f, 0, SEEK_END);
    long n = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (n < 0) n = 0;
    uint8_t *b = (uint8_t *)malloc((size_t)n + 1);
    if (!b) { fclose(f); return NULL; }
    size_t r = n ? fread(b, 1, (size_t)n, f) : 0;
    fclose(f);
    *out_n = r;
    return b;
}

int main(int argc, char **argv) {
    if (load_syms()) return 2;
    if (argc == 2 && strcmp(argv[1], "--scratch") == 0) {
        int sels[] = {0xE00, 0xE01, 0xE05, 0xE09};
        for (int i = 0; i < 4; i++) {
            printf("sel=0x%X enc_scratch=%zu dec_scratch=%zu\n",
                sels[i], p_enc_scratch(sels[i]), p_dec_scratch(sels[i]));
        }
        return 0;
    }
    if (argc < 4) {
        fprintf(stderr, "usage: %s <in> <enc_hex> <out> [dec_hex]\n", argv[0]);
        return 2;
    }
    const char *inpath = argv[1];
    unsigned enc_sel = (unsigned)strtoul(argv[2], NULL, 0);
    const char *outpath = argv[3];
    unsigned dec_sel = (argc >= 5) ? (unsigned)strtoul(argv[4], NULL, 0) : 0xE05;

    size_t n = 0;
    uint8_t *in = read_file(inpath, &n);
    if (!in && n != 0) return 2;
    if (!in) { in = (uint8_t *)malloc(1); n = 0; }

    size_t enc_cap = n + 1024 + (n / 100) + 64;
    if (enc_cap < 1024) enc_cap = 1024;
    uint8_t *enc = (uint8_t *)malloc(enc_cap);
    size_t e = p_enc(enc, enc_cap, in, n, NULL, (compression_algorithm)enc_sel);

    FILE *fo = fopen(outpath, "wb");
    if (!fo) { perror("fopen out"); return 2; }
    if (e) fwrite(enc, 1, e, fo);
    fclose(fo);

    size_t dec_cap = n + 64;
    if (dec_cap < 64) dec_cap = 64;
    uint8_t *dec = (uint8_t *)malloc(dec_cap + 1);
    memset(dec, 0xA5, dec_cap);
    size_t d = 0;
    int match = 0;
    if (e > 0) {
        d = p_dec(dec, dec_cap, enc, e, NULL, (compression_algorithm)dec_sel);
        if (d == n && (n == 0 || memcmp(in, dec, n) == 0)) match = 1;
    } else {
        /* enc ret 0: still try decode of 0 bytes? no. match only if n==0 and e==1? e==0 here. */
        d = 0;
        match = 0;
    }
    /* empty-input special: enc should be 1 byte ff, dec ret 0 with n 0 => match */
    if (n == 0 && e == 1 && enc[0] == 0xFF) {
        size_t d0 = p_dec(dec, dec_cap, enc, e, NULL, (compression_algorithm)dec_sel);
        d = d0;
        match = (d0 == 0);
    }

    printf("in=%zu enc=%zu dec=%zu match=%d enc_sel=0x%X dec_sel=0x%X\n",
        n, e, d, match, enc_sel, dec_sel);
    free(in); free(enc); free(dec);
    return 0;
}
