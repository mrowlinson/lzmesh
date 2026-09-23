/* enc_probe.c — own wall-clean harness (no prior-runner reuse).
 * usage: enc_probe <host|dylib-path> <enc|dec> <infile> <outfile> <algo-hex> [null|explicit] [dstcap]
 * prints key=value lines on stdout; diagnostics on stderr. exit 0 on API return (even ret=0),
 * exit 2 on harness failure (dlopen/dlsym/io). Caller judges ret values.
 */
#include <compression.h>
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

typedef size_t (*enc_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, compression_algorithm);
typedef size_t (*dec_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, compression_algorithm);
typedef size_t (*sz_fn)(compression_algorithm);

static uint8_t *slurp(const char *p, size_t *n) {
    FILE *f = fopen(p, "rb");
    if (!f) { fprintf(stderr, "open-fail %s\n", p); return NULL; }
    fseek(f, 0, SEEK_END); long L = ftell(f); fseek(f, 0, SEEK_SET);
    if (L < 0) L = 0;
    uint8_t *b = malloc((size_t)L + 1);
    if (!b) { fclose(f); return NULL; }
    size_t r = fread(b, 1, (size_t)L, f); fclose(f);
    *n = r; return b;
}
static int dump(const char *p, const uint8_t *b, size_t n) {
    FILE *f = fopen(p, "wb");
    if (!f) { fprintf(stderr, "write-fail %s\n", p); return -1; }
    size_t w = fwrite(b, 1, n, f); fclose(f);
    return w == n ? 0 : -1;
}
int main(int argc, char **argv) {
    if (argc < 6) { fprintf(stderr, "usage: enc_probe <host|dylib> <enc|dec> <in> <out> <algo> [null|explicit] [cap]\n"); return 2; }
    const char *who = argv[1]; const char *op = argv[2];
    const char *in = argv[3], *out = argv[4];
    unsigned algo = (unsigned)strtoul(argv[5], NULL, 0);
    int use_explicit = (argc > 6 && strcmp(argv[6], "explicit") == 0);
    size_t cap_arg = (argc > 7) ? (size_t)strtoull(argv[7], NULL, 0) : 0;
    int is_enc = strcmp(op, "enc") == 0, is_dec = strcmp(op, "dec") == 0;
    if (!is_enc && !is_dec) { fprintf(stderr, "op must be enc|dec\n"); return 2; }

    enc_fn f_enc = NULL; dec_fn f_dec = NULL; sz_fn f_esz = NULL, f_dsz = NULL;
    void *h = NULL;
    if (strcmp(who, "host") == 0) {
        f_enc = compression_encode_buffer; f_dec = compression_decode_buffer;
        f_esz = compression_encode_scratch_buffer_size; f_dsz = compression_decode_scratch_buffer_size;
    } else {
        h = dlopen(who, RTLD_NOW | RTLD_LOCAL);
        if (!h) { fprintf(stderr, "dlopen-fail %s: %s\n", who, dlerror()); return 2; }
        f_enc = (enc_fn)dlsym(h, "compression_encode_buffer");
        f_dec = (dec_fn)dlsym(h, "compression_decode_buffer");
        f_esz = (sz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
        f_dsz = (sz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
        if (!f_enc || !f_dec || !f_esz || !f_dsz) { fprintf(stderr, "dlsym-fail: %s\n", dlerror()); return 2; }
    }
    size_t in_n = 0; uint8_t *inb = slurp(in, &in_n);
    if (!inb) return 2;
    size_t out_cap = cap_arg ? cap_arg : (is_enc ? (in_n + 65536 + 64) : (32u << 20));
    if (out_cap < 64) out_cap = 64;
    uint8_t *outb = malloc(out_cap);
    if (!outb) { fprintf(stderr, "oom out %zu\n", out_cap); return 2; }
    void *scratch = NULL; size_t ssz = 0;
    if (use_explicit) {
        ssz = is_enc ? f_esz((compression_algorithm)algo) : f_dsz((compression_algorithm)algo);
        if (ssz) { scratch = malloc(ssz); if (!scratch) { fprintf(stderr, "oom scratch %zu\n", ssz); return 2; } }
    }
    size_t ret = is_enc ? f_enc(outb, out_cap, inb, in_n, scratch, (compression_algorithm)algo)
                        : f_dec(outb, out_cap, inb, in_n, scratch, (compression_algorithm)algo);
    size_t esz = f_esz((compression_algorithm)algo), dsz = f_dsz((compression_algorithm)algo);
    printf("op=%s algo=0x%x in_len=%zu out_cap=%zu ret=%zu enc_scratch=%zu dec_scratch=%zu scratchmode=%s\n",
           op, algo, in_n, out_cap, ret, esz, dsz, use_explicit ? "explicit" : "null");
    fflush(stdout);
    int rc = 0;
    if (ret > 0) { if (ret > out_cap) { fprintf(stderr, "ret-exceeds-cap\n"); rc = 2; } else rc = dump(out, outb, ret); }
    else { /* ret 0: still write empty marker? no — caller checks absence */ }
    free(inb); free(outb); free(scratch);
    if (h) dlclose(h);
    return rc;
}
