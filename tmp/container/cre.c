/* cre.c — container/error black-box harness (own code, clean-room) */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

static void usage(const char *a0) {
    fprintf(stderr,
    "usage:\n"
    "  %s enc <in> <out>\n"
    "  %s dec <in> <out> [cap]\n"
    "  %s walk <enc> [orig_len]\n"
    "  %s info\n", a0, a0, a0, a0);
}

static uint8_t *readfile(const char *p, size_t *len) {
    FILE *f = fopen(p, "rb");
    if (!f) { perror(p); exit(1); }
    fseek(f, 0, SEEK_END); long n = ftell(f); fseek(f, 0, SEEK_SET);
    if (n < 0) n = 0;
    uint8_t *b = malloc(n ? n : 1);
    if (n && fread(b, 1, n, f) != (size_t)n) { perror("fread"); exit(1); }
    fclose(f); *len = n; return b;
}
static void writefile(const char *p, uint8_t *b, size_t n) {
    FILE *f = fopen(p, "wb");
    if (!f) { perror(p); exit(1); }
    if (n && fwrite(b, 1, n, f) != n) { perror("fwrite"); exit(1); }
    fclose(f);
}
static uint32_t u32le(uint8_t *p){ return (uint32_t)p[0]|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24); }
static uint16_t u16le(uint8_t *p){ return (uint16_t)p[0]|((uint16_t)p[1]<<8); }

int main(int argc, char **argv) {
    if (argc < 2) { usage(argv[0]); return 1; }
    if (!strcmp(argv[1], "info")) {
        printf("dec_scratch=%zu enc_scratch=%zu\n",
            compression_decode_scratch_buffer_size(COMPRESSION_LZMESH),
            compression_encode_scratch_buffer_size(COMPRESSION_LZMESH));
        return 0;
    }
    if (!strcmp(argv[1], "enc") && argc == 4) {
        size_t ilen; uint8_t *in = readfile(argv[2], &ilen);
        size_t ocap = ilen + 1024*1024 + 64;
        if (ocap < 1024) ocap = 1024;
        uint8_t *out = malloc(ocap);
        size_t e = compression_encode_buffer(out, ocap, in, ilen, NULL, COMPRESSION_LZMESH);
        printf("in=%zu enc=%zu\n", ilen, e);
        if (e > 0) writefile(argv[3], out, e);
        else fprintf(stderr, "encode returned 0\n");
        free(in); free(out);
        return 0;
    }
    if (!strcmp(argv[1], "dec") && (argc == 4 || argc == 5)) {
        size_t elen; uint8_t *enc = readfile(argv[2], &elen);
        size_t cap = 0;
        if (argc == 5) cap = strtoull(argv[4], 0, 0);
        else {
            /* default: try 64MB cap */
            cap = 64*1024*1024;
        }
        uint8_t *out = malloc(cap ? cap : 1);
        /* poison to detect prefix correctness */
        if (cap) memset(out, 0xCC, cap);
        size_t d = compression_decode_buffer(out, cap, enc, elen, NULL, COMPRESSION_LZMESH);
        printf("enc=%zu cap=%zu dec=%zu\n", elen, cap, d);
        if (d > 0 && d <= cap) writefile(argv[3], out, d);
        free(enc); free(out);
        return 0;
    }
    if (!strcmp(argv[1], "walk") && (argc == 3 || argc == 4)) {
        size_t elen; uint8_t *enc = readfile(argv[2], &elen);
        long orig = -1;
        if (argc == 4) orig = strtol(argv[3], 0, 0);
        size_t pos = 0; int bi = 0;
        uint64_t sum = 0;
        int ok = 1;
        while (1) {
            if (pos >= elen) { printf("walk: pos %zu >= elen %zu without terminator FAIL\n", pos, elen); ok=0; break; }
            uint8_t tag = enc[pos];
            if (tag == 0xFF) {
                printf("block %d @%zu: END terminator lands_final=%s trailing=%zu\n",
                    bi, pos, (pos == elen-1)?"yes":"NO", elen-1-pos);
                if (pos != elen-1) ok=0;
                pos++;
                break;
            } else if (tag == 0x00) {
                if (pos+5 > elen) { printf("block %d @%zu: raw truncated header FAIL\n", bi, pos); ok=0; break; }
                uint32_t ds = u32le(enc+pos+1);
                size_t blen = 5 + (size_t)ds;
                printf("block %d @%zu: RAW ds=%u blen=%zu end=%zu\n", bi, pos, ds, blen, pos+blen);
                if (ds == 0) { printf("  note: ds==0\n"); }
                if (pos+blen > elen) { printf("  overruns stream FAIL\n"); ok=0; break; }
                sum += ds; pos += blen; bi++;
            } else if (tag == 0x01) {
                if (pos+9 > elen) { printf("block %d @%zu: comp truncated header FAIL\n", bi, pos); ok=0; break; }
                uint32_t ds = u32le(enc+pos+1);
                uint16_t f0 = u16le(enc+pos+5);
                uint16_t f1 = u16le(enc+pos+7);
                size_t blen = (size_t)f1 + 10;
                printf("block %d @%zu: COMP ds=%u f0=%u f1=%u blen=%zu end=%zu\n", bi, pos, ds, f0, f1, blen, pos+blen);
                if (pos+blen > elen) { printf("  overruns stream FAIL\n"); ok=0; break; }
                sum += ds; pos += blen; bi++;
                if (bi > 100000) { printf("too many blocks, abort\n"); ok=0; break; }
            } else {
                printf("block %d @%zu: tag 0x%02x INVALID\n", bi, pos, tag);
                ok=0; break;
            }
            if (pos > elen) { ok=0; break; }
        }
        printf("walk: blocks=%d sum_ds=%llu elen=%zu consumed=%zu ok=%d", bi, (unsigned long long)sum, elen, pos, ok);
        if (orig >= 0) printf(" orig=%ld sum_match=%s", orig, (sum==(uint64_t)orig)?"yes":"NO");
        printf("\n");
        free(enc);
        return ok ? 0 : 2;
    }
    usage(argv[0]); return 1;
}
