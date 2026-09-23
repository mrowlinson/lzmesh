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

static enc_fn p_enc = compression_encode_buffer;
static dec_fn p_dec = compression_decode_buffer;
static sz_fn p_encsz = compression_encode_scratch_buffer_size;
static sz_fn p_decsz = compression_decode_scratch_buffer_size;
static void *g_handle = NULL;

static int load_dylib(const char *path) {
    if (path == NULL || strcmp(path, "system") == 0) return 0;
    g_handle = dlopen(path, RTLD_NOW);
    if (!g_handle) { fprintf(stderr, "dlopen fail %s: %s\n", path, dlerror()); return 1; }
    p_enc = (enc_fn)dlsym(g_handle, "compression_encode_buffer");
    p_dec = (dec_fn)dlsym(g_handle, "compression_decode_buffer");
    p_encsz = (sz_fn)dlsym(g_handle, "compression_encode_scratch_buffer_size");
    p_decsz = (sz_fn)dlsym(g_handle, "compression_decode_scratch_buffer_size");
    if (!p_enc || !p_dec || !p_encsz || !p_decsz) {
        fprintf(stderr, "dlsym fail: %s\n", dlerror());
        return 1;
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
    if (!b && n > 0) { fclose(f); return NULL; }
    size_t r = n ? fread(b, 1, (size_t)n, f) : 0;
    fclose(f);
    *out_n = r;
    return b;
}

static int write_file(const char *path, const uint8_t *b, size_t n) {
    FILE *f = fopen(path, "wb");
    if (!f) { perror("fopen out"); return 1; }
    size_t w = n ? fwrite(b, 1, n, f) : 0;
    fclose(f);
    return (w == n) ? 0 : 1;
}

/* Walk blocks per S2.8, sum decoded_size. Returns 0 on walk error. */
static size_t walk_sum(const uint8_t *s, size_t n, int *nblk) {
    size_t pos = 0;
    size_t sum = 0;
    int nb = 0;
    while (pos < n) {
        uint8_t tag = s[pos];
        if (tag == 0xFF) {
            if (nblk) *nblk = nb;
            return sum;
        } else if (tag == 0x00) {
            if (pos + 5 > n) return 0;
            uint32_t ds = (uint32_t)s[pos+1] | ((uint32_t)s[pos+2] << 8) |
                          ((uint32_t)s[pos+3] << 16) | ((uint32_t)s[pos+4] << 24);
            sum += ds;
            pos += 5 + ds;
            nb++;
        } else if (tag == 0x01) {
            if (pos + 9 > n) return 0;
            uint32_t ds = (uint32_t)s[pos+1] | ((uint32_t)s[pos+2] << 8) |
                          ((uint32_t)s[pos+3] << 16) | ((uint32_t)s[pos+4] << 24);
            uint16_t fo = (uint16_t)s[pos+7] | ((uint16_t)s[pos+8] << 8);
            sum += ds;
            pos += (size_t)fo + 10;
            nb++;
        } else {
            return 0;
        }
        if (pos > n) return 0;
    }
    return 0;
}

static void usage(const char *a0) {
    fprintf(stderr, "usage:\n");
    fprintf(stderr, "  %s enc <in> <out> [sel_hex] [dylib]\n", a0);
    fprintf(stderr, "  %s dec <in> <out> [capacity] [dylib]\n", a0);
    fprintf(stderr, "  %s scratch [sel_hex] [dylib]\n", a0);
    fprintf(stderr, "  %s walk <in>\n", a0);
}

int main(int argc, char **argv) {
    if (argc < 2) { usage(argv[0]); return 2; }
    if (strcmp(argv[1], "enc") == 0) {
        if (argc < 4) { usage(argv[0]); return 2; }
        const char *in_p = argv[2], *out_p = argv[3];
        long sel = 0xE05;
        const char *dylib = "system";
        if (argc >= 5) sel = strtol(argv[4], NULL, 0);
        if (argc >= 6) dylib = argv[5];
        if (load_dylib(dylib)) return 1;
        size_t in_n = 0;
        uint8_t *in = read_file(in_p, &in_n);
        if (!in && in_n) return 1;
        size_t dst_cap = in_n + 65536 + 1024;
        uint8_t *dst = (uint8_t *)malloc(dst_cap);
        if (!dst) { perror("malloc"); return 1; }
        size_t e = p_enc(dst, dst_cap, in ? in : (uint8_t *)"", in_n, NULL, (compression_algorithm)sel);
        fprintf(stderr, "enc in=%zu out=%zu sel=0x%lx dylib=%s enc_scratch=%zu dec_scratch=%zu\n",
                in_n, e, sel, dylib, p_encsz((compression_algorithm)sel), p_decsz((compression_algorithm)sel));
        int rc = 0;
        if (e > 0) rc = write_file(out_p, dst, e);
        else fprintf(stderr, "encode returned 0\n");
        free(in);
        free(dst);
        return rc;
    } else if (strcmp(argv[1], "dec") == 0) {
        if (argc < 4) { usage(argv[0]); return 2; }
        const char *in_p = argv[2], *out_p = argv[3];
        size_t cap = 0;
        const char *dylib = "system";
        if (argc >= 5) {
            /* argv[4] may be capacity or dylib; try numeric first */
            char *end = NULL;
            unsigned long long v = strtoull(argv[4], &end, 0);
            if (end && *end == '\0' && v > 0) cap = (size_t)v;
            else dylib = argv[4];
        }
        if (argc >= 6) dylib = argv[5];
        if (load_dylib(dylib)) return 1;
        size_t in_n = 0;
        uint8_t *in = read_file(in_p, &in_n);
        if (!in && in_n) return 1;
        if (cap == 0) {
            int nb = 0;
            size_t s = walk_sum(in, in_n, &nb);
            if (s > 0) cap = s;
            else cap = 256u * 1024u * 1024u;
            fprintf(stderr, "walk sum=%zu nblk=%d cap=%zu\n", s, nb, cap);
        }
        uint8_t *dst = (uint8_t *)malloc(cap ? cap : 1);
        if (!dst) { perror("malloc"); return 1; }
        size_t d = p_dec(dst, cap, in, in_n, NULL, COMPRESSION_LZMESH);
        fprintf(stderr, "dec in=%zu cap=%zu out=%zu dylib=%s\n", in_n, cap, d, dylib);
        int rc = 0;
        if (d > 0) rc = write_file(out_p, dst, d);
        else fprintf(stderr, "decode returned 0\n");
        free(in);
        free(dst);
        /* exit 0 even on decode-0 so callers can record verdict; emit marker */
        return rc;
    } else if (strcmp(argv[1], "scratch") == 0) {
        long sel = 0xE05;
        const char *dylib = "system";
        if (argc >= 3) {
            char *end = NULL;
            long v = strtol(argv[2], &end, 0);
            if (end && *end == '\0') {
                sel = v;
                if (argc >= 4) dylib = argv[3];
            } else {
                dylib = argv[2];
            }
        }
        if (load_dylib(dylib)) return 1;
        printf("sel=0x%lx enc_scratch=%zu dec_scratch=%zu dylib=%s\n",
               sel, p_encsz((compression_algorithm)sel), p_decsz((compression_algorithm)sel), dylib);
        return 0;
    } else if (strcmp(argv[1], "walk") == 0) {
        if (argc < 3) { usage(argv[0]); return 2; }
        size_t in_n = 0;
        uint8_t *in = read_file(argv[2], &in_n);
        if (!in && in_n) return 1;
        int nb = 0;
        size_t s = walk_sum(in, in_n, &nb);
        printf("in=%zu sum=%zu nblk=%d end_ok=%d\n", in_n, s, nb, (s > 0));
        /* detailed walk */
        size_t pos = 0;
        int bi = 0;
        while (pos < in_n) {
            uint8_t tag = in[pos];
            if (tag == 0xFF) { printf("blk%d END @%zu\n", bi, pos); break; }
            else if (tag == 0x00) {
                if (pos + 5 > in_n) { printf("trunc raw hdr\n"); break; }
                uint32_t ds = (uint32_t)in[pos+1] | ((uint32_t)in[pos+2] << 8) |
                              ((uint32_t)in[pos+3] << 16) | ((uint32_t)in[pos+4] << 24);
                printf("blk%d RAW @%zu ds=%u tot=%zu\n", bi, pos, ds, (size_t)5 + ds);
                pos += 5 + ds;
            } else if (tag == 0x01) {
                if (pos + 9 > in_n) { printf("trunc comp hdr\n"); break; }
                uint32_t ds = (uint32_t)in[pos+1] | ((uint32_t)in[pos+2] << 8) |
                              ((uint32_t)in[pos+3] << 16) | ((uint32_t)in[pos+4] << 24);
                uint16_t bo = (uint16_t)in[pos+5] | ((uint16_t)in[pos+6] << 8);
                uint16_t fo = (uint16_t)in[pos+7] | ((uint16_t)in[pos+8] << 8);
                printf("blk%d COMP @%zu ds=%u bo=%u fo=%u tot=%u\n", bi, pos, ds, bo, fo, (unsigned)fo + 10);
                if ((size_t)fo + 10 < 10) break;
                pos += (size_t)fo + 10;
            } else {
                printf("BADTAG 0x%02x @%zu\n", tag, pos);
                break;
            }
            bi++;
            if (bi > 100000) break;
        }
        free(in);
        return 0;
    }
    usage(argv[0]);
    return 2;
}
