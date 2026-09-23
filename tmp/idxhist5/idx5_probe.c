/* idx5_probe.c — own dlopen CLI for LZMESH black-box + hist runs.
 * Build: xcrun clang -g -O0 -o idx5_probe idx5_probe.c
 * Usage: idx5_probe <in_file> <selector_hex> <enc_out>
 * dlopen TARGET_DYLIB, encode, write enc, decode, verify. No static analysis.
 */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define TARGET_DYLIB "/usr/lib/libcompression.dylib"
#define MAX_IN (2u << 20) /* 2 MiB bound */

typedef size_t (*enc_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, int);
typedef size_t (*dec_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, int);
typedef size_t (*sz_fn)(int);

__attribute__((noinline)) void hist_ready(void) { __asm__ volatile (""); }

static int read_file(const char *path, uint8_t **out, size_t *out_n) {
    FILE *f = fopen(path, "rb");
    if (!f) { perror("fopen in"); return 1; }
    if (fseek(f, 0, SEEK_END) != 0) { fclose(f); return 1; }
    long n = ftell(f);
    if (n < 0) { fclose(f); return 1; }
    if ((size_t)n > MAX_IN) { fclose(f); fprintf(stderr, "input too large\n"); return 1; }
    rewind(f);
    uint8_t *b = (uint8_t *)malloc(n > 0 ? (size_t)n : 1);
    if (!b) { fclose(f); return 1; }
    size_t r = n > 0 ? fread(b, 1, (size_t)n, f) : 0;
    fclose(f);
    if ((long)r != n) { free(b); return 1; }
    *out = b;
    *out_n = (size_t)n;
    return 0;
}

int main(int argc, char **argv) {
    if (argc != 4) {
        fprintf(stderr, "usage: %s <in> <sel_hex> <enc_out>\n", argv[0]);
        return 2;
    }
    const char *in_path = argv[1];
    char *end = NULL;
    long sel = strtol(argv[2], &end, 0);
    if (end == argv[2] || sel < 0 || sel > 0xFFFF) {
        fprintf(stderr, "bad selector\n");
        return 2;
    }
    const char *enc_path = argv[3];

    uint8_t *in = NULL;
    size_t n = 0;
    if (read_file(in_path, &in, &n)) return 1;

    void *h = dlopen(TARGET_DYLIB, RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen fail %s\n", dlerror()); free(in); return 1; }
    enc_fn enc = (enc_fn)dlsym(h, "compression_encode_buffer");
    dec_fn dec = (dec_fn)dlsym(h, "compression_decode_buffer");
    sz_fn dec_sz = (sz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
    sz_fn enc_sz = (sz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
    if (!enc || !dec || !dec_sz || !enc_sz) {
        fprintf(stderr, "dlsym fail\n");
        free(in);
        return 1;
    }
    hist_ready();

    size_t enc_cap = n * 2 + 1024;
    if (enc_cap < 1024) enc_cap = 1024;
    if (enc_cap > (8u << 20)) enc_cap = (8u << 20);
    uint8_t *encoded = (uint8_t *)malloc(enc_cap);
    uint8_t *decoded = (uint8_t *)malloc(n > 0 ? n : 1);
    if (!encoded || !decoded) { free(in); free(encoded); free(decoded); return 1; }

    size_t e = enc(encoded, enc_cap, in, n, NULL, (int)sel);
    if (e == 0) {
        /* encode failed: still report, exit 1 */
        fprintf(stderr, "enc=0 FAIL n=%zu sel=0x%lx\n", n, sel);
        free(in); free(encoded); free(decoded);
        return 1;
    }
    FILE *f = fopen(enc_path, "wb");
    if (!f) { perror("fopen enc_out"); free(in); free(encoded); free(decoded); return 1; }
    size_t w = fwrite(encoded, 1, e, f);
    fclose(f);
    if (w != e) { free(in); free(encoded); free(decoded); return 1; }

    size_t d = 0;
    int match = 0;
    if (n == 0) {
        /* empty input: enc should be 1 byte 0xFF, no decode needed */
        d = 0;
        match = (e == 1 && encoded[0] == 0xFF);
    } else {
        d = dec(decoded, n, encoded, e, NULL, (int)sel);
        match = (d == n && memcmp(in, decoded, n) == 0);
    }
    size_t ds = dec_sz((int)sel);
    size_t es = enc_sz((int)sel);
    /* single-line result for drivers */
    printf("RESULT n=%zu e=%zu d=%zu match=%d dec_scratch=%zu enc_scratch=%zu sel=0x%lx enc=%p dec=%p\n",
           n, e, d, match, ds, es, sel, (void *)enc, (void *)dec);
    fflush(stdout);
    free(in); free(encoded); free(decoded);
    return match ? 0 : 3;
}
