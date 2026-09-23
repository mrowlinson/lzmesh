/* idx3_probe.c — own dlopen CLI, black-box Apple codec only.
 * build: clang -g -O0 -o idx3_probe idx3_probe.c -ldl  (absolute paths in practice)
 * modes:
 *   ./idx3_probe scratch
 *   ./idx3_probe round <sel> <infile>
 *   ./idx3_probe batch <manifest> <outdir> <sel>
 * No Apple disasm, no sibling source. All I/O under idxhist3.
 */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/stat.h>

typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);
typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);
typedef size_t (*sz_fn)(int);

static enc_fn p_enc = 0;
static dec_fn p_dec = 0;
static sz_fn p_encsz = 0;
static sz_fn p_decsz = 0;

static int parse_sel(const char *s) {
    /* accept E00/E01/E05/E09 or hex int */
    if (!s) return 0xE05;
    if (strcmp(s, "E00") == 0) return 0xE00;
    if (strcmp(s, "E01") == 0) return 0xE01;
    if (strcmp(s, "E05") == 0) return 0xE05;
    if (strcmp(s, "E09") == 0) return 0xE09;
    return (int)strtol(s, 0, 0);
}

static uint8_t *read_file(const char *path, size_t *out_n) {
    FILE *f = fopen(path, "rb");
    if (!f) return 0;
    fseek(f, 0, SEEK_END);
    long n = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (n < 0) n = 0;
    uint8_t *b = (uint8_t*)malloc((size_t)n + 1);
    if (!b) { fclose(f); return 0; }
    size_t r = n ? fread(b, 1, (size_t)n, f) : 0;
    fclose(f);
    *out_n = r;
    return b;
}

static int do_round(const char *infile, int sel, size_t *e_ret, size_t *d_ret, int *match) {
    size_t in_n = 0;
    uint8_t *in = read_file(infile, &in_n);
    if (!in && in_n != 0) return -1;
    if (!in) { in = (uint8_t*)malloc(1); in_n = 0; }
    size_t enc_cap = in_n + 1024 + 16;
    if (enc_cap < 64) enc_cap = 64;
    size_t dec_cap = in_n ? in_n : 1;
    uint8_t *enc = (uint8_t*)malloc(enc_cap);
    uint8_t *dec = (uint8_t*)malloc(dec_cap);
    if (!enc || !dec) { free(in); free(enc); free(dec); return -1; }
    size_t e = p_enc(enc, enc_cap, in, in_n, NULL, sel);
    size_t d = 0;
    int m = 0;
    if (e > 0) {
        d = p_dec(dec, dec_cap, enc, e, NULL, sel);
        if (d == in_n && (in_n == 0 || memcmp(in, dec, in_n) == 0)) m = 1;
    } else {
        /* empty input encodes to 1 byte ff? enc may be 1; e==0 means fail */
        if (in_n == 0) {
            /* try decode anyway? no */
        }
    }
    *e_ret = e; *d_ret = d; *match = m;
    free(in); free(enc); free(dec);
    return 0;
}

int main(int argc, char **argv) {
    const char *target = "/usr/lib/libcompression.dylib";
    void *h = dlopen(target, RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen fail %s: %s\n", target, dlerror()); return 2; }
    p_enc = (enc_fn)dlsym(h, "compression_encode_buffer");
    p_dec = (dec_fn)dlsym(h, "compression_decode_buffer");
    p_encsz = (sz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
    p_decsz = (sz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
    if (!p_enc || !p_dec) { fprintf(stderr, "dlsym fail\n"); return 2; }
    if (argc < 2) { fprintf(stderr, "usage: scratch|round|batch\n"); return 2; }
    if (strcmp(argv[1], "scratch") == 0) {
        size_t ds = p_decsz ? p_decsz(0xE05) : 0;
        size_t es = p_encsz ? p_encsz(0xE05) : 0;
        Dl_info ei, di;
        dladdr((void*)p_enc, &ei);
        dladdr((void*)p_dec, &di);
        printf("dec_scratch=%zu enc_scratch=%zu enc=%p dec=%p\n", ds, es, (void*)p_enc, (void*)p_dec);
        return 0;
    }
    if (strcmp(argv[1], "round") == 0) {
        if (argc < 4) { fprintf(stderr, "round <sel> <infile>\n"); return 2; }
        int sel = parse_sel(argv[2]);
        size_t e, d; int m;
        if (do_round(argv[3], sel, &e, &d, &m) != 0) { fprintf(stderr, "round io fail\n"); return 2; }
        printf("sel=0x%X enc_ret=%zu dec_ret=%zu match=%d\n", sel, e, d, m);
        return (m || (e==0)) ? 0 : 0;
    }
    if (strcmp(argv[1], "batch") == 0) {
        if (argc < 5) { fprintf(stderr, "batch <manifest> <outdir> <sel>\n"); return 2; }
        const char *man = argv[2];
        int sel = parse_sel(argv[4]);
        FILE *f = fopen(man, "r");
        if (!f) { fprintf(stderr, "manifest open fail\n"); return 2; }
        char line[4096];
        int ok = 0, fail = 0;
        while (fgets(line, sizeof line, f)) {
            size_t L = strlen(line);
            while (L && (line[L-1] == '\n' || line[L-1] == '\r')) line[--L] = 0;
            if (!L) continue;
            size_t e, d; int m;
            if (do_round(line, sel, &e, &d, &m) != 0) {
                printf("FAIL io %s\n", line); fail++;
                continue;
            }
            /* empty input: enc should be 1 (ff), dec 0? match logic: in_n==0, d==0 => m==1? do_round sets m only if e>0 and d==in_n and memcmp ok (vacuous true). For empty, dec_cap=1, enc=1 byte ff, dec should be 0. So m==1. */
            if (m) { ok++; }
            else { fail++; printf("FAIL round %s enc=%zu dec=%zu match=%d\n", line, e, d, m); }
        }
        fclose(f);
        printf("batch ok=%d fail=%d sel=0x%X\n", ok, fail, sel);
        return 0;
    }
    if (strcmp(argv[1], "dump") == 0) {
        if (argc < 5) { fprintf(stderr, "dump <sel> <infile> <outfile>\n"); return 2; }
        int sel = parse_sel(argv[2]);
        size_t in_n = 0;
        uint8_t *in = read_file(argv[3], &in_n);
        if (!in) { in = (uint8_t*)malloc(1); in_n = 0; }
        size_t enc_cap = in_n + 1024 + 16;
        if (enc_cap < 64) enc_cap = 64;
        uint8_t *enc = (uint8_t*)malloc(enc_cap);
        if (!enc) return 2;
        size_t e = p_enc(enc, enc_cap, in, in_n, NULL, sel);
        if (e > 0) {
            FILE *o = fopen(argv[4], "wb");
            if (o) { fwrite(enc, 1, e, o); fclose(o); }
        }
        printf("dump sel=0x%X in=%zu enc_ret=%zu\n", sel, in_n, e);
        free(in); free(enc);
        return 0;
    }
    fprintf(stderr, "unknown mode\n");
    return 2;
}
