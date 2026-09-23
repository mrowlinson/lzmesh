/* rep3src probe: own harness for encode/decode + hunt-input gen. -O0 -g. */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

static uint8_t *readfile(const char *p, size_t *n) {
    FILE *f = fopen(p, "rb");
    if (!f) { perror(p); exit(1); }
    fseek(f, 0, SEEK_END);
    long s = ftell(f);
    fseek(f, 0, SEEK_SET);
    uint8_t *b = malloc(s ? s : 1);
    if (s && fread(b, 1, s, f) != (size_t)s) { perror("read"); exit(1); }
    fclose(f);
    *n = s;
    return b;
}
static void writefile(const char *p, uint8_t *b, size_t n) {
    FILE *f = fopen(p, "wb");
    if (!f) { perror(p); exit(1); }
    if (n && fwrite(b, 1, n, f) != n) { perror("write"); exit(1); }
    fclose(f);
}

/* deterministic filler: xorshift32 stream (incompressible-ish, reproducible) */
static uint32_t xs = 0x12345678;
static uint8_t xr(void) {
    xs ^= xs << 13; xs ^= xs >> 17; xs ^= xs << 5;
    return (uint8_t)(xs >> 24);
}

/* rot: R0 C R1 C R2 C R3 C R4 C R5 C with R5=R1 -> 6th C at D1 (slot3 test).
   C = 128B fixed unique chunk. sizes: 512,1024,1536,2048,2560,1024. */
static void gen_rot(const char *p) {
    static const size_t R[6] = {512, 1024, 1536, 2048, 2560, 1024};
    uint8_t C[128];
    for (int i = 0; i < 128; i++) C[i] = (uint8_t)((i * 37 + 11) & 0xFF);
    FILE *f = fopen(p, "wb");
    if (!f) { perror(p); exit(1); }
    xs = 0x12345678;
    for (int k = 0; k < 6; k++) {
        for (size_t i = 0; i < R[k]; i++) fputc(xr(), f);
        fwrite(C, 1, 128, f);
    }
    fclose(f);
    fprintf(stderr, "rot: total=%zu\n",
            (size_t)(512 + 1024 + 1536 + 2048 + 2560 + 1024 + 6 * 128));
}

static void gen_run(const char *p, size_t n, int per) {
    FILE *f = fopen(p, "wb");
    if (!f) { perror(p); exit(1); }
    for (size_t i = 0; i < n; i++) {
        if (per == 1) fputc('A', f);
        else if (per == 2) fputc((i & 1) ? 'B' : 'A', f);
        else fputc('A' + (i % per), f);
    }
    fclose(f);
}

static void gen_rand(const char *p, size_t n) {
    FILE *f = fopen(p, "wb");
    if (!f) { perror(p); exit(1); }
    xs = 0xDEADBEEF;
    for (size_t i = 0; i < n; i++) fputc(xr(), f);
    fclose(f);
}

/* S3.13 vector (allowed docs/02): A*16777216 -> 27B. + rep3 variant (tok 0x07->0x1F). */
static const uint8_t s313[27] = {
    0x01, 0x00, 0x00, 0x00, 0x01, 0x10, 0x00, 0x10, 0x00, 0x41, 0x07,
    0xff, 0xf6, 0xff, 0xff, 0x00, 0x09, 0x00, 0x01, 0x00, 0x05, 0x00,
    0x01, 0x00, 0x00, 0x00, 0xff
};

int main(int argc, char **argv) {
    if (argc < 2) {
        fprintf(stderr, "usage: probe enc L in out | dec in out cap | gen rot|runN|abab|randN out | s313 out | s313r3 out\n");
        return 2;
    }
    if (!strcmp(argv[1], "enc") && argc == 5) {
        int L = atoi(argv[2]);
        compression_algorithm sel;
        if (L == 0) sel = 0xE00; else if (L == 1) sel = 0xE01;
        else if (L == 5) sel = COMPRESSION_LZMESH; else if (L == 9) sel = 0xE09;
        else { fprintf(stderr, "bad level\n"); return 2; }
        size_t n; uint8_t *in = readfile(argv[3], &n);
        size_t cap = n + 1024;
        uint8_t *out = malloc(cap);
        size_t es = compression_encode_buffer(out, cap, in, n, NULL, sel);
        fprintf(stderr, "enc L=%d in=%zu out=%zu enc_scratch=%zu dec_scratch=%zu\n",
                L, n, es, compression_encode_scratch_buffer_size(sel),
                compression_decode_scratch_buffer_size(sel));
        if (es) writefile(argv[4], out, es);
        return 0;
    }
    if (!strcmp(argv[1], "dec") && argc == 5) {
        size_t n; uint8_t *in = readfile(argv[2], &n);
        size_t cap = strtoul(argv[4], 0, 0);
        uint8_t *out = malloc(cap ? cap : 1);
        memset(out, 0xAA, cap);
        size_t d = compression_decode_buffer(out, cap, in, n, NULL, COMPRESSION_LZMESH);
        fprintf(stderr, "dec in=%zu cap=%zu out=%zu\n", n, cap, d);
        if (d) writefile(argv[3], out, d);
        return 0;
    }
    if (!strcmp(argv[1], "gen") && argc == 4) {
        if (!strcmp(argv[2], "rot")) gen_rot(argv[3]);
        else if (!strncmp(argv[2], "run", 3)) gen_run(argv[3], strtoul(argv[2] + 3, 0, 0), 1);
        else if (!strcmp(argv[2], "abab")) gen_run(argv[3], 20000, 2);
        else if (!strncmp(argv[2], "rand", 4)) gen_rand(argv[3], strtoul(argv[2] + 4, 0, 0));
        else { fprintf(stderr, "bad gen\n"); return 2; }
        return 0;
    }
    if (!strcmp(argv[1], "s313") && argc == 3) { writefile(argv[2], (uint8_t *)s313, 27); return 0; }
    if (!strcmp(argv[1], "s313r3") && argc == 3) {
        uint8_t v[27];
        memcpy(v, s313, 27);
        v[10] = 0x1F; /* rep0 -> rep3 (lit0,new0,rep3,len-esc7) */
        writefile(argv[2], v, 27);
        return 0;
    }
    fprintf(stderr, "bad args\n");
    return 2;
}
