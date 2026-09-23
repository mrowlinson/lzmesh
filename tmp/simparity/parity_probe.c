/* parity_probe.c — sim-vs-host LZMESH encoder parity (clean-room measurement).
 * Own probe, built twice: host (macOS) + sim (iOS simulator arm64).
 * Corpus generated deterministically in-process so both sides encode identical inputs.
 * Modes:
 *   table <sel>                    full corpus table: CASE id IN x ENC y SHA h RT m
 *   table3 <sel> <a> <b> <c>        subset table (selector spot-check)
 *   enc2file <sel> <id> <path>      encode case id, write bytes to path
 *   decfile <id> <path>             decode file with 0xE05, compare to gen(id)
 *   enchex <sel> <id>               print encoded bytes as hex (fallback transfer)
 *   dechex <id> <hex>               decode hex with 0xE05, compare to gen(id)
 *   info                           scratch sizes + selector probe
 * sel = hex like E05 or 0xE05. decode always uses 0xE05.
 */
#include <compression.h>
#include <CommonCrypto/CommonDigest.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

#define NCASES 25

static uint64_t xs_state;
static uint64_t xs_next(void) {
    uint64_t x = xs_state;
    x ^= x >> 12; x ^= x << 25; x ^= x >> 27;
    xs_state = x;
    return x * (uint64_t)0x2545F4914F6CDD1DULL;
}

/* deterministic text paragraph */
static const char *kText =
    "The quick brown fox jumps over the lazy dog. Pack my box with five dozen liquor jugs. "
    "How vexingly quick daft zebras jump! Sphinx of black quartz, judge my vow. "
    "LZMESH combines LZ77 with length-limited Huffman coding and a lazy match parser. "
    "An encoded buffer is a sequence of blocks terminated by an end-of-stream marker. ";

static unsigned char *gen_case(int id, size_t *out_len) {
    unsigned char *b = NULL;
    size_t n = 0;
    xs_state = (uint64_t)0x9E3779B97F4A7C15ULL ^ ((uint64_t)(id + 1) * (uint64_t)0x100 + 0x12345);
    switch (id) {
    case 0: n = 0; break;
    case 1: n = 1; break;
    case 2: n = 2; break;
    case 3: n = 21; break;
    case 4: n = 22; break;
    case 5: n = 1024; break;
    case 6: n = 1024; break;
    case 7: n = 1026; break;
    case 8: n = 1024; break;
    case 9: n = 1024; break;
    case 10: n = 1024; break;
    case 11: n = 1024; break;
    case 12: n = 4096; break;
    case 13: n = 1024; break;
    case 14: n = 4096; break;
    case 15: n = 4096; break;
    case 16: n = 4096; break;
    case 17: n = 4096; break;
    case 18: n = 4096; break;
    case 19: n = 10240; break;
    case 20: n = 16384; break;
    case 21: n = 32768; break;
    case 22: n = 65536; break;
    case 23: n = 100000; break;
    case 24: n = 200000; break;
    default: return NULL;
    }
    b = (unsigned char *)malloc(n ? n : 1);
    if (!b) return NULL;
    size_t tlen = strlen(kText);
    switch (id) {
    case 0: break;
    case 1: b[0] = 'A'; break;
    case 2: b[0] = 'A'; b[1] = 'B'; break;
    case 3: case 4: case 5: memset(b, 'A', n); break;
    case 6: for (size_t i = 0; i < n; i++) b[i] = (i & 1) ? 'B' : 'A'; break;
    case 7: { const char p[3] = {'A','B','C'}; for (size_t i = 0; i < n; i++) b[i] = p[i % 3]; break; }
    case 8: { const char p[4] = {'A','B','C','D'}; for (size_t i = 0; i < n; i++) b[i] = p[i % 4]; break; }
    case 9: for (size_t i = 0; i < n; i++) b[i] = (unsigned char)('0' + (i % 8)); break;
    case 10: for (size_t i = 0; i < n; i++) b[i] = (unsigned char)('a' + (i % 16)); break;
    case 11: for (size_t i = 0; i < n; i++) b[i] = (unsigned char)(i % 64); break;
    case 12: for (size_t i = 0; i < n; i++) b[i] = (unsigned char)kText[i % tlen]; break;
    case 13: for (size_t i = 0; i < n; i++) b[i] = (unsigned char)(i & 0xFF); break;
    case 14: for (size_t i = 0; i < n; i++) b[i] = (unsigned char)(xs_next() & 0xFF); break;
    case 15: for (size_t i = 0; i < n; i++) b[i] = (unsigned char)('0' + (xs_next() & 1)); break;
    case 16: for (size_t i = 0; i < n; i++) b[i] = (unsigned char)('A' + (xs_next() % 4)); break;
    case 17: memset(b, 0, n); break;
    case 18: memset(b, 0, n); for (size_t k = 0; k < 16; k++) b[(k * 251 + 7) % n] = (unsigned char)(0x41 + k); break;
    case 19: {
        /* 1K pattern, 8K gap, same 1K pattern (distance ~9K), rest zeros */
        for (size_t i = 0; i < 1024; i++) b[i] = (unsigned char)('A' + (xs_next() % 26));
        memset(b + 1024, 0, 8192);
        memcpy(b + 9216, b, 1024);
        break;
    }
    case 20: case 21: case 22: case 23: case 24: {
        /* mixed: 70% text-like, 30% random bytes; plus periodic repeats */
        for (size_t i = 0; i < n; i++) {
            uint64_t r = xs_next();
            if ((r % 100) < 70) b[i] = (unsigned char)kText[(i + (r >> 8)) % tlen];
            else b[i] = (unsigned char)(r >> 16);
        }
        /* plant 3 repeats to exercise matches at distance */
        if (n > 12000) {
            memcpy(b + n/2, b, 2048);
            memcpy(b + n - 4096, b + 1024, 2048);
        }
        break;
    }
    }
    *out_len = n;
    return b;
}

static void sha_hex(const unsigned char *d, size_t n, char out[65]) {
    unsigned char h[CC_SHA256_DIGEST_LENGTH];
    CC_SHA256(d ? d : (const void *)"", (CC_LONG)n, h);
    for (int i = 0; i < CC_SHA256_DIGEST_LENGTH; i++) sprintf(out + 2*i, "%02x", h[i]);
    out[64] = 0;
}

static unsigned int parse_sel(const char *s) {
    if (s[0] == '0' && (s[1] == 'x' || s[1] == 'X')) s += 2;
    return (unsigned int)strtoul(s, NULL, 16);
}

static size_t do_encode(const unsigned char *in, size_t n, unsigned char *enc, size_t enc_cap, unsigned int sel) {
    return compression_encode_buffer(enc, enc_cap, in, n, NULL, (compression_algorithm)sel);
}
static size_t do_decode(unsigned char *dst, size_t cap, const unsigned char *src, size_t ns) {
    return compression_decode_buffer(dst, cap, src, ns, NULL, COMPRESSION_LZMESH);
}

static int one_row(int id, unsigned int sel) {
    size_t n = 0;
    unsigned char *in = gen_case(id, &n);
    if (!in && id >= 0) { printf("CASE %02d GENFAIL\n", id); return 1; }
    size_t cap = n + 1024;
    if (cap < 1024) cap = 1024;
    unsigned char *enc = malloc(cap);
    unsigned char *dec = malloc(n ? n : 1);
    if (!enc || !dec) { printf("CASE %02d NOMEM\n", id); free(in); return 1; }
    size_t e = do_encode(in, n, enc, cap, sel);
    char sh[65]; sh[0] = 0;
    int rt = 0;
    size_t d = 0;
    if (e > 0) {
        sha_hex(enc, e, sh);
        d = do_decode(dec, n, enc, e);
        rt = (d == n && (n == 0 || memcmp(in, dec, n) == 0)) ? 1 : 0;
    } else {
        strcpy(sh, "ENCODE0");
    }
    printf("CASE %02d IN %7zu ENC %7zu SHA %s RT %d DEC %zu\n", id, n, e, sh, rt, d);
    free(in); free(enc); free(dec);
    return 0;
}

static int cmd_enc2file(unsigned int sel, int id, const char *path) {
    size_t n = 0;
    unsigned char *in = gen_case(id, &n);
    if (!in) { printf("ENC2FILE %d GENFAIL\n", id); return 1; }
    size_t cap = n + 1024;
    if (cap < 1024) cap = 1024;
    unsigned char *enc = malloc(cap);
    size_t e = do_encode(in, n, enc, cap, sel);
    if (e == 0) { printf("ENC2FILE %02d SEL %X ENC0\n", id, sel); free(in); free(enc); return 1; }
    FILE *f = fopen(path, "wb");
    if (!f) { printf("ENC2FILE %02d OPENFAIL %s\n", id, path); free(in); free(enc); return 1; }
    size_t w = fwrite(enc, 1, e, f);
    fclose(f);
    char sh[65]; sha_hex(enc, e, sh);
    printf("WROTE %02d SEL %X IN %zu ENC %zu SHA %s PATH %s %s\n",
           id, sel, n, e, sh, path, (w == e) ? "OK" : "SHORT");
    free(in); free(enc);
    return (w == e) ? 0 : 1;
}

static int cmd_decfile(int id, const char *path) {
    FILE *f = fopen(path, "rb");
    if (!f) { printf("DECFILE %02d OPENFAIL %s\n", id, path); return 1; }
    fseek(f, 0, SEEK_END); long sz = ftell(f); fseek(f, 0, SEEK_SET);
    if (sz < 0) { fclose(f); printf("DECFILE %02d FTELLFAIL\n", id); return 1; }
    unsigned char *enc = malloc((size_t)sz ? (size_t)sz : 1);
    size_t r = fread(enc, 1, (size_t)sz, f);
    fclose(f);
    if (r != (size_t)sz) { printf("DECFILE %02d SHORTREAD\n", id); free(enc); return 1; }
    size_t n = 0;
    unsigned char *in = gen_case(id, &n);
    unsigned char *dec = malloc(n ? n : 1);
    size_t d = do_decode(dec, n, enc, (size_t)sz);
    int m = (d == n && (n == 0 || memcmp(in, dec, n) == 0)) ? 1 : 0;
    char shE[65], shD[65];
    sha_hex(enc, (size_t)sz, shE);
    sha_hex(dec, d, shD);
    printf("DECFILE %02d FILE %s ENC %ld ESHA %s DEC %zu DSHA %s EXP %zu MATCH %d\n",
           id, path, sz, shE, d, shD, n, m);
    free(enc); free(in); free(dec);
    return m ? 0 : 1;
}

static void print_hex(const unsigned char *d, size_t n) {
    for (size_t i = 0; i < n; i++) printf("%02x", d[i]);
    printf("\n");
}

static int cmd_enchex(unsigned int sel, int id) {
    size_t n = 0;
    unsigned char *in = gen_case(id, &n);
    size_t cap = n + 1024; if (cap < 1024) cap = 1024;
    unsigned char *enc = malloc(cap);
    size_t e = do_encode(in, n, enc, cap, sel);
    if (e == 0) { printf("ENCHEX %02d ENC0\n", id); free(in); free(enc); return 1; }
    printf("ENCHEX %02d SEL %X IN %zu ENC %zu HEX ", id, sel, n, e);
    print_hex(enc, e);
    free(in); free(enc);
    return 0;
}

static int hex_to_bytes(const char *h, unsigned char **out, size_t *outn) {
    size_t L = strlen(h);
    while (L > 0 && (h[L-1] == '\n' || h[L-1] == '\r' || h[L-1] == ' ')) L--;
    if (L % 2) return 1;
    size_t n = L / 2;
    unsigned char *b = malloc(n ? n : 1);
    for (size_t i = 0; i < n; i++) {
        unsigned int v = 0;
        if (sscanf(h + 2*i, "%02x", &v) != 1) { free(b); return 1; }
        b[i] = (unsigned char)v;
    }
    *out = b; *outn = n;
    return 0;
}

static int cmd_dechex(int id, const char *hex) {
    unsigned char *enc = NULL; size_t en = 0;
    if (hex_to_bytes(hex, &enc, &en)) { printf("DECHEX %02d HEXFAIL\n", id); return 1; }
    size_t n = 0;
    unsigned char *in = gen_case(id, &n);
    unsigned char *dec = malloc(n ? n : 1);
    size_t d = do_decode(dec, n, enc, en);
    int m = (d == n && (n == 0 || memcmp(in, dec, n) == 0)) ? 1 : 0;
    printf("DECHEX %02d ENC %zu DEC %zu EXP %zu MATCH %d\n", id, en, d, n, m);
    free(enc); free(in); free(dec);
    return m ? 0 : 1;
}

int main(int argc, char **argv) {
    if (argc < 2) {
        fprintf(stderr, "usage: %s table|table3|enc2file|decfile|enchex|dechex|info ...\n", argv[0]);
        return 2;
    }
    if (strcmp(argv[1], "info") == 0) {
        size_t ds = compression_decode_scratch_buffer_size(COMPRESSION_LZMESH);
        size_t es = compression_encode_scratch_buffer_size(COMPRESSION_LZMESH);
        printf("INFO dec_scratch=%zu enc_scratch=%zu\n", ds, es);
        /* selector probe on 64B run */
        unsigned char in[64], enc[256];
        memset(in, 'A', sizeof in);
        unsigned int sels[] = {0xE00,0xE01,0xE05,0xE09};
        for (int i = 0; i < 4; i++) {
            size_t e = do_encode(in, sizeof in, enc, sizeof enc, sels[i]);
            printf("INFO sel=%X enc=%zu\n", sels[i], e);
        }
        return 0;
    } else if (strcmp(argv[1], "table") == 0 && argc == 3) {
        unsigned int sel = parse_sel(argv[2]);
        for (int id = 0; id < NCASES; id++) one_row(id, sel);
        return 0;
    } else if (strcmp(argv[1], "table3") == 0 && argc == 6) {
        unsigned int sel = parse_sel(argv[2]);
        one_row(atoi(argv[3]), sel);
        one_row(atoi(argv[4]), sel);
        one_row(atoi(argv[5]), sel);
        return 0;
    } else if (strcmp(argv[1], "enc2file") == 0 && argc == 5) {
        return cmd_enc2file(parse_sel(argv[2]), atoi(argv[3]), argv[4]);
    } else if (strcmp(argv[1], "decfile") == 0 && argc == 4) {
        return cmd_decfile(atoi(argv[2]), argv[3]);
    } else if (strcmp(argv[1], "enchex") == 0 && argc == 4) {
        return cmd_enchex(parse_sel(argv[2]), atoi(argv[3]));
    } else if (strcmp(argv[1], "dechex") == 0 && argc == 4) {
        return cmd_dechex(atoi(argv[2]), argv[3]);
    }
    fprintf(stderr, "bad args\n");
    return 2;
}
