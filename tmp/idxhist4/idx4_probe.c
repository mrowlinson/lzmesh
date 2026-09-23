/* idx4_probe.c — own dlopen CLI harness, black-box only.
 * build: xcrun clang -g -O0 -o idx4_probe idx4_probe.c -ldl
 * no Apple src, no sibling src, own code only.
 */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef size_t (*enc_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, int);
typedef size_t (*dec_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, int);
typedef size_t (*sz_fn)(int);

static enc_fn p_enc = 0;
static dec_fn p_dec = 0;
static sz_fn p_decsz = 0;
static sz_fn p_encsz = 0;
static void *hdl = 0;

#define ALG_DEFAULT 0xE05
#define MAX_FILE (32u*1024u*1024u)
#define MAX_BATCH_LINES 10000

static int lib_init(void) {
    const char *cands[] = {"/usr/lib/libcompression.dylib", "libcompression.dylib", 0};
    for (int i = 0; cands[i]; i++) {
        hdl = dlopen(cands[i], RTLD_NOW);
        if (hdl) { fprintf(stderr, "dlopen ok: %s\n", cands[i]); break; }
    }
    if (!hdl) { fprintf(stderr, "dlopen fail: %s\n", dlerror()); return 1; }
    p_enc = (enc_fn)dlsym(hdl, "compression_encode_buffer");
    p_dec = (dec_fn)dlsym(hdl, "compression_decode_buffer");
    p_decsz = (sz_fn)dlsym(hdl, "compression_decode_scratch_buffer_size");
    p_encsz = (sz_fn)dlsym(hdl, "compression_encode_scratch_buffer_size");
    if (!p_enc || !p_dec) { fprintf(stderr, "dlsym enc/dec fail\n"); return 1; }
    Dl_info li;
    if (dladdr((void*)p_dec, &li) && li.dli_fbase)
        fprintf(stderr, "lib base=%p fname=%s\n", li.dli_fbase, li.dli_fname ? li.dli_fname : "?");
    fprintf(stderr, "enc=%p dec=%p\n", (void*)p_enc, (void*)p_dec);
    if (p_decsz) fprintf(stderr, "dec_scratch(E05)=%zu\n", p_decsz(ALG_DEFAULT));
    if (p_encsz) fprintf(stderr, "enc_scratch(E05)=%zu\n", p_encsz(ALG_DEFAULT));
    return 0;
}

static uint8_t *read_file(const char *p, size_t *n) {
    FILE *f = fopen(p, "rb");
    if (!f) { fprintf(stderr, "open fail %s\n", p); return 0; }
    fseek(f, 0, SEEK_END);
    long sz = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (sz < 0 || (size_t)sz > MAX_FILE) { fclose(f); fprintf(stderr, "size bad %s\n", p); return 0; }
    uint8_t *b = (uint8_t*)malloc((size_t)sz ? (size_t)sz : 1);
    if (!b) { fclose(f); return 0; }
    size_t r = fread(b, 1, (size_t)sz, f);
    fclose(f);
    if (r != (size_t)sz) { free(b); return 0; }
    *n = (size_t)sz;
    return b;
}

static int write_file(const char *p, const uint8_t *b, size_t n) {
    FILE *f = fopen(p, "wb");
    if (!f) return 1;
    size_t w = fwrite(b, 1, n, f);
    fclose(f);
    return w == n ? 0 : 1;
}

static int do_info(void) { return 0; } /* init already printed */

static int do_round(int alg, const char *inpath) {
    size_t n = 0;
    uint8_t *in = read_file(inpath, &n);
    if (!in && n != 0) return 1;
    /* empty input: n=0, in may be malloc(1) ok */
    size_t enc_cap = n + 70000;
    if (enc_cap < 1024) enc_cap = 1024;
    uint8_t *enc = (uint8_t*)malloc(enc_cap);
    uint8_t *dec = (uint8_t*)malloc(n ? n : 1);
    if (!enc || !dec) { free(in); free(enc); free(dec); return 1; }
    size_t e = p_enc(enc, enc_cap, in ? in : (uint8_t*)"", n, NULL, alg);
    size_t d = 0;
    int match = 0;
    if (e > 0) {
        d = p_dec(dec, n, enc, e, NULL, alg);
        match = (d == n && (n == 0 || memcmp(in, dec, n) == 0));
    }
    printf("round %s alg=0x%x enc_ret=%zu dec_ret=%zu match=%d\n", inpath, alg, e, d, match);
    free(in); free(enc); free(dec);
    return (e > 0 && match) ? 0 : 1;
}

static int do_roundfile(int alg, const char *inpath, const char *encpath) {
    size_t n = 0;
    uint8_t *in = read_file(inpath, &n);
    if (!in && n != 0) return 1;
    size_t enc_cap = n + 70000;
    if (enc_cap < 1024) enc_cap = 1024;
    uint8_t *enc = (uint8_t*)malloc(enc_cap);
    uint8_t *dec = (uint8_t*)malloc(n ? n : 1);
    if (!enc || !dec) { free(in); free(enc); free(dec); return 1; }
    size_t e = p_enc(enc, enc_cap, in ? in : (uint8_t*)"", n, NULL, alg);
    size_t d = 0;
    int match = 0;
    if (e > 0) {
        if (write_file(encpath, enc, e)) { fprintf(stderr, "write fail %s\n", encpath); }
        d = p_dec(dec, n, enc, e, NULL, alg);
        match = (d == n && (n == 0 || memcmp(in, dec, n) == 0));
    }
    printf("roundfile %s -> %s alg=0x%x enc_ret=%zu dec_ret=%zu match=%d\n",
           inpath, encpath, alg, e, d, match);
    free(in); free(enc); free(dec);
    return (e > 0 && match) ? 0 : 1;
}

static int do_batch(int alg, const char *manifest) {
    FILE *f = fopen(manifest, "r");
    if (!f) { fprintf(stderr, "manifest open fail\n"); return 1; }
    char line[4096];
    long ok = 0, fail = 0, nlines = 0;
    while (fgets(line, sizeof line, f)) {
        if (nlines++ > MAX_BATCH_LINES) { fprintf(stderr, "batch cap hit\n"); break; }
        size_t L = strlen(line);
        while (L && (line[L-1] == '\n' || line[L-1] == '\r')) line[--L] = 0;
        if (!L) continue;
        size_t n = 0;
        uint8_t *in = read_file(line, &n);
        if (!in && n != 0) { fail++; printf("FAIL %s (read)\n", line); continue; }
        size_t enc_cap = n + 70000;
        if (enc_cap < 1024) enc_cap = 1024;
        uint8_t *enc = (uint8_t*)malloc(enc_cap);
        uint8_t *dec = (uint8_t*)malloc(n ? n : 1);
        if (!enc || !dec) { free(in); free(enc); free(dec); fail++; continue; }
        size_t e = p_enc(enc, enc_cap, in ? in : (uint8_t*)"", n, NULL, alg);
        size_t d = 0;
        int match = 0;
        if (e > 0) {
            d = p_dec(dec, n, enc, e, NULL, alg);
            match = (d == n && (n == 0 || memcmp(in, dec, n) == 0));
        }
        if (e > 0 && match) ok++; else { fail++; printf("FAIL %s e=%zu d=%zu m=%d\n", line, e, d, match); }
        free(in); free(enc); free(dec);
    }
    fclose(f);
    printf("batch alg=0x%x ok=%ld fail=%ld\n", alg, ok, fail);
    return fail ? 1 : 0;
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: info|round|roundfile|batch\n"); return 2; }
    if (lib_init()) return 1;
    if (!strcmp(argv[1], "info")) return do_info();
    if (!strcmp(argv[1], "round") && argc == 4) {
        int alg = (int)strtol(argv[2], 0, 0);
        return do_round(alg, argv[3]);
    }
    if (!strcmp(argv[1], "roundfile") && argc == 5) {
        int alg = (int)strtol(argv[2], 0, 0);
        return do_roundfile(alg, argv[3], argv[4]);
    }
    if (!strcmp(argv[1], "batch") && argc == 4) {
        int alg = (int)strtol(argv[2], 0, 0);
        return do_batch(alg, argv[3]);
    }
    fprintf(stderr, "bad args\n");
    return 2;
}
