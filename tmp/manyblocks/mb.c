/* mb.c — many-blocks robustness probes against live host LZMESH codec.
 * Own C harness. Framing walk implemented from spec S2.8 (tag walk).
 * Build: xcrun clang -O2 -o mb mb.c -lcompression
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/time.h>

#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

static uint64_t now_us(void) {
    struct timeval tv;
    gettimeofday(&tv, NULL);
    return (uint64_t)tv.tv_sec * 1000000u + (uint64_t)tv.tv_usec;
}

static uint32_t u32le(const uint8_t *p) {
    return (uint32_t)p[0] | ((uint32_t)p[1] << 8) |
           ((uint32_t)p[2] << 16) | ((uint32_t)p[3] << 24);
}
static uint16_t u16le(const uint8_t *p) {
    return (uint16_t)p[0] | ((uint16_t)p[1] << 8);
}

/* Framing walk. Returns 0 ok. Fills nblocks, sum_dec, endpos, nraw, ncomp. */
static int walk(const uint8_t *s, size_t n, size_t *nblocks, size_t *sum_dec,
                size_t *endpos, size_t *nraw, size_t *ncomp) {
    size_t pos = 0, nb = 0, sum = 0, nr = 0, nc = 0;
    for (;;) {
        if (pos >= n) return -1; /* ran off end, no terminator */
        uint8_t tag = s[pos];
        if (tag == 0xFF) {
            *nblocks = nb; *sum_dec = sum; *endpos = pos;
            *nraw = nr; *ncomp = nc;
            return 0;
        } else if (tag == 0x00) {
            if (pos + 5 > n) return -2;
            uint32_t ds = u32le(s + pos + 1);
            nr++; nb++; sum += ds;
            pos += 5 + ds;
        } else if (tag == 0x01) {
            if (pos + 9 > n) return -3;
            uint32_t ds = u32le(s + pos + 1);
            uint16_t fo = u16le(s + pos + 7);
            nc++; nb++; sum += ds;
            pos += (size_t)fo + 10;
        } else {
            return -4; /* bad tag */
        }
        if (nb > 100000000) return -5;
    }
}

/* deterministic PRNG */
static uint64_t rng_state = 0x12345678ULL;
static uint32_t rnd(void) {
    rng_state ^= rng_state << 13;
    rng_state ^= rng_state >> 7;
    rng_state ^= rng_state << 17;
    return (uint32_t)(rng_state >> 32);
}

/* patterns: 0=zeros 1=text-ish 2=random 3=period16 4=alpha16 */
static void gen(uint8_t *b, size_t n, int pat, uint64_t seed) {
    rng_state = seed ? seed : 0x12345678ULL;
    static const char *words[] = {"the ", "quick ", "brown ", "fox ", "jumps ",
        "over ", "lazy ", "dog. ", "lorem ", "ipsum ", "dolor ", "sit ", "amet "};
    size_t i = 0;
    if (pat == 0) { memset(b, 'A', n); return; }
    if (pat == 2) { for (i = 0; i < n; i++) b[i] = (uint8_t)rnd(); return; }
    if (pat == 3) { for (i = 0; i < n; i++) b[i] = (uint8_t)('a' + (i % 16)); return; }
    if (pat == 4) { for (i = 0; i < n; i++) b[i] = (uint8_t)rnd() % 16; return; }
    /* text-ish */
    while (i < n) {
        const char *w = words[rnd() % 13];
        size_t wl = strlen(w);
        if (i + wl > n) wl = n - i;
        memcpy(b + i, w, wl);
        i += wl;
    }
}

static size_t enc(const uint8_t *in, size_t inn, uint8_t *out, size_t outn) {
    return compression_encode_buffer(out, outn, in, inn, NULL, COMPRESSION_LZMESH);
}
static size_t dec(const uint8_t *in, size_t inn, uint8_t *out, size_t outn) {
    return compression_decode_buffer(out, outn, in, inn, NULL, COMPRESSION_LZMESH);
}

/* cmd: walkfile <path> */
static int cmd_walkfile(const char *path) {
    FILE *f = fopen(path, "rb");
    if (!f) { perror("fopen"); return 1; }
    fseek(f, 0, SEEK_END);
    long n = ftell(f);
    fseek(f, 0, SEEK_SET);
    uint8_t *b = malloc(n);
    if (fread(b, 1, n, f) != (size_t)n) { perror("fread"); return 1; }
    fclose(f);
    size_t nb, sum, end, nr, nc;
    int rc = walk(b, n, &nb, &sum, &end, &nr, &nc);
    printf("walk %s: rc=%d size=%ld blocks=%zu raw=%zu comp=%zu sumdec=%zu endpos=%zu trail=%ld\n",
           path, rc, n, nb, sum, end, nr, nc, rc == 0 ? (long)(n - 1 - end) : -1L);
    free(b);
    return 0;
}

/* cmd: encinfo <size> <pat> [seed] — encode one input, report + walk */
static int cmd_encinfo(size_t size, int pat, uint64_t seed) {
    uint8_t *in = malloc(size ? size : 1);
    size_t cap = size + 1024;
    uint8_t *out = malloc(cap);
    gen(in, size, pat, seed);
    size_t e = enc(in, size, out, cap);
    size_t nb = 0, sum = 0, end = 0, nr = 0, nc = 0;
    int rc = -9;
    if (e > 0) rc = walk(out, e, &nb, &sum, &end, &nr, &nc);
    printf("encinfo size=%zu pat=%d seed=%llu -> enc=%zu walkrc=%d blocks=%zu raw=%zu comp=%zu sumdec=%zu endpos=%zu\n",
           size, pat, (unsigned long long)seed, e, rc, nb, nr, nc, sum, end);
    /* decode check */
    uint8_t *d = malloc(size ? size : 1);
    size_t dd = e ? dec(out, e, d, size) : 0;
    int match = (dd == size && (size == 0 || memcmp(in, d, size) == 0));
    printf("  decode=%zu match=%d\n", dd, match);
    free(in); free(out); free(d);
    return 0;
}

/* Build one verified single-block Apple stream body (no ff). Returns body len or 0. */
static size_t one_block_body(uint8_t *in, size_t inn, uint8_t *body, size_t bcap,
                             int *is_raw, size_t *out_decsz) {
    size_t cap = inn + 1024;
    uint8_t *tmp = malloc(cap);
    size_t e = enc(in, inn, tmp, cap);
    size_t ok = 0;
    if (e > 0) {
        size_t nb, sum, end, nr, nc;
        if (walk(tmp, e, &nb, &sum, &end, &nr, &nc) == 0 && nb == 1 &&
            end == e - 1 && sum == inn && e - 1 <= bcap) {
            memcpy(body, tmp, e - 1);
            *is_raw = (tmp[0] == 0x00);
            *out_decsz = sum;
            ok = e - 1;
        }
    }
    free(tmp);
    return ok;
}

/* cmd: scale <nblocks> <size> <pat> — concat n Apple single-block bodies + ff, decode+time */
static int cmd_scale(size_t nblocks, size_t size, int pat) {
    uint8_t *in = malloc(size ? size : 1);
    /* first probe body size */
    uint8_t *probe = malloc(size + 1024);
    int is_raw = 0;
    size_t decsz = 0;
    gen(in, size, pat, 1);
    size_t bl = one_block_body(in, size, probe, size + 1024, &is_raw, &decsz);
    if (!bl) { printf("scale: single-block probe FAILED (not single block)\n"); return 1; }
    printf("scale: n=%zu size=%zu pat=%d bodylen=%zu is_raw=%d\n", nblocks, size, pat, bl, is_raw);
    size_t streamcap = (size + 1024) * nblocks + 16;
    uint8_t *stream = malloc(streamcap);
    size_t total_dec = size * nblocks;
    uint8_t *expect = malloc(total_dec ? total_dec : 1);
    size_t pos = 0;
    uint64_t t0 = now_us();
    for (size_t i = 0; i < nblocks; i++) {
        gen(in, size, pat, 1000 + i); /* vary content per block */
        size_t got = one_block_body(in, size, stream + pos, streamcap - pos - 1,
                                    &is_raw, &decsz);
        if (!got || got != bl) {
            /* allow differing body len; just append */
            if (!got) { printf("  block %zu: ENCODE NOT SINGLE-BLOCK, abort\n", i); return 1; }
        }
        memcpy(expect + i * size, in, size);
        pos += got;
    }
    stream[pos++] = 0xFF;
    uint64_t t1 = now_us();
    /* walk */
    size_t nb, sum, end, nr, nc;
    int rc = walk(stream, pos, &nb, &sum, &end, &nr, &nc);
    printf("  built=%zu walkrc=%d blocks=%zu raw=%zu comp=%zu sumdec=%zu endpos=%zu build_us=%llu\n",
           pos, rc, nb, nr, nc, sum, end, (unsigned long long)(t1 - t0));
    /* decode */
    uint8_t *d = malloc(total_dec ? total_dec : 1);
    t0 = now_us();
    size_t dd = dec(stream, pos, d, total_dec);
    t1 = now_us();
    int match = (dd == total_dec && memcmp(expect, d, total_dec) == 0);
    size_t firstbad = total_dec;
    if (dd == total_dec && !match) {
        for (size_t i = 0; i < total_dec; i++)
            if (expect[i] != d[i]) { firstbad = i; break; }
    }
    printf("  decode=%zu expect=%zu match=%d firstbad=%zu dec_us=%llu us_per_block=%.2f\n",
           dd, total_dec, match, firstbad, (unsigned long long)(t1 - t0),
           (double)(t1 - t0) / (double)nblocks);
    free(in); free(probe); free(stream); free(expect); free(d);
    return 0;
}

/* cmd: mixed <nblocks> <size> — alternate compressed/text + raw/random bodies */
static int cmd_mixed(size_t nblocks, size_t size) {
    uint8_t *in = malloc(size ? size : 1);
    size_t streamcap = (size + 1024) * nblocks + 16;
    uint8_t *stream = malloc(streamcap);
    size_t total_dec = size * nblocks;
    uint8_t *expect = malloc(total_dec ? total_dec : 1);
    size_t pos = 0, nrawb = 0, ncompb = 0;
    uint64_t t0 = now_us();
    for (size_t i = 0; i < nblocks; i++) {
        int pat = (i % 2 == 0) ? 1 : 2; /* even=text(comp), odd=random(raw) */
        int is_raw = 0;
        size_t decsz = 0;
        gen(in, size, pat, 5000 + i);
        size_t got = one_block_body(in, size, stream + pos, streamcap - pos - 1,
                                    &is_raw, &decsz);
        if (!got) { printf("  block %zu pat %d: NOT SINGLE-BLOCK, abort\n", i, pat); return 1; }
        if (is_raw) nrawb++; else ncompb++;
        memcpy(expect + i * size, in, size);
        pos += got;
    }
    stream[pos++] = 0xFF;
    uint64_t t1 = now_us();
    size_t nb, sum, end, nr, nc;
    int rc = walk(stream, pos, &nb, &sum, &end, &nr, &nc);
    printf("mixed: n=%zu size=%zu built=%zu walkrc=%d blocks=%zu raw=%zu comp=%zu (expect raw=%zu comp=%zu) sumdec=%zu build_us=%llu\n",
           nblocks, size, pos, rc, nb, nr, nc, nrawb, ncompb, sum,
           (unsigned long long)(t1 - t0));
    uint8_t *d = malloc(total_dec ? total_dec : 1);
    t0 = now_us();
    size_t dd = dec(stream, pos, d, total_dec);
    t1 = now_us();
    int match = (dd == total_dec && memcmp(expect, d, total_dec) == 0);
    size_t firstbad = total_dec;
    if (dd == total_dec && !match) {
        for (size_t i = 0; i < total_dec; i++)
            if (expect[i] != d[i]) { firstbad = i; break; }
    }
    printf("  decode=%zu expect=%zu match=%d firstbad=%zu (block %zu) dec_us=%llu us_per_block=%.2f\n",
           dd, total_dec, match, firstbad, firstbad / (size ? size : 1),
           (unsigned long long)(t1 - t0), (double)(t1 - t0) / (double)nblocks);
    free(in); free(stream); free(expect); free(d);
    return 0;
}

/* cmd: natural <size> <pat> [seed] — encode one big input, count Apple-natural blocks */
static int cmd_natural(size_t size, int pat, uint64_t seed) {
    uint8_t *in = malloc(size);
    size_t cap = size + 1024 * 1024;
    if (cap < size + 16) cap = size + 16;
    uint8_t *out = malloc(cap);
    gen(in, size, pat, seed);
    uint64_t t0 = now_us();
    size_t e = enc(in, size, out, cap);
    uint64_t t1 = now_us();
    size_t nb = 0, sum = 0, end = 0, nr = 0, nc = 0;
    int rc = -9;
    if (e) rc = walk(out, e, &nb, &sum, &end, &nr, &nc);
    printf("natural size=%zu pat=%d -> enc=%zu walkrc=%d blocks=%zu raw=%zu comp=%zu sumdec=%zu enc_us=%llu\n",
           size, pat, e, rc, nb, nr, nc, sum, (unsigned long long)(t1 - t0));
    uint8_t *d = malloc(size);
    t0 = now_us();
    size_t dd = e ? dec(out, e, d, size) : 0;
    t1 = now_us();
    int match = (dd == size && memcmp(in, d, size) == 0);
    printf("  decode=%zu match=%d dec_us=%llu\n", dd, match, (unsigned long long)(t1 - t0));
    free(in); free(out); free(d);
    return 0;
}

/* cmd: forge — hand-built rep-chain streams per spec S2/S3 */
static int cmd_forge(void) {
    /* F1: raw(16 distinct) + forged compressed rep0/len9/d1 + ff.
     * forged block: tag 01, dec=9, bo=11, fo=11, byte region: tok 0x07, len extra 0x00,
     * flags: lit RAW cnt0, tok REPEAT cnt1, len RAW cnt1, dist RAW cnt0 -> 0x0008
     * counts: tok=1 len=1 lit=0 dist=0 */
    uint8_t f1[5 + 16 + 21 + 1];
    size_t p = 0;
    f1[p++] = 0x00;
    f1[p++] = 16; f1[p++] = 0; f1[p++] = 0; f1[p++] = 0;
    for (int i = 0; i < 16; i++) f1[p++] = (uint8_t)('A' + i); /* A..P */
    size_t b2 = p;
    f1[p++] = 0x01;
    f1[p++] = 12; f1[p++] = 0; f1[p++] = 0; f1[p++] = 0;
    f1[p++] = 11; f1[p++] = 0;   /* bitstream_offset */
    f1[p++] = 11; f1[p++] = 0;   /* footer_offset */
    f1[p++] = 0x07;              /* tok: lit0,new0,rep0,esc */
    f1[p++] = 0x03;              /* len extra 3 -> match_code 10, len 12 */
    f1[p++] = 0x08; f1[p++] = 0x00; /* flags */
    f1[p++] = 1; f1[p++] = 0;    /* token_count */
    f1[p++] = 1; f1[p++] = 0;    /* length_count */
    f1[p++] = 0; f1[p++] = 0;    /* literal_count */
    f1[p++] = 0; f1[p++] = 0;    /* distance_count */
    f1[p++] = 0xFF;
    (void)b2;
    size_t nb, sum, end, nr, nc;
    int rc = walk(f1, p, &nb, &sum, &end, &nr, &nc);
    uint8_t d1[28];
    memset(d1, 0xEE, sizeof d1);
    size_t dd = dec(f1, p, d1, sizeof d1);
    printf("F1 raw+forged-rep: len=%zu walkrc=%d blocks=%zu sum=%zu decode=%zu\n", p, rc, nb, sum, dd);
    printf("  out: ");
    for (size_t i = 0; i < sizeof d1 && i < dd; i++) printf("%c", d1[i]);
    printf("\n  expect 28 bytes A..P then 12x 'P'(d1 run): %d\n",
           dd == 28 && memcmp(d1, "ABCDEFGHIJKLMNOP", 16) == 0 &&
           memcmp(d1 + 16, "PPPPPPPPPPPP", 12) == 0);

    /* F2: raw(16) + forged new_dist d=5 len43 + forged rep0 len19 + ff.
     * B2: tok byte: lit_short=0,new=1,len5=31(esc) -> 0b00_1_11111 = 0x3F.
     *   len extra 10 -> code 41 -> len 43. dist sym for d5: v=12,sb=0,low3=4 -> 0x04.
     *   byte region: tok,len,dist = 3 bytes -> bo=fo=12. flags: tok REPEAT, rest RAW -> 0x0008.
     *   counts tok=1 len=1 lit=0 dist=1. */
    uint8_t f2[64];
    p = 0;
    f2[p++] = 0x00;
    f2[p++] = 16; f2[p++] = 0; f2[p++] = 0; f2[p++] = 0;
    for (int i = 0; i < 16; i++) f2[p++] = (uint8_t)('A' + i);
    f2[p++] = 0x01;
    f2[p++] = 43; f2[p++] = 0; f2[p++] = 0; f2[p++] = 0;
    f2[p++] = 12; f2[p++] = 0;
    f2[p++] = 12; f2[p++] = 0;
    f2[p++] = 0x3F;
    f2[p++] = 10;
    f2[p++] = 0x04;
    f2[p++] = 0x08; f2[p++] = 0x00;
    f2[p++] = 1; f2[p++] = 0;
    f2[p++] = 1; f2[p++] = 0;
    f2[p++] = 0; f2[p++] = 0;
    f2[p++] = 1; f2[p++] = 0;
    /* B3: rep0 len escape extra 10 -> len 19. bo=fo=11. flags 0x0008. tok=1 len=1 lit=0 dist=0 */
    f2[p++] = 0x01;
    f2[p++] = 19; f2[p++] = 0; f2[p++] = 0; f2[p++] = 0;
    f2[p++] = 11; f2[p++] = 0;
    f2[p++] = 11; f2[p++] = 0;
    f2[p++] = 0x07;
    f2[p++] = 10;
    f2[p++] = 0x08; f2[p++] = 0x00;
    f2[p++] = 1; f2[p++] = 0;
    f2[p++] = 1; f2[p++] = 0;
    f2[p++] = 0; f2[p++] = 0;
    f2[p++] = 0; f2[p++] = 0;
    f2[p++] = 0xFF;
    rc = walk(f2, p, &nb, &sum, &end, &nr, &nc);
    /* expected: 16 + 43 + 19 = 78. B2 out: 43 bytes from d5 starting at idx11: LMNOP repeating.
     * B3 out: 19 bytes from d5 continuing pattern. full periodic LMNOP from idx 11. */
    uint8_t exp[78];
    for (int i = 0; i < 16; i++) exp[i] = (uint8_t)('A' + i);
    for (int i = 16; i < 78; i++) exp[i] = exp[i - 5];
    uint8_t d2[78];
    memset(d2, 0xEE, sizeof d2);
    dd = dec(f2, p, d2, sizeof d2);
    int m2 = (dd == 78 && memcmp(d2, exp, 78) == 0);
    size_t fb = 78;
    if (dd == 78 && !m2)
        for (size_t i = 0; i < 78; i++) if (d2[i] != exp[i]) { fb = i; break; }
    printf("F2 raw+newdist+rep: len=%zu walkrc=%d blocks=%zu sum=%zu decode=%zu match=%d firstbad=%zu\n",
           p, rc, nb, sum, dd, m2, fb);
    if (dd == 78 && !m2) {
        printf("  got : ");
        for (int i = 0; i < 78; i++) printf("%c", d2[i]);
        printf("\n  exp : ");
        for (int i = 0; i < 78; i++) printf("%c", exp[i]);
        printf("\n");
    }
    return 0;
}

/* cmd: trail <size> <pat> — valid stream + 0..16 trailing bytes variants */
static int cmd_trail(size_t size, int pat) {
    uint8_t *in = malloc(size);
    gen(in, size, pat, 7);
    size_t cap = size + 1024;
    uint8_t *base = malloc(cap + 32);
    size_t e = enc(in, size, base, cap);
    if (!e) { printf("trail: encode failed\n"); return 1; }
    size_t nb, sum, end, nr, nc;
    walk(base, e, &nb, &sum, &end, &nr, &nc);
    printf("trail: base enc=%zu blocks=%zu raw=%zu comp=%zu\n", e, nb, nr, nc);
    uint8_t *d = malloc(size ? size : 1);
    for (int k = 0; k <= 16; k++) {
        /* variant A: zero bytes */
        uint8_t *s = malloc(e + 16);
        memcpy(s, base, e);
        memset(s + e, 0, k);
        size_t dd = dec(s, e + k, d, size);
        int m = (dd == size && memcmp(in, d, size) == 0);
        printf("  trailZeros k=%2d -> decode=%zu match=%d\n", k, dd, m);
        free(s);
    }
    /* variant B: 0xff bytes (extra end markers) */
    for (int k = 1; k <= 4; k++) {
        uint8_t *s = malloc(e + 16);
        memcpy(s, base, e);
        memset(s + e, 0xFF, k);
        size_t dd = dec(s, e + k, d, size);
        int m = (dd == size && memcmp(in, d, size) == 0);
        printf("  trailFF k=%d -> decode=%zu match=%d\n", k, dd, m);
        free(s);
    }
    /* variant C: trailing fake raw block (would be valid content if parsed) */
    {
        uint8_t *s = malloc(e + 32);
        memcpy(s, base, e);
        size_t q = e;
        s[q++] = 0x00; s[q++] = 3; s[q++] = 0; s[q++] = 0; s[q++] = 0;
        s[q++] = 'X'; s[q++] = 'Y'; s[q++] = 'Z'; s[q++] = 0xFF;
        size_t dd = dec(s, q, d, size);
        int m = (dd == size && memcmp(in, d, size) == 0);
        printf("  trailFakeRawBlock -> decode=%zu match=%d (trailing ignored iff match=1)\n", dd, m);
        free(s);
    }
    /* variant D: truncated (missing ff) */
    {
        size_t dd = dec(base, e - 1, d, size);
        printf("  truncMissingFF -> decode=%zu (expect 0 unless exact-capacity quirk)\n", dd);
        /* exact-capacity dst */
        uint8_t *d2x = malloc(size);
        size_t dd2 = dec(base, e - 1, d2x, size);
        printf("  truncMissingFF exactcap -> decode=%zu\n", dd2);
        free(d2x);
    }
    free(in); free(base); free(d);
    return 0;
}

/* cmd: pair <patA> <patB> <size> [same] — concat two Apple single-block bodies + ff.
 * same=1: reuse body A twice (identical blocks). */
static int cmd_pair(int patA, int patB, size_t size, int same) {
    uint8_t *inA = malloc(size), *inB = malloc(size);
    uint8_t *bA = malloc(size + 1024), *bB = malloc(size + 1024);
    gen(inA, size, patA, 11);
    gen(inB, size, patB, 22);
    int ra = 0, rb = 0;
    size_t da = 0, db = 0;
    size_t la = one_block_body(inA, size, bA, size + 1024, &ra, &da);
    size_t lb = one_block_body(inB, size, bB, size + 1024, &rb, &db);
    if (!la || !lb) { printf("pair: probe single-block failed la=%zu lb=%zu\n", la, lb); return 1; }
    uint8_t *s = malloc(la + lb + 2);
    size_t p = 0;
    memcpy(s + p, bA, la); p += la;
    if (same) { memcpy(s + p, bA, la); p += la; }
    else { memcpy(s + p, bB, lb); p += lb; }
    s[p++] = 0xFF;
    size_t nb, sum, end, nr, nc;
    int rc = walk(s, p, &nb, &sum, &end, &nr, &nc);
    size_t total = size * 2;
    uint8_t *expect = malloc(total);
    memcpy(expect, inA, size);
    memcpy(expect + size, same ? inA : inB, size);
    uint8_t *d = malloc(total);
    size_t dd = dec(s, p, d, total);
    int m = (dd == total && memcmp(expect, d, total) == 0);
    size_t fb = total;
    if (dd == total && !m)
        for (size_t i = 0; i < total; i++) if (d[i] != expect[i]) { fb = i; break; }
    printf("pair A(pat%d,raw%d,len%zu) B(%s,pat%d,raw%d,len%zu): built=%zu walkrc=%d blocks=%zu sum=%zu decode=%zu match=%d firstbad=%zu\n",
           patA, ra, la, same ? "SAME" : "diff", patB, rb, lb, p, rc, nb, sum, dd, m, fb);
    free(inA); free(inB); free(bA); free(bB); free(s); free(expect); free(d);
    return 0;
}

/* cmd: trailscale <nblocks> <size> <pat> — trailing-byte variants on big valid stream */
static int cmd_trailscale(size_t nblocks, size_t size, int pat) {
    uint8_t *in = malloc(size);
    size_t streamcap = (size + 1024) * nblocks + 32;
    uint8_t *stream = malloc(streamcap);
    size_t total_dec = size * nblocks;
    uint8_t *expect = malloc(total_dec);
    size_t pos = 0;
    for (size_t i = 0; i < nblocks; i++) {
        int is_raw = 0;
        size_t decsz = 0;
        gen(in, size, pat, 1000 + i);
        size_t got = one_block_body(in, size, stream + pos, streamcap - pos - 32,
                                    &is_raw, &decsz);
        if (!got) { printf("trailscale: block %zu not single-block\n", i); return 1; }
        memcpy(expect + i * size, in, size);
        pos += got;
    }
    stream[pos++] = 0xFF;
    size_t nb, sum, end, nr, nc;
    walk(stream, pos, &nb, &sum, &end, &nr, &nc);
    printf("trailscale: n=%zu built=%zu blocks=%zu raw=%zu comp=%zu sum=%zu\n",
           nblocks, pos, nb, nr, nc, sum);
    uint8_t *d = malloc(total_dec);
    size_t dd0 = dec(stream, pos, d, total_dec);
    printf("  k=0 -> decode=%zu match=%d\n", dd0,
           dd0 == total_dec && memcmp(expect, d, total_dec) == 0);
    for (int k = 1; k <= 16; k++) {
        memset(stream + pos, 0, k);
        size_t dd = dec(stream, pos + k, d, total_dec);
        int m = (dd == total_dec && memcmp(expect, d, total_dec) == 0);
        if (!m || dd != total_dec)
            printf("  k=%d -> decode=%zu match=%d MISMATCH\n", k, dd, m);
    }
    printf("  k=1..16 zeros: all match=1 (else listed above)\n");
    /* missing ff at scale */
    {
        size_t dd = dec(stream, pos - 1, d, total_dec);
        printf("  truncMissingFF -> decode=%zu\n", dd);
    }
    free(in); free(stream); free(expect); free(d);
    return 0;
}

/* cmd: mixedvalid <nblocks> <size> — block0 compressed(text), rest raw(random).
 * Valid mixed stream: comp-first + raw tail. */
static int cmd_mixed_valid(size_t nblocks, size_t size) {
    uint8_t *in = malloc(size);
    size_t streamcap = (size + 1024) * nblocks + 16;
    uint8_t *stream = malloc(streamcap);
    size_t total_dec = size * nblocks;
    uint8_t *expect = malloc(total_dec);
    size_t pos = 0;
    for (size_t i = 0; i < nblocks; i++) {
        int pat = (i == 0) ? 1 : 2;
        int is_raw = 0;
        size_t decsz = 0;
        gen(in, size, pat, 7000 + i);
        size_t got = one_block_body(in, size, stream + pos, streamcap - pos - 1,
                                    &is_raw, &decsz);
        if (!got) { printf("mixedvalid: block %zu not single-block\n", i); return 1; }
        if ((i == 0 && is_raw) || (i > 0 && !is_raw))
            printf("  note block %zu pat %d is_raw=%d (shape differs from plan)\n", i, pat, is_raw);
        memcpy(expect + i * size, in, size);
        pos += got;
    }
    stream[pos++] = 0xFF;
    size_t nb, sum, end, nr, nc;
    int rc = walk(stream, pos, &nb, &sum, &end, &nr, &nc);
    printf("mixedvalid: n=%zu built=%zu walkrc=%d blocks=%zu raw=%zu comp=%zu sum=%zu\n",
           nblocks, pos, rc, nb, nr, nc, sum);
    uint8_t *d = malloc(total_dec);
    uint64_t t0 = now_us();
    size_t dd = dec(stream, pos, d, total_dec);
    uint64_t t1 = now_us();
    int m = (dd == total_dec && memcmp(expect, d, total_dec) == 0);
    printf("  decode=%zu expect=%zu match=%d dec_us=%llu\n", dd, total_dec, m,
           (unsigned long long)(t1 - t0));
    free(in); free(stream); free(expect); free(d);
    return 0;
}

/* cmd: truncraw <size> — raw single-block stream, missing-ff decodes */
static int cmd_truncraw(size_t size) {
    uint8_t *in = malloc(size);
    gen(in, size, 2, 3);
    size_t cap = size + 1024;
    uint8_t *s = malloc(cap);
    size_t e = enc(in, size, s, cap);
    size_t nb, sum, end, nr, nc;
    walk(s, e, &nb, &sum, &end, &nr, &nc);
    printf("truncraw: enc=%zu blocks=%zu raw=%zu\n", e, nb, nr);
    uint8_t *d = malloc(size + 100);
    size_t d_exact = dec(s, e - 1, d, size);
    memset(d, 0, size + 100);
    size_t d_over = dec(s, e - 1, d, size + 100);
    printf("  missingFF exactcap -> %zu (match=%d)\n", d_exact,
           d_exact == size && memcmp(in, d, size) == 0);
    printf("  missingFF overcap(+100) -> %zu\n", d_over);
    free(in); free(s); free(d);
    return 0;
}

int main(int argc, char **argv) {
    if (argc < 2) {
        printf("usage: mb walkfile <p> | encinfo <size> <pat> [seed] | scale <n> <size> <pat> |\n"
               "       natural <size> <pat> [seed] | forge | trail <size> <pat>\n");
        return 1;
    }
    if (!strcmp(argv[1], "walkfile") && argc == 3) return cmd_walkfile(argv[2]);
    if (!strcmp(argv[1], "encinfo") && argc >= 4)
        return cmd_encinfo(strtoull(argv[2], 0, 10), atoi(argv[3]),
                           argc > 4 ? strtoull(argv[4], 0, 10) : 0);
    if (!strcmp(argv[1], "scale") && argc == 5)
        return cmd_scale(strtoull(argv[2], 0, 10), strtoull(argv[3], 0, 10), atoi(argv[4]));
    if (!strcmp(argv[1], "mixed") && argc == 4)
        return cmd_mixed(strtoull(argv[2], 0, 10), strtoull(argv[3], 0, 10));
    if (!strcmp(argv[1], "pair") && argc >= 5)
        return cmd_pair(atoi(argv[2]), atoi(argv[3]), strtoull(argv[4], 0, 10),
                        argc > 5 ? atoi(argv[5]) : 0);
    if (!strcmp(argv[1], "trailscale") && argc == 5)
        return cmd_trailscale(strtoull(argv[2], 0, 10), strtoull(argv[3], 0, 10), atoi(argv[4]));
    if (!strcmp(argv[1], "mixedvalid") && argc == 4)
        return cmd_mixed_valid(strtoull(argv[2], 0, 10), strtoull(argv[3], 0, 10));
    if (!strcmp(argv[1], "truncraw") && argc == 3)
        return cmd_truncraw(strtoull(argv[2], 0, 10));
    if (!strcmp(argv[1], "natural") && argc >= 4)
        return cmd_natural(strtoull(argv[2], 0, 10), atoi(argv[3]),
                           argc > 4 ? strtoull(argv[4], 0, 10) : 0);
    if (!strcmp(argv[1], "forge")) return cmd_forge();
    if (!strcmp(argv[1], "trail") && argc == 4)
        return cmd_trail(strtoull(argv[2], 0, 10), atoi(argv[3]));
    printf("bad args\n");
    return 1;
}
