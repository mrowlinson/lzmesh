#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifndef COMPRESSION_LZMESH
#define LZMESH_ALGO ((compression_algorithm)0xE05)
#else
#define LZMESH_ALGO COMPRESSION_LZMESH
#endif

static uint8_t *read_file(const char *path, size_t *len_out) {
    FILE *f = fopen(path, "rb");
    if (!f) { fprintf(stderr, "open fail %s\n", path); exit(1); }
    fseek(f, 0, SEEK_END);
    long n = ftell(f);
    fseek(f, 0, SEEK_SET);
    uint8_t *b = malloc(n > 0 ? (size_t)n : 1);
    if (n > 0 && fread(b, 1, (size_t)n, f) != (size_t)n) { fprintf(stderr, "read fail\n"); exit(1); }
    fclose(f);
    *len_out = (size_t)n;
    return b;
}

static uint32_t u32le(uint8_t *p) { return (uint32_t)p[0] | ((uint32_t)p[1] << 8) | ((uint32_t)p[2] << 16) | ((uint32_t)p[3] << 24); }
static uint32_t u16le(uint8_t *p) { return (uint32_t)p[0] | ((uint32_t)p[1] << 8); }

/* framing walk per S2.8: tag 00 -> 5+u32; 01 -> u16@+7 +10; ff -> end */
static int cmd_walk(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: walk streamfile\n"); return 1; }
    size_t len = 0;
    uint8_t *s = read_file(argv[1], &len);
    size_t pos = 0;
    unsigned long total_ds = 0;
    int nblocks = 0;
    while (pos < len) {
        uint8_t tag = s[pos];
        if (tag == 0xFF) {
            printf("END at %zu trailing=%zu total_ds=%lu nblocks=%d\n",
                   pos, len - pos - 1, total_ds, nblocks);
            free(s);
            return 0;
        } else if (tag == 0x00) {
            if (pos + 5 > len) { printf("TRUNC-RAW-HDR at %zu\n", pos); free(s); return 2; }
            uint32_t ds = u32le(s + pos + 1);
            printf("block%d raw pos=%zu ds=%u blen=%u\n", nblocks, pos, ds, 5 + ds);
            total_ds += ds;
            pos += 5 + ds;
            nblocks++;
        } else if (tag == 0x01) {
            if (pos + 9 > len) { printf("TRUNC-COMP-HDR at %zu\n", pos); free(s); return 2; }
            uint32_t ds = u32le(s + pos + 1);
            uint32_t bo = u16le(s + pos + 5);
            uint32_t fo = u16le(s + pos + 7);
            printf("block%d comp pos=%zu ds=%u boff=%u foff=%u blen=%u\n",
                   nblocks, pos, ds, bo, fo, fo + 10);
            total_ds += ds;
            pos += fo + 10;
            nblocks++;
        } else {
            printf("BADTAG 0x%02x at %zu\n", tag, pos);
            free(s);
            return 2;
        }
        if (pos > len) { printf("WALK-OVERRUN pos=%zu len=%zu\n", pos, len); free(s); return 2; }
    }
    printf("NO-END total_ds=%lu nblocks=%d\n", total_ds, nblocks);
    free(s);
    return 2;
}

static int cmd_enc(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: enc infile outfile\n"); return 1; }
    size_t ilen = 0;
    uint8_t *in = read_file(argv[1], &ilen);
    size_t ocap = ilen + 65536 + 16;
    uint8_t *out = malloc(ocap);
    size_t e = compression_encode_buffer(out, ocap, in, ilen, NULL, LZMESH_ALGO);
    printf("in=%zu enc=%zu\n", ilen, e);
    if (e > 0) {
        FILE *f = fopen(argv[2], "wb");
        fwrite(out, 1, e, f);
        fclose(f);
    }
    free(in);
    free(out);
    return e > 0 ? 0 : 1;
}

/* dec streamfile srclen cap [origfile] -> prints ret; with origfile also prefix-match info */
static int cmd_dec(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: dec streamfile srclen cap [origfile]\n"); return 1; }
    size_t flen = 0;
    uint8_t *s = read_file(argv[1], &flen);
    size_t srclen = strtoul(argv[2], NULL, 10);
    size_t cap = strtoul(argv[3], NULL, 10);
    if (srclen > flen) { fprintf(stderr, "srclen %zu > file %zu\n", srclen, flen); return 1; }
    uint8_t *dst = malloc(cap > 0 ? cap : 1);
    memset(dst, 0xA5, cap > 0 ? cap : 1);
    size_t r = compression_decode_buffer(dst, cap, s, srclen, NULL, LZMESH_ALGO);
    if (argc >= 5) {
        size_t olen = 0;
        uint8_t *o = read_file(argv[4], &olen);
        size_t cmp = r < olen ? r : olen;
        size_t firstbad = cmp;
        for (size_t i = 0; i < cmp; i++) {
            if (dst[i] != o[i]) { firstbad = i; break; }
        }
        /* count matching prefix length */
        size_t matchpre = 0;
        while (matchpre < cmp && dst[matchpre] == o[matchpre]) matchpre++;
        printf("ret=%zu match_pre=%zu/%zu\n", r, matchpre, cmp);
        free(o);
    } else {
        printf("ret=%zu\n", r);
    }
    free(s);
    free(dst);
    return 0;
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: {enc|walk|dec} ...\n"); return 1; }
    if (!strcmp(argv[1], "enc")) return cmd_enc(argc - 1, argv + 1);
    if (!strcmp(argv[1], "walk")) return cmd_walk(argc - 1, argv + 1);
    if (!strcmp(argv[1], "dec")) return cmd_dec(argc - 1, argv + 1);
    fprintf(stderr, "unknown cmd\n");
    return 1;
}
