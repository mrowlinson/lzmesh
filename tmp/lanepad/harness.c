/* lanepad harness: dlopen Apple libcompression, CLI enc/dec. black-box only. */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((int)0xE05)
#endif

typedef size_t (*enc_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, int);
typedef size_t (*dec_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, int);
typedef size_t (*scratch_fn)(int);

static void *h = NULL;
static enc_fn p_enc = NULL;
static dec_fn p_dec = NULL;
static scratch_fn p_enc_scratch = NULL, p_dec_scratch = NULL;
static const char *loaded_from = NULL;

static const char *candidates[] = {
    "/usr/lib/libcompression.dylib",
    "libcompression.dylib",
    "/System/Library/Frameworks/Compression.framework/Compression",
    NULL
};

static int load_codec(const char *override) {
    const char *try0 = override ? override : NULL;
    if (try0) {
        h = dlopen(try0, RTLD_NOW);
        if (h) { loaded_from = try0; goto syms; }
        fprintf(stderr, "dlopen override %s failed: %s\n", try0, dlerror());
        return 1;
    }
    for (int i = 0; candidates[i]; i++) {
        h = dlopen(candidates[i], RTLD_NOW);
        if (h) { loaded_from = candidates[i]; break; }
    }
    if (!h) {
        /* last resort: current process namespace (linked -lcompression) */
        h = dlopen(NULL, RTLD_NOW);
        if (h) {
            void *s = dlsym(h, "compression_encode_buffer");
            if (s) { loaded_from = "(self)"; goto syms_have_h; }
        }
        fprintf(stderr, "dlopen all candidates failed: %s\n", dlerror());
        return 1;
    }
syms:
syms_have_h:;
    p_enc = (enc_fn)dlsym(h, "compression_encode_buffer");
    p_dec = (dec_fn)dlsym(h, "compression_decode_buffer");
    p_enc_scratch = (scratch_fn)dlsym(h, "compression_encode_scratch_buffer_size");
    p_dec_scratch = (scratch_fn)dlsym(h, "compression_decode_scratch_buffer_size");
    if (!p_enc || !p_dec) {
        fprintf(stderr, "dlsym enc/dec failed: %s\n", dlerror());
        return 1;
    }
    return 0;
}

static uint8_t *read_file(const char *path, size_t *out_n) {
    FILE *f = fopen(path, "rb");
    if (!f) { perror(path); return NULL; }
    fseek(f, 0, SEEK_END);
    long n = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (n < 0) n = 0;
    uint8_t *b = (uint8_t *)malloc((size_t)n ? (size_t)n : 1);
    if (n > 0 && fread(b, 1, (size_t)n, f) != (size_t)n) { perror("fread"); fclose(f); free(b); return NULL; }
    fclose(f);
    *out_n = (size_t)n;
    return b;
}

static int write_file(const char *path, const uint8_t *b, size_t n) {
    FILE *f = fopen(path, "wb");
    if (!f) { perror(path); return 1; }
    if (n > 0 && fwrite(b, 1, n, f) != n) { perror("fwrite"); fclose(f); return 1; }
    fclose(f);
    return 0;
}

static void usage(const char *a0) {
    fprintf(stderr, "usage:\n");
    fprintf(stderr, "  %s info\n", a0);
    fprintf(stderr, "  %s enc <sel_hex> <in> <out>\n", a0);
    fprintf(stderr, "  %s dec <in> <out> [dstcap]\n", a0);
}

int main(int argc, char **argv) {
    const char *override = getenv("TARGET_DYLIB");
    if (argc < 2) { usage(argv[0]); return 2; }
    if (load_codec(override && override[0] ? override : NULL)) return 1;

    if (!strcmp(argv[1], "info")) {
        int sels[4] = {0xE00, 0xE01, 0xE05, 0xE09};
        printf("loaded_from=%s\n", loaded_from ? loaded_from : "?");
        for (int i = 0; i < 4; i++) {
            size_t es = p_enc_scratch ? p_enc_scratch(sels[i]) : 0;
            size_t ds = p_dec_scratch ? p_dec_scratch(sels[i]) : 0;
            printf("sel=0x%X enc_scratch=%zu dec_scratch=%zu\n", sels[i], es, ds);
        }
        return 0;
    } else if (!strcmp(argv[1], "enc") && argc == 5) {
        unsigned sel = 0;
        sscanf(argv[2], "%x", &sel);
        size_t in_n = 0;
        uint8_t *in = read_file(argv[3], &in_n);
        if (!in && in_n != 0) return 1;
        if (!in) { in = (uint8_t *)malloc(1); in_n = 0; }
        size_t out_cap = in_n + 1024 + 16;
        if (out_cap < 64) out_cap = 64;
        uint8_t *out = (uint8_t *)malloc(out_cap);
        memset(out, 0xA5, out_cap);
        size_t r = p_enc(out, out_cap, in, in_n, NULL, (int)sel);
        printf("loaded_from=%s sel=0x%X in=%zu out_cap=%zu ret=%zu\n", loaded_from, sel, in_n, out_cap, r);
        if (r > 0) {
            if (write_file(argv[4], out, r)) return 1;
        } else {
            /* write empty to mark attempt */
            FILE *f = fopen(argv[4], "wb");
            if (f) fclose(f);
        }
        free(in); free(out);
        return 0;
    } else if (!strcmp(argv[1], "encfill") && argc == 6) {
        unsigned sel = 0;
        sscanf(argv[2], "%x", &sel);
        const char *fillmode = argv[3];
        size_t in_n = 0;
        uint8_t *in = read_file(argv[4], &in_n);
        if (!in) { in = (uint8_t *)malloc(1); in_n = 0; }
        size_t out_cap = in_n + 1024 + 16;
        if (out_cap < 64) out_cap = 64;
        uint8_t *out = (uint8_t *)malloc(out_cap);
        memset(out, 0xA5, out_cap);
        size_t ss = p_enc_scratch ? p_enc_scratch((int)sel) : 0;
        uint8_t *scratch = NULL;
        if (ss) {
            scratch = (uint8_t *)malloc(ss);
            if (!strcmp(fillmode, "zero")) memset(scratch, 0x00, ss);
            else if (!strcmp(fillmode, "ff")) memset(scratch, 0xFF, ss);
            else if (!strcmp(fillmode, "a5")) memset(scratch, 0xA5, ss);
            else if (!strcmp(fillmode, "rand")) { srand(42); for (size_t i = 0; i < ss; i++) scratch[i] = rand() & 0xFF; }
            else { fprintf(stderr, "bad fillmode\n"); return 2; }
        }
        size_t r = p_enc(out, out_cap, in, in_n, scratch, (int)sel);
        printf("loaded_from=%s sel=0x%X fill=%s scratch=%zu in=%zu out_cap=%zu ret=%zu\n",
               loaded_from, sel, fillmode, ss, in_n, out_cap, r);
        if (r > 0) {
            if (write_file(argv[5], out, r)) return 1;
        } else {
            FILE *f = fopen(argv[5], "wb");
            if (f) fclose(f);
        }
        free(in); free(out); free(scratch);
        return 0;
    } else if (!strcmp(argv[1], "dec") && (argc == 4 || argc == 5)) {
        size_t in_n = 0;
        uint8_t *in = read_file(argv[2], &in_n);
        if (!in) return 1;
        size_t cap = 32 << 20;
        if (argc == 5) cap = strtoull(argv[4], NULL, 0);
        uint8_t *out = (uint8_t *)malloc(cap ? cap : 1);
        memset(out, 0xCC, cap ? cap : 1);
        size_t r = p_dec(out, cap, in, in_n, NULL, COMPRESSION_LZMESH);
        printf("loaded_from=%s in=%zu dstcap=%zu ret=%zu\n", loaded_from, in_n, cap, r);
        if (r > 0 && r <= cap) {
            if (write_file(argv[3], out, r)) return 1;
        } else {
            FILE *f = fopen(argv[3], "wb");
            if (f) fclose(f);
        }
        free(in); free(out);
        return 0;
    }
    usage(argv[0]);
    return 2;
}
