/* encprobe — deployenc harness, host + sim.
 * build host: xcrun clang -O2 -o bin/encprobe-host src/encprobe.c -lcompression
 * build sim26: xcrun clang -O2 -sdk iphonesimulator -target arm64-apple-ios26.5-simulator -o bin/encprobe-sim src/encprobe.c -lcompression
 * run sim: xcrun simctl spawn <UDID> <abs-bin> <args...>
 * Apple API only. No third-party code.
 */
#include <compression.h>
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/stat.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

static void hexhead(const uint8_t *b, size_t n, size_t max) {
    size_t m = n < max ? n : max;
    for (size_t i = 0; i < m; i++) {
        printf("%02x", b[i]);
        if (i + 1 < m) printf(" ");
    }
    if (n > m) printf(" ...");
    printf("\n");
}

static uint8_t *readfile(const char *p, size_t *out_n) {
    FILE *f = fopen(p, "rb");
    if (!f) { printf("OPEN-FAIL %s\n", p); return NULL; }
    struct stat st;
    if (fstat(fileno(f), &st) != 0) { fclose(f); return NULL; }
    size_t n = (size_t)st.st_size;
    uint8_t *b = (uint8_t *)malloc(n ? n : 1);
    if (!b) { fclose(f); return NULL; }
    size_t r = fread(b, 1, n, f);
    fclose(f);
    *out_n = r;
    return b;
}

static int writefile(const char *p, const uint8_t *b, size_t n) {
    FILE *f = fopen(p, "wb");
    if (!f) { printf("WRITE-FAIL %s\n", p); return -1; }
    size_t w = fwrite(b, 1, n, f);
    fclose(f);
    return w == n ? 0 : -1;
}

static int cmd_scr(int argc, char **argv) {
    /* scr <alghex> [<alghex>...] */
    if (argc < 3) { printf("usage: scr <alghex>...\n"); return 2; }
    for (int i = 2; i < argc; i++) {
        unsigned long a = strtoul(argv[i], NULL, 0);
        compression_algorithm alg = (compression_algorithm)a;
        size_t sd = compression_decode_scratch_buffer_size(alg);
        size_t se = compression_encode_scratch_buffer_size(alg);
        printf("SCR alg=0x%lX sdec=%zu senc=%zu\n", a, sd, se);
    }
    return 0;
}

static int cmd_enc(int argc, char **argv) {
    /* enc <alghex> <infile> <outfile> */
    if (argc < 5) { printf("usage: enc <alghex> <infile> <outfile>\n"); return 2; }
    unsigned long a = strtoul(argv[2], NULL, 0);
    compression_algorithm alg = (compression_algorithm)a;
    size_t in_n = 0;
    uint8_t *in = readfile(argv[3], &in_n);
    if (!in) return 1;
    size_t out_cap = in_n + 1024 + 16;
    if (out_cap < 1024) out_cap = 1024;
    /* empty input: still give 64B */
    if (in_n == 0) out_cap = 64;
    uint8_t *out = (uint8_t *)malloc(out_cap);
    if (!out) { free(in); return 1; }
    size_t rc = compression_encode_buffer(out, out_cap, in, in_n, NULL, alg);
    printf("ENC alg=0x%lX in=%zu cap=%zu rc=%zu\n", a, in_n, out_cap, rc);
    if (rc > 0 && rc <= out_cap) {
        printf("HEAD ");
        hexhead(out, rc, 32);
        if (writefile(argv[4], out, rc) != 0) { free(in); free(out); return 1; }
    } else if (rc == 0) {
        printf("ENC-FAIL rc=0\n");
    } else {
        printf("ENC-OVERFLOW rc=%zu cap=%zu\n", rc, out_cap);
    }
    free(in); free(out);
    return 0;
}

static int cmd_dec(int argc, char **argv) {
    /* dec <alghex> <infile> <outfile> <dstcap> */
    if (argc < 6) { printf("usage: dec <alghex> <infile> <outfile> <dstcap>\n"); return 2; }
    unsigned long a = strtoul(argv[2], NULL, 0);
    compression_algorithm alg = (compression_algorithm)a;
    size_t cap = (size_t)strtoul(argv[5], NULL, 0);
    size_t in_n = 0;
    uint8_t *in = readfile(argv[3], &in_n);
    if (!in) return 1;
    if (cap == 0) cap = 1;
    uint8_t *out = (uint8_t *)malloc(cap);
    if (!out) { free(in); return 1; }
    size_t rc = compression_decode_buffer(out, cap, in, in_n, NULL, alg);
    printf("DEC alg=0x%lX in=%zu cap=%zu rc=%zu\n", a, in_n, cap, rc);
    if (rc > 0 && rc <= cap) {
        printf("HEAD ");
        hexhead(out, rc, 32);
        if (writefile(argv[4], out, rc) != 0) { free(in); free(out); return 1; }
    } else if (rc == 0) {
        printf("DEC-FAIL rc=0\n");
    } else {
        printf("DEC-OVERFLOW rc=%zu cap=%zu\n", rc, cap);
    }
    free(in); free(out);
    return 0;
}

static int cmd_cmp(int argc, char **argv) {
    /* cmp <file1> <file2> */
    if (argc < 4) { printf("usage: cmp <f1> <f2>\n"); return 2; }
    size_t n1 = 0, n2 = 0;
    uint8_t *b1 = readfile(argv[2], &n1);
    uint8_t *b2 = readfile(argv[3], &n2);
    if (!b1 || !b2) { free(b1); free(b2); return 1; }
    if (n1 != n2) {
        printf("DIFF sizes %zu vs %zu\n", n1, n2);
        size_t m = n1 < n2 ? n1 : n2;
        size_t i = 0;
        while (i < m && b1[i] == b2[i]) i++;
        if (i < m) printf("firstdiff @%zu: %02x vs %02x\n", i, b1[i], b2[i]);
        else printf("prefix-match len %zu, tail extra\n", m);
        free(b1); free(b2);
        return 0;
    }
    for (size_t i = 0; i < n1; i++) {
        if (b1[i] != b2[i]) {
            printf("DIFF same-size %zu firstdiff @%zu: %02x vs %02x\n", n1, i, b1[i], b2[i]);
            free(b1); free(b2);
            return 0;
        }
    }
    printf("MATCH size %zu\n", n1);
    free(b1); free(b2);
    return 0;
}

static int cmd_hex(int argc, char **argv) {
    /* hex <file> [n] */
    if (argc < 3) { printf("usage: hex <file> [n]\n"); return 2; }
    size_t n = 0;
    uint8_t *b = readfile(argv[2], &n);
    if (!b) return 1;
    size_t m = 64;
    if (argc >= 4) m = (size_t)strtoul(argv[3], NULL, 0);
    printf("HEX %s size=%zu\n", argv[2], m < n ? m : n);
    hexhead(b, n, m);
    free(b);
    return 0;
}

static int cmd_dlsym(int argc, char **argv) {
    /* dlsym <sym> [...] */
    if (argc < 3) { printf("usage: dlsym <sym>...\n"); return 2; }
    for (int i = 2; i < argc; i++) {
        void *p = dlsym(RTLD_DEFAULT, argv[i]);
        printf("DLSYM %s %s\n", argv[i], p ? "PRESENT" : "NULL");
    }
    return 0;
}

static int cmd_walk(int argc, char **argv) {
    /* walk <file> : S2.8 block walk */
    if (argc < 3) { printf("usage: walk <file>\n"); return 2; }
    size_t n = 0;
    uint8_t *b = readfile(argv[2], &n);
    if (!b) return 1;
    size_t pos = 0;
    size_t total_dec = 0;
    int nblocks = 0;
    while (pos < n) {
        uint8_t tag = b[pos];
        if (tag == 0xFF) {
            printf("WALK blocks=%d total_dec=%zu endpos=%zu size=%zu trailing=%zu\n",
                   nblocks, total_dec, pos, n, n - pos - 1);
            free(b);
            return 0;
        } else if (tag == 0x00) {
            if (pos + 5 > n) { printf("WALK-TRUNC raw-hdr @%zu\n", pos); free(b); return 0; }
            uint32_t ds = (uint32_t)b[pos+1] | ((uint32_t)b[pos+2] << 8) |
                          ((uint32_t)b[pos+3] << 16) | ((uint32_t)b[pos+4] << 24);
            printf("WALK blk%d raw @%zu dec=%u\n", nblocks, pos, ds);
            total_dec += ds;
            pos += 5 + ds;
            nblocks++;
        } else if (tag == 0x01) {
            if (pos + 9 > n) { printf("WALK-TRUNC comp-hdr @%zu\n", pos); free(b); return 0; }
            uint32_t ds = (uint32_t)b[pos+1] | ((uint32_t)b[pos+2] << 8) |
                          ((uint32_t)b[pos+3] << 16) | ((uint32_t)b[pos+4] << 24);
            uint16_t fo = (uint16_t)b[pos+7] | ((uint16_t)b[pos+8] << 8);
            printf("WALK blk%d comp @%zu dec=%u fo=%u\n", nblocks, pos, ds, fo);
            total_dec += ds;
            pos += (size_t)fo + 10;
            nblocks++;
        } else {
            printf("WALK-BADTAG 0x%02x @%zu blocks=%d total=%zu\n", tag, pos, nblocks, total_dec);
            free(b);
            return 0;
        }
        if (nblocks > 100000) { printf("WALK-TOOMANY\n"); free(b); return 0; }
    }
    printf("WALK-NOEND blocks=%d total=%zu size=%zu\n", nblocks, total_dec, n);
    free(b);
    return 0;
}

static int cmd_selftest(int argc, char **argv) {
    (void)argc; (void)argv;
#ifdef COMPRESSION_LZMESH
    printf("COMPILE COMPRESSION_LZMESH defined=%d\n", (int)COMPRESSION_LZMESH);
#else
    printf("COMPILE COMPRESSION_LZMESH undef\n");
#endif
    printf("SELFTEST host build ok\n");
    return 0;
}

int main(int argc, char **argv) {
    if (argc < 2) {
        printf("usage: encprobe <scr|enc|dec|cmp|hex|dlsym|walk|selftest> ...\n");
        return 2;
    }
    if (strcmp(argv[1], "scr") == 0) return cmd_scr(argc, argv);
    if (strcmp(argv[1], "enc") == 0) return cmd_enc(argc, argv);
    if (strcmp(argv[1], "dec") == 0) return cmd_dec(argc, argv);
    if (strcmp(argv[1], "cmp") == 0) return cmd_cmp(argc, argv);
    if (strcmp(argv[1], "hex") == 0) return cmd_hex(argc, argv);
    if (strcmp(argv[1], "dlsym") == 0) return cmd_dlsym(argc, argv);
    if (strcmp(argv[1], "walk") == 0) return cmd_walk(argc, argv);
    if (strcmp(argv[1], "selftest") == 0) return cmd_selftest(argc, argv);
    printf("unknown cmd %s\n", argv[1]);
    return 2;
}
