/* idx2_probe.c — own dlopen CLI harness, black-box only.
 * build: xcrun clang -g -O0 -o idx2_probe idx2_probe.c -ldl
 * use: ./idx2_probe enc <sel_hex> <infile> <outfile>
 *      ./idx2_probe dec <sel_hex> <infile> <outfile>   (sel ignored on decode path, kept for logs)
 *      ./idx2_probe round <sel_hex> <infile>           (enc to mem, dec to mem, compare)
 *      ./idx2_probe info                               (dlopen target, dlsym addrs, scratch sizes)
 * TARGET_DYLIB tried in order: /usr/lib/libcompression.dylib, libcompression.dylib
 * ONLY public API via dlsym. No internal symbols referenced.
 */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef size_t (*enc_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, int);
typedef size_t (*dec_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, int);
typedef size_t (*sz_fn)(int);

static void *h = NULL;
static enc_fn f_enc = NULL;
static dec_fn f_dec = NULL;
static sz_fn f_decs = NULL, f_encs = NULL;
static const char *used_target = NULL;

static int open_codec(void) {
    const char *cands[] = {"/usr/lib/libcompression.dylib", "libcompression.dylib", NULL};
    for (int i = 0; cands[i]; i++) {
        h = dlopen(cands[i], RTLD_NOW);
        if (h) { used_target = cands[i]; break; }
    }
    if (!h) { fprintf(stderr, "dlopen fail: %s\n", dlerror()); return 1; }
    f_enc = (enc_fn)dlsym(h, "compression_encode_buffer");
    f_dec = (dec_fn)dlsym(h, "compression_decode_buffer");
    f_decs = (sz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
    f_encs = (sz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
    if (!f_enc || !f_dec) { fprintf(stderr, "dlsym fail: %s\n", dlerror()); return 1; }
    return 0;
}

static uint8_t *readfile(const char *p, size_t *n) {
    FILE *f = fopen(p, "rb");
    if (!f) { perror(p); return NULL; }
    fseek(f, 0, SEEK_END); long sz = ftell(f); fseek(f, 0, SEEK_SET);
    if (sz < 0) sz = 0;
    uint8_t *b = malloc(sz ? sz : 1);
    if (sz && fread(b, 1, sz, f) != (size_t)sz) { perror("fread"); fclose(f); free(b); return NULL; }
    fclose(f); *n = sz; return b;
}

static int writefile(const char *p, uint8_t *b, size_t n) {
    FILE *f = fopen(p, "wb");
    if (!f) { perror(p); return 1; }
    if (n && fwrite(b, 1, n, f) != n) { perror("fwrite"); fclose(f); return 1; }
    fclose(f); return 0;
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: %s {info|enc|dec|round} ...\n", argv[0]); return 2; }
    if (open_codec()) return 1;
    if (!strcmp(argv[1], "info")) {
        printf("target=%s\nenc=%p dec=%p\n", used_target, (void*)f_enc, (void*)f_dec);
        if (f_decs) printf("dec_scratch_E05=%zu\n", f_decs(0xE05));
        if (f_encs) printf("enc_scratch_E05=%zu\n", f_encs(0xE05));
        return 0;
    }
    if (!strcmp(argv[1], "enc") && argc == 5) {
        int sel = (int)strtol(argv[2], NULL, 0);
        size_t in_n; uint8_t *in = readfile(argv[3], &in_n);
        if (!in) return 1;
        size_t cap = in_n + 65536 + 16;
        uint8_t *out = malloc(cap);
        size_t r = f_enc(out, cap, in, in_n, NULL, sel);
        printf("ret=%zu in=%zu out_cap=%zu sel=0x%x\n", r, in_n, cap, sel);
        if (r > 0 && r <= cap) { if (writefile(argv[4], out, r)) return 1; }
        else if (r > cap) { fprintf(stderr, "enc ret exceeds cap\n"); return 1; }
        free(in); free(out);
        return 0;
    }
    if (!strcmp(argv[1], "dec") && argc == 5) {
        int sel = (int)strtol(argv[2], NULL, 0);
        size_t in_n; uint8_t *in = readfile(argv[3], &in_n);
        if (!in) return 1;
        size_t cap = 32 * 1024 * 1024;
        uint8_t *out = malloc(cap);
        size_t r = f_dec(out, cap, in, in_n, NULL, sel);
        printf("ret=%zu in=%zu out_cap=%zu sel=0x%x\n", r, in_n, cap, sel);
        if (r > 0 && r <= cap) { if (writefile(argv[4], out, r)) return 1; }
        free(in); free(out);
        return 0;
    }
    if (!strcmp(argv[1], "round") && argc == 4) {
        int sel = (int)strtol(argv[2], NULL, 0);
        size_t in_n; uint8_t *in = readfile(argv[3], &in_n);
        if (!in) return 1;
        size_t ecap = in_n + 65536 + 16;
        uint8_t *enc = malloc(ecap);
        size_t e = f_enc(enc, ecap, in, in_n, NULL, sel);
        size_t d = 0; int match = 0;
        if (e > 0 && e <= ecap) {
            size_t dcap = in_n ? in_n : 1;
            uint8_t *dec = malloc(dcap);
            d = f_dec(dec, dcap, enc, e, NULL, 0xE05);
            match = (d == in_n && memcmp(in, dec, in_n) == 0);
            free(dec);
        }
        printf("sel=0x%x in=%zu enc_ret=%zu dec_ret=%zu match=%d\n", sel, in_n, e, d, match);
        free(in); free(enc);
        return 0;
    }
    if (!strcmp(argv[1], "batch") && (argc == 3 || argc == 4)) {
        const char *outdir = argc == 4 ? argv[3] : NULL;
        printf("idx2 ready %s\n", used_target); fflush(stdout);
        FILE *mf = fopen(argv[2], "r");
        if (!mf) { perror(argv[2]); return 1; }
        char line[4096]; int ok = 0, fail = 0, idx = 0;
        while (fgets(line, sizeof line, mf)) {
            if (line[0] == '#' || line[0] == '\n') continue;
            char *sp = strchr(line, ' ');
            if (!sp) continue;
            *sp = 0; char *path = sp + 1;
            path[strcspn(path, "\r\n")] = 0;
            int sel = (int)strtol(line, NULL, 0);
            size_t in_n; uint8_t *in = readfile(path, &in_n);
            if (!in) { fail++; continue; }
            size_t ecap = in_n + 65536 + 16;
            uint8_t *enc = malloc(ecap);
            size_t e = f_enc(enc, ecap, in, in_n, NULL, sel);
            size_t d = 0; int match = 0;
            if (e > 0 && e <= ecap) {
                size_t dcap = in_n ? in_n : 1;
                uint8_t *dec = malloc(dcap);
                d = f_dec(dec, dcap, enc, e, NULL, 0xE05);
                match = (d == in_n && (in_n == 0 || memcmp(in, dec, in_n) == 0));
                if (outdir && e > 0) {
                    char op[4096];
                    const char *bn = strrchr(path, '/');
                    bn = bn ? bn + 1 : path;
                    snprintf(op, sizeof op, "%s/%d_%s.enc", outdir, idx, bn);
                    FILE *of = fopen(op, "wb");
                    if (of) { fwrite(enc, 1, e, of); fclose(of); }
                }
                free(dec);
            } else if (in_n == 0 && e == 1) {
                /* empty input -> single 0xFF, decode to empty */
                size_t dcap = 1; uint8_t *dec = malloc(1);
                d = f_dec(dec, dcap, enc, e, NULL, 0xE05);
                match = (d == 0);
                free(dec);
            }
            if (match) ok++; else { fail++; printf("FAIL sel=0x%x in=%zu enc=%zu dec=%zu path=%s\n", sel, in_n, e, d, path); }
            free(in); free(enc); idx++;
        }
        fclose(mf);
        printf("batch done ok=%d fail=%d total=%d\n", ok, fail, ok + fail);
        return fail ? 1 : 0;
    }
    fprintf(stderr, "bad args\n");
    return 2;
}
