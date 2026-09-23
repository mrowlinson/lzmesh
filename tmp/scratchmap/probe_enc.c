/* scratchmap probe_enc: generate pattern, encode with host libcompression.
 * re-derived harness, own code. usage:
 *   probe_enc <pattern> <n> <selector_hex> <out_enc_file>
 * patterns: runA, ab, period3, period8, period64, alpha4, alpha16, alpha256,
 *           lit1, lit2, lit3, match_D_L, textlike, zeros, randomish
 * match_D_L form: m:<dist>:<len>:<prefix> e.g. m:100:50:1000
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

static uint64_t lcg_state = 0x12345678ULL;
static uint32_t lcg_next(void) {
    lcg_state = lcg_state * 6364136223846793005ULL + 1442695040888963407ULL;
    return (uint32_t)(lcg_state >> 33);
}

static void fill_pattern(const char *pat, uint8_t *buf, size_t n) {
    if (strcmp(pat, "runA") == 0) { memset(buf, 'A', n); return; }
    if (strcmp(pat, "zeros") == 0) { memset(buf, 0, n); return; }
    if (strcmp(pat, "ab") == 0) { for (size_t i = 0; i < n; i++) buf[i] = (i & 1) ? 'B' : 'A'; return; }
    if (strcmp(pat, "period3") == 0) { const char *p = "ABC"; for (size_t i = 0; i < n; i++) buf[i] = p[i % 3]; return; }
    if (strcmp(pat, "period8") == 0) { for (size_t i = 0; i < n; i++) buf[i] = 'A' + (i % 8); return; }
    if (strcmp(pat, "period64") == 0) { for (size_t i = 0; i < n; i++) buf[i] = 'A' + (i % 64); return; }
    if (strcmp(pat, "alpha4") == 0) { for (size_t i = 0; i < n; i++) buf[i] = 'A' + (lcg_next() % 4); return; }
    if (strcmp(pat, "alpha16") == 0) { for (size_t i = 0; i < n; i++) buf[i] = lcg_next() % 16; return; }
    if (strcmp(pat, "alpha256") == 0) { for (size_t i = 0; i < n; i++) buf[i] = (uint8_t)lcg_next(); return; }
    if (strcmp(pat, "lit1") == 0) { if (n > 0) buf[0] = 'A'; for (size_t i = 1; i < n; i++) buf[i] = (uint8_t)(i & 0xFF); return; }
    if (strcmp(pat, "textlike") == 0) {
        const char *words[] = {"the ", "quick ", "brown ", "fox ", "jumps ", "over ", "lazy ", "dog. "};
        size_t pos = 0; int w = 0;
        while (pos < n) {
            const char *s = words[w % 8]; w++;
            /* vary slightly with lcg to avoid perfect regularity */
            for (const char *p = s; *p && pos < n; p++) {
                uint8_t c = (uint8_t)*p;
                if (lcg_next() % 37 == 0) c = 'A' + (lcg_next() % 26);
                buf[pos++] = c;
            }
        }
        return;
    }
    if (pat[0] == 'm' && pat[1] == ':') {
        /* m:<dist>:<len>:<prefix> : fill prefix with lcg bytes, then copy len from dist back, rest lcg */
        long dist = 0, len = 0, prefix = 0;
        sscanf(pat + 2, "%ld:%ld:%ld", &dist, &len, &prefix);
        for (size_t i = 0; i < n; i++) buf[i] = (uint8_t)lcg_next();
        if (prefix > 0 && (size_t)prefix < n && dist > 0 && (size_t)dist <= (size_t)prefix) {
            size_t avail = n - (size_t)prefix;
            size_t clen = (size_t)len < avail ? (size_t)len : avail;
            for (size_t i = 0; i < clen; i++) buf[prefix + i] = buf[prefix - dist + i];
        }
        return;
    }
    if (strcmp(pat, "skew") == 0) {
        /* 7/8 'A', 1/8 spread over 200 values -> wide skewed lit alphabet */
        for (size_t i = 0; i < n; i++) {
            uint32_t r = lcg_next();
            buf[i] = (r % 8 == 0) ? (uint8_t)(r % 200) : 'A';
        }
        return;
    }
    if (strcmp(pat, "skew2") == 0) {
        /* 15/16 common byte, 1/16 over 240 values */
        for (size_t i = 0; i < n; i++) {
            uint32_t r = lcg_next();
            buf[i] = (r % 16 == 0) ? (uint8_t)(r % 240) : 'Q';
        }
        return;
    }
    /* default: lcg bytes */
    for (size_t i = 0; i < n; i++) buf[i] = (uint8_t)lcg_next();
}

int main(int argc, char **argv) {
    if (argc != 5) {
        fprintf(stderr, "usage: %s <pattern> <n> <selector_hex> <out_enc>\n", argv[0]);
        return 2;
    }
    const char *pat = argv[1];
    size_t n = (size_t)strtoull(argv[2], NULL, 10);
    unsigned sel = (unsigned)strtoul(argv[3], NULL, 16);
    const char *outpath = argv[4];

    uint8_t *in = malloc(n ? n : 1);
    if (!in) { fprintf(stderr, "malloc in fail\n"); return 1; }
    fill_pattern(pat, in, n);

    size_t enc_cap = n + 1024 + 64;
    if (enc_cap < 1024) enc_cap = 1024;
    uint8_t *enc = malloc(enc_cap);
    if (!enc) { fprintf(stderr, "malloc enc fail\n"); return 1; }

    size_t e = compression_encode_buffer(enc, enc_cap, in, n, NULL, (compression_algorithm)sel);
    size_t dec_scratch = compression_decode_scratch_buffer_size((compression_algorithm)0xE05);
    size_t enc_scratch = compression_encode_scratch_buffer_size((compression_algorithm)0xE05);
    fprintf(stderr, "n=%zu sel=0x%x enc=%zu dec_scratch=%zu enc_scratch=%zu\n",
            n, sel, e, dec_scratch, enc_scratch);
    if (e == 0) {
        fprintf(stderr, "encode returned 0\n");
        return 3;
    }
    FILE *f = fopen(outpath, "wb");
    if (!f) { perror("fopen"); return 1; }
    if (fwrite(enc, 1, e, f) != e) { perror("fwrite"); return 1; }
    fclose(f);
    /* also write input for roundtrip check */
    {
        char inpath[1024];
        snprintf(inpath, sizeof inpath, "%s.in", outpath);
        FILE *g = fopen(inpath, "wb");
        if (g) { fwrite(in, 1, n, g); fclose(g); }
    }
    free(in); free(enc);
    return 0;
}
