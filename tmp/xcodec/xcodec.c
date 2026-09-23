/* xcodec.c — cleanroom cross-codec + forged-size probe (own harness, no project reads)
 * Build: xcrun clang -O2 -o xcodec xcodec.c -lcompression
 * Usage:
 *   ./xcodec scratch   — print scratch sizes for all algorithms
 *   ./xcodec xmatrix   — cross-codec matrix both directions (>=3 shapes each)
 *   ./xcodec forge     — forged decoded_size on single- and multi-block streams
 *   ./xcodec levels    — LZMESH level variants cross-check (extra depth)
 * All outputs: stdout TSV + human lines. No file inputs. Deterministic.
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
#define ALG_LZMESH0 ((compression_algorithm)0xE00)
#define ALG_LZMESH1 ((compression_algorithm)0xE01)
#define ALG_LZMESH5 ((compression_algorithm)0xE05)
#define ALG_LZMESH9 ((compression_algorithm)0xE09)

static uint64_t fnv1a64(const uint8_t *p, size_t n) {
    uint64_t h = 14695981039346656037ULL;
    for (size_t i = 0; i < n; i++) { h ^= p[i]; h *= 1099511628211ULL; }
    return h;
}

static uint32_t xorshift32(uint32_t *s) {
    uint32_t x = *s;
    x ^= x << 13; x ^= x >> 17; x ^= x << 5;
    *s = x;
    return x;
}

static uint16_t rd16le(const uint8_t *p) { return (uint16_t)(p[0] | (p[1] << 8)); }
static uint32_t rd32le(const uint8_t *p) { return (uint32_t)p[0] | ((uint32_t)p[1] << 8) | ((uint32_t)p[2] << 16) | ((uint32_t)p[3] << 24); }
static void wr32le(uint8_t *p, uint32_t v) { p[0] = v & 0xff; p[1] = (v >> 8) & 0xff; p[2] = (v >> 16) & 0xff; p[3] = (v >> 24) & 0xff; }

/* Block walk per Part A S2.8 (tag 00 raw / 01 compressed / FF end).
 * Returns 0 on valid walk, nonzero on invalid. Fills out params. */
typedef struct { int nblocks; int tags[4096]; uint32_t dsizes[4096]; size_t blkoff[4096]; size_t blklen[4096]; size_t endpos; uint64_t sumdecoded; int valid; int failcode; } walk_t;
static int block_walk(const uint8_t *s, size_t n, walk_t *w) {
    memset(w, 0, sizeof(*w));
    size_t pos = 0;
    uint64_t sum = 0;
    int nb = 0;
    while (1) {
        if (pos >= n) { w->failcode = 1; w->valid = 0; return 1; } /* ran out, no END */
        uint8_t tag = s[pos];
        if (tag == 0xFF) { w->endpos = pos; w->nblocks = nb; w->sumdecoded = sum; w->valid = (pos == n - 1) ? 1 : 2; /* 2 = trailing bytes */ return (pos == n - 1) ? 0 : 3; }
        if (tag == 0x00) {
            if (pos + 5 > n) { w->failcode = 2; return 2; }
            uint32_t ds = rd32le(s + pos + 1);
            size_t bl = (size_t)5 + ds;
            if (nb < 4096) { w->tags[nb] = tag; w->dsizes[nb] = ds; w->blkoff[nb] = pos; w->blklen[nb] = bl; }
            nb++; sum += ds;
            if (pos + bl + 1 > n + 1) { /* may still be invalid, continue to detect */ }
            pos += bl;
        } else if (tag == 0x01) {
            if (pos + 9 > n) { w->failcode = 3; return 3; }
            uint32_t ds = rd32le(s + pos + 1);
            uint16_t fo = rd16le(s + pos + 7);
            size_t bl = (size_t)fo + 10;
            if (nb < 4096) { w->tags[nb] = tag; w->dsizes[nb] = ds; w->blkoff[nb] = pos; w->blklen[nb] = bl; }
            nb++; sum += ds;
            pos += bl;
        } else { w->failcode = 4; w->valid = 0; return 4; }
        if (nb > 4000) { w->failcode = 5; return 5; }
        if (pos > n) { w->failcode = 6; return 6; }
    }
}

static const char *algname(compression_algorithm a) {
    switch ((unsigned)a) {
        case 0xE05: return "LZMESH(0xE05)";
        case 0xE00: return "LZMESH(0xE00)";
        case 0xE01: return "LZMESH(0xE01)";
        case 0xE09: return "LZMESH(0xE09)";
        case 0x205: return "ZLIB(0x205)";
        case 0x801: return "LZFSE(0x801)";
        case 0x100: return "LZ4(0x100)";
        case 0x101: return "LZ4_RAW(0x101)";
        case 0x306: return "LZMA(0x306)";
        case 0x702: return "LZBITMAP(0x702)";
        case 0xD05: return "LZRAVEN(0xD05)";
        case 0xB02: return "BROTLI(0xB02)";
        default: return "?";
    }
}

/* Payload generators. All deterministic. */
typedef enum { SH_RUN_A, SH_TEXT, SH_RAND, SH_PERIOD16, SH_SEQ256, SH_ZERO, NSHAPES } shape_t;
static const char *shapename(shape_t s) {
    switch (s) { case SH_RUN_A: return "RUN_A"; case SH_TEXT: return "TEXT"; case SH_RAND: return "RAND"; case SH_PERIOD16: return "PERIOD16"; case SH_SEQ256: return "SEQ256"; case SH_ZERO: return "ZERO"; default: return "?"; }
}
static void gen_payload(shape_t sh, uint8_t *buf, size_t n) {
    size_t i;
    switch (sh) {
        case SH_RUN_A: memset(buf, 'A', n); break;
        case SH_ZERO: memset(buf, 0x00, n); break;
        case SH_TEXT: {
            static const char *sent = "The quick brown fox jumps over the lazy dog. Pack my box with five dozen liquor jugs! ";
            size_t sl = strlen(sent);
            for (i = 0; i < n; i++) buf[i] = (uint8_t)sent[i % sl];
            break;
        }
        case SH_RAND: {
            uint32_t st = 0x12345678u;
            for (i = 0; i < n; i++) buf[i] = (uint8_t)(xorshift32(&st) >> 9);
            break;
        }
        case SH_PERIOD16: {
            static const uint8_t pat[16] = {'A','B','c','d','1','2','3','4','!','@','#','$','x','Y','z','9'};
            for (i = 0; i < n; i++) buf[i] = pat[i % 16];
            break;
        }
        case SH_SEQ256: {
            for (i = 0; i < n; i++) buf[i] = (uint8_t)(i & 0xFF);
            break;
        }
        default: memset(buf, 0x5A, n); break;
    }
}

static size_t enc_buf(compression_algorithm alg, const uint8_t *src, size_t sn, uint8_t *dst, size_t dn) {
    return compression_encode_buffer(dst, dn, src, sn, NULL, alg);
}
static size_t dec_buf(compression_algorithm alg, uint8_t *dst, size_t dn, const uint8_t *src, size_t sn) {
    /* Fill dst with sentinel to detect short writes / garbage extent */
    memset(dst, 0xEE, dn);
    return compression_decode_buffer(dst, dn, src, sn, NULL, alg);
}

static void print_hex16(const uint8_t *p, size_t n) {
    size_t m = n < 32 ? n : 32;
    for (size_t i = 0; i < m; i++) printf("%02x%s", p[i], (i + 1 == m) ? "" : " ");
}

static void do_scratch(void) {
    compression_algorithm algs[] = {ALG_LZMESH5, ALG_LZMESH0, ALG_LZMESH1, ALG_LZMESH9,
        (compression_algorithm)0x205, (compression_algorithm)0x801, (compression_algorithm)0x100,
        (compression_algorithm)0x101, (compression_algorithm)0x306, (compression_algorithm)0x702,
        (compression_algorithm)0xD05, (compression_algorithm)0xB02};
    printf("# scratch sizes (host macOS 27 build 26A428 arm64)\n");
    printf("# alg\tenc_scratch\tdec_scratch\n");
    for (size_t i = 0; i < sizeof(algs)/sizeof(algs[0]); i++) {
        size_t e = compression_encode_scratch_buffer_size(algs[i]);
        size_t d = compression_decode_scratch_buffer_size(algs[i]);
        printf("SCRATCH\t%s\t%zu\t%zu\n", algname(algs[i]), e, d);
    }
}

/* Encode with alg; returns encoded size (0=fail). Caller provides dst big enough. */
static void do_xmatrix(void) {
    /* Shapes x sizes. Sizes chosen to span single-block and multi-block for LZMESH. */
    shape_t shapes[] = {SH_RUN_A, SH_TEXT, SH_RAND, SH_PERIOD16, SH_SEQ256};
    size_t sizes[] = {4096, 262144};
    compression_algorithm lzmesh = ALG_LZMESH5;
    compression_algorithm others[] = {(compression_algorithm)0x205, (compression_algorithm)0x801, (compression_algorithm)0x100, (compression_algorithm)0x306};
    const size_t DEC_CAP = 4 * 1024 * 1024; /* 4MB cross-decode buffer */
    const size_t ENC_CAP_EXTRA = 256 * 1024;

    uint8_t *src = malloc(1024 * 1024);
    uint8_t *enc = malloc(1024 * 1024 + ENC_CAP_EXTRA);
    uint8_t *dec = malloc(DEC_CAP + 64);
    if (!src || !enc || !dec) { fprintf(stderr, "malloc fail\n"); exit(1); }

    printf("# CROSS-CODEX MATRIX A: LZMESH(0xE05) payload -> ZLIB/LZFSE/LZ4/LZMA decoders\n");
    printf("# cols: DIR SHAPE SRCSIZE ENCSIZE NBLOCKS WALK_SUM WALK_VALID DECALG DECRET DEC_HASH16 DEC_FIRST32 MATCH_ORIG?\n");
    for (size_t si = 0; si < sizeof(shapes)/sizeof(shapes[0]); si++) {
        for (size_t zi = 0; zi < sizeof(sizes)/sizeof(sizes[0]); zi++) {
            shape_t sh = shapes[si]; size_t sn = sizes[zi];
            if (sn > 1024*1024) continue;
            gen_payload(sh, src, sn);
            size_t enc_cap = sn + ENC_CAP_EXTRA + sn / 2;
            if (enc_cap > 1024*1024 + ENC_CAP_EXTRA) enc_cap = 1024*1024 + ENC_CAP_EXTRA;
            size_t en = enc_buf(lzmesh, src, sn, enc, enc_cap);
            if (en == 0) { printf("A\t%s\t%zu\tENCFAIL\t-\t-\t-\t-\t-\t-\t-\n", shapename(sh), sn); continue; }
            walk_t w; int wr = block_walk(enc, en, &w);
            /* self-check: LZMESH decodes own payload? */
            uint8_t *selfd = malloc(sn + 64);
            size_t selfr = dec_buf(lzmesh, selfd, sn + 64, enc, en);
            int selfok = (selfr == sn && memcmp(selfd, src, sn) == 0);
            printf("A-SELF\t%s\t%zu\t%zu\tnblocks=%d sum=%llu valid=%d wr=%d\tLZMESH\t%zu\tselfok=%d\n",
                shapename(sh), sn, en, w.nblocks, (unsigned long long)w.sumdecoded, w.valid, wr, selfr, selfok);
            free(selfd);
            for (size_t oi = 0; oi < sizeof(others)/sizeof(others[0]); oi++) {
                size_t dr = dec_buf(others[oi], dec, DEC_CAP, enc, en);
                uint64_t h = (dr > 0 && dr <= DEC_CAP) ? fnv1a64(dec, dr < 4096 ? dr : 4096) : 0;
                /* check if output equals original prefix (would indicate true decode) */
                int match = 0, prefix = 0;
                if (dr > 0 && dr <= DEC_CAP) {
                    if (dr == sn && memcmp(dec, src, sn) == 0) match = 1;
                    else { size_t cm = dr < sn ? dr : sn; size_t eq = 0; while (eq < cm && dec[eq] == src[eq]) eq++; prefix = (int)eq; }
                }
                int truncated = (dr == DEC_CAP);
                printf("A\t%s\t%zu\t%zu\tnblocks=%d sum=%llu valid=%d\t%s\t%zu\th=%016llx\tmatch=%d prefix=%d trunc=%d\tfirst32=",
                    shapename(sh), sn, en, w.nblocks, (unsigned long long)w.sumdecoded, w.valid,
                    algname(others[oi]), dr, (unsigned long long)h, match, prefix, truncated);
                if (dr > 0 && dr <= DEC_CAP) print_hex16(dec, dr); else printf("(none)");
                printf("\n");
                /* If truncated (ret == capacity), retry bigger to distinguish true length */
                if (truncated) {
                    size_t big = 16 * 1024 * 1024;
                    uint8_t *bigd = malloc(big);
                    if (bigd) {
                        size_t dr2 = dec_buf(others[oi], bigd, big, enc, en);
                        printf("A-RETRY\t%s\t%zu\t%s\tcap16M_ret=%zu\n", shapename(sh), sn, algname(others[oi]), dr2);
                        free(bigd);
                    }
                }
            }
        }
    }

    printf("# CROSS-CODEX MATRIX B: ZLIB/LZFSE(/LZ4/LZMA) payload -> LZMESH(0xE05) decoder\n");
    printf("# cols: DIR SHAPE SRCSIZE SRCalg ENCSIZE DECRET HASH PREFIX\n");
    compression_algorithm srcalgs[] = {(compression_algorithm)0x205, (compression_algorithm)0x801, (compression_algorithm)0x100, (compression_algorithm)0x306};
    for (size_t ai = 0; ai < sizeof(srcalgs)/sizeof(srcalgs[0]); ai++) {
        for (size_t si = 0; si < sizeof(shapes)/sizeof(shapes[0]); si++) {
            for (size_t zi = 0; zi < sizeof(sizes)/sizeof(sizes[0]); zi++) {
                shape_t sh = shapes[si]; size_t sn = sizes[zi];
                gen_payload(sh, src, sn);
                size_t enc_cap = sn + ENC_CAP_EXTRA + sn / 2;
                if (enc_cap > 1024*1024 + ENC_CAP_EXTRA) enc_cap = 1024*1024 + ENC_CAP_EXTRA;
                size_t en = enc_buf(srcalgs[ai], src, sn, enc, enc_cap);
                if (en == 0) { printf("B\t%s\t%zu\t%s\tENCFAIL\t-\t-\t-\n", shapename(sh), sn, algname(srcalgs[ai])); continue; }
                /* self-check */
                uint8_t *selfd = malloc(sn + 64);
                size_t selfr = dec_buf(srcalgs[ai], selfd, sn + 64, enc, en);
                int selfok = (selfr == sn && memcmp(selfd, src, sn) == 0);
                free(selfd);
                /* LZMESH decode of foreign payload */
                size_t dr = dec_buf(lzmesh, dec, DEC_CAP, enc, en);
                uint64_t h = (dr > 0 && dr <= DEC_CAP) ? fnv1a64(dec, dr < 4096 ? dr : 4096) : 0;
                int match = 0, prefix = 0;
                if (dr > 0 && dr <= DEC_CAP) {
                    if (dr == sn && memcmp(dec, src, sn) == 0) match = 1;
                    else { size_t cm = dr < sn ? dr : sn; size_t eq = 0; while (eq < cm && dec[eq] == src[eq]) eq++; prefix = (int)eq; }
                }
                int truncated = (dr == DEC_CAP);
                printf("B\t%s\t%zu\t%s\t%zu\tselfok=%d\tLZMESH_ret=%zu\th=%016llx\tmatch=%d prefix=%d trunc=%d\tfirst32=",
                    shapename(sh), sn, algname(srcalgs[ai]), en, selfok, dr, (unsigned long long)h, match, prefix, truncated);
                if (dr > 0 && dr <= DEC_CAP) print_hex16(dec, dr); else printf("(none)");
                printf("\n");
                if (truncated) {
                    size_t big = 16 * 1024 * 1024;
                    uint8_t *bigd = malloc(big);
                    if (bigd) {
                        size_t dr2 = dec_buf(lzmesh, bigd, big, enc, en);
                        printf("B-RETRY\t%s\t%zu\t%s\tcap16M_ret=%zu\n", shapename(sh), sn, algname(srcalgs[ai]), dr2);
                        free(bigd);
                    }
                }
            }
        }
    }
    free(src); free(enc); free(dec);
}

static void forge_one(const char *label, const uint8_t *orig_enc, size_t orig_en, const uint8_t *orig_src, size_t orig_sn, uint32_t forged) {
    /* Forge first-block decoded_size (offset 1, u32le) and decode with LZMESH */
    uint8_t *mut = malloc(orig_en);
    memcpy(mut, orig_enc, orig_en);
    uint8_t tag0 = mut[0];
    uint32_t true_ds = rd32le(mut + 1);
    wr32le(mut + 1, forged);
    walk_t w0, w1;
    block_walk(orig_enc, orig_en, &w0);
    int wr = block_walk(mut, orig_en, &w1);
    /* decode buffer: big enough for true+2 and x2 cases; cap 8MB */
    size_t dec_cap = orig_sn * 2 + 65536;
    if (dec_cap < 1024 * 1024) dec_cap = 1024 * 1024;
    if (dec_cap > 8 * 1024 * 1024) dec_cap = 8 * 1024 * 1024;
    /* for MAX case dec_cap stays 8MB; note truncation hazard */
    uint8_t *dec = malloc(dec_cap + 64);
    size_t dr = dec_buf(ALG_LZMESH5, dec, dec_cap, mut, orig_en);
    /* content check: prefix bytes correct? */
    size_t ncorrect = 0;
    if (dr > 0 && dr <= dec_cap) {
        size_t cm = dr < orig_sn ? dr : orig_sn;
        while (ncorrect < cm && dec[ncorrect] == orig_src[ncorrect]) ncorrect++;
    }
    int truncated = (dr == dec_cap);
    printf("FORGE\t%s\ttag0=%02x\ttrue=%u\tforged=%u (0x%08x)\tdelta=%lld\tnb0=%d nb1=%d walk1_valid=%d wr=%d\tret=%zu\tcap=%zu\ttrunc=%d\tncorrect=%zu/%zu\tfirst32=",
        label, tag0, true_ds, forged, forged, (long long)((int64_t)forged - (int64_t)true_ds),
        w0.nblocks, w1.nblocks, w1.valid, wr, dr, dec_cap, truncated, ncorrect, orig_sn);
    if (dr > 0 && dr <= dec_cap) print_hex16(dec, dr); else printf("(none)");
    printf("\n");
    free(dec); free(mut);
}

static void do_forge(void) {
    printf("# FORGED decoded_size: first-block u32le at offset 1 -> LZMESH decoder verdict\n");
    printf("# values: true-2 true-1 true+1 true+2 true*2 0 MAX(u32). Streams: single + multi, raw-first + compressed-first.\n");
    struct { const char *label; shape_t sh; size_t sn; } cases[] = {
        {"SINGLE-COMP-RUN4K", SH_RUN_A, 4096},
        {"SINGLE-COMP-TEXT4K", SH_TEXT, 4096},
        {"SINGLE-RAW-RAND4K", SH_RAND, 4096},
        {"SINGLE-COMP-PERIOD4K", SH_PERIOD16, 4096},
        {"MULTI-TEXT-512K", SH_TEXT, 524288},
        {"MULTI-RUN-512K", SH_RUN_A, 524288},
        {"MULTI-PERIOD-512K", SH_PERIOD16, 524288},
        {"MULTI-RAND-512K", SH_RAND, 524288},
    };
    for (size_t ci = 0; ci < sizeof(cases)/sizeof(cases[0]); ci++) {
        const char *label = cases[ci].label;
        shape_t sh = cases[ci].sh; size_t sn = cases[ci].sn;
        uint8_t *src = malloc(sn);
        size_t enc_cap = sn + 262144 + sn / 2;
        uint8_t *enc = malloc(enc_cap);
        gen_payload(sh, src, sn);
        size_t en = enc_buf(ALG_LZMESH5, src, sn, enc, enc_cap);
        if (en == 0) { printf("FORGE-SETUP\t%s\tENCFAIL sn=%zu\n", label, sn); free(src); free(enc); continue; }
        walk_t w; int wr = block_walk(enc, en, &w);
        /* self-check */
        uint8_t *selfd = malloc(sn + 64);
        size_t selfr = dec_buf(ALG_LZMESH5, selfd, sn + 64, enc, en);
        int selfok = (selfr == sn && memcmp(selfd, src, sn) == 0);
        printf("FORGE-SETUP\t%s\tshape=%s sn=%zu en=%zu nblocks=%d sum=%llu valid=%d wr=%d tag0=%02x ds0=%u selfret=%zu selfok=%d\n",
            label, shapename(sh), sn, en, w.nblocks, (unsigned long long)w.sumdecoded, w.valid, wr,
            (en > 0 ? enc[0] : 0xEE), (en >= 5 ? rd32le(enc + 1) : 0), selfr, selfok);
        if (w.nblocks > 0) {
            for (int b = 0; b < w.nblocks && b < 12; b++)
                printf("FORGE-WALK\t%s\tblk%d tag=%02x ds=%u off=%zu len=%zu\n", label, b, w.tags[b], w.dsizes[b], w.blkoff[b], w.blklen[b]);
            if (w.nblocks > 12) printf("FORGE-WALK\t%s\t... %d blocks total\n", label, w.nblocks);
        }
        free(selfd);
        if (en < 5 || (enc[0] != 0x00 && enc[0] != 0x01)) {
            printf("FORGE\t%s\tSKIP first tag %02x not forgeable\n", label, enc[0]);
            free(src); free(enc); continue;
        }
        uint32_t true_ds = rd32le(enc + 1);
        uint32_t vals[8]; const char *vnames[8];
        int nv = 0;
        /* true-2, true-1 (guard underflow), true+1, true+2, x2, 0, MAX */
        if (true_ds >= 2) { vals[nv] = true_ds - 2; vnames[nv] = "minus2"; nv++; }
        else printf("FORGE\t%s\tSKIP minus2 (true=%u underflows)\n", label, true_ds);
        if (true_ds >= 1) { vals[nv] = true_ds - 1; vnames[nv] = "minus1"; nv++; }
        vals[nv] = true_ds + 1; vnames[nv] = "plus1"; nv++;
        vals[nv] = true_ds + 2; vnames[nv] = "plus2"; nv++;
        vals[nv] = true_ds * 2; vnames[nv] = "x2"; nv++;
        vals[nv] = 0; vnames[nv] = "zero"; nv++;
        vals[nv] = 0xFFFFFFFFu; vnames[nv] = "max_u32"; nv++;
        /* extras for depth: MAX_SIZE boundary */
        /* keep exact required set first, then extras */
        for (int i = 0; i < nv; i++) {
            char lab[128]; snprintf(lab, sizeof(lab), "%s-%s", label, vnames[i]);
            forge_one(lab, enc, en, src, sn, vals[i]);
        }
        /* extras: 0x7FFFFFFF, 0x80000000 */
        { char lab[128]; snprintf(lab, sizeof(lab), "%s-xMAXSIZE", label); forge_one(lab, enc, en, src, sn, 0x7FFFFFFFu); }
        { char lab[128]; snprintf(lab, sizeof(lab), "%s-xBIT31", label); forge_one(lab, enc, en, src, sn, 0x80000000u); }
        free(src); free(enc);
    }
}

static void do_levels(void) {
    printf("# LZMESH level variants: TEXT 4K + 256K encoded at 0xE00/0xE01/0xE05/0xE09, then ZLIB-decode each\n");
    shape_t sh = SH_TEXT;
    size_t sizes[] = {4096, 262144};
    compression_algorithm lv[] = {ALG_LZMESH0, ALG_LZMESH1, ALG_LZMESH5, ALG_LZMESH9};
    const size_t DEC_CAP = 4 * 1024 * 1024;
    uint8_t *src = malloc(512 * 1024);
    uint8_t *enc = malloc(512 * 1024 + 262144);
    uint8_t *dec = malloc(DEC_CAP);
    for (size_t zi = 0; zi < 2; zi++) {
        size_t sn = sizes[zi];
        gen_payload(sh, src, sn);
        for (size_t li = 0; li < 4; li++) {
            size_t en = enc_buf(lv[li], src, sn, enc, sn + 262144);
            if (en == 0) { printf("LVL\t%zu\t%s\tENCFAIL\n", sn, algname(lv[li])); continue; }
            walk_t w; block_walk(enc, en, &w);
            size_t dr_z = dec_buf((compression_algorithm)0x205, dec, DEC_CAP, enc, en);
            size_t dr_f = dec_buf((compression_algorithm)0x801, dec, DEC_CAP, enc, en);
            /* LZMESH self decode with 0xE05 regardless of encode level */
            uint8_t *selfd = malloc(sn + 64);
            size_t selfr = dec_buf(ALG_LZMESH5, selfd, sn + 64, enc, en);
            int selfok = (selfr == sn && memcmp(selfd, src, sn) == 0);
            printf("LVL\t%zu\t%s\ten=%zu nblocks=%d sum=%llu\tZLIB_ret=%zu\tLZFSE_ret=%zu\tself05_ret=%zu selfok=%d\n",
                sn, algname(lv[li]), en, w.nblocks, (unsigned long long)w.sumdecoded, dr_z, dr_f, selfr, selfok);
            free(selfd);
        }
    }
    free(src); free(enc); free(dec);
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: %s {scratch|xmatrix|forge|levels}\n", argv[0]); return 2; }
    if (!strcmp(argv[1], "scratch")) do_scratch();
    else if (!strcmp(argv[1], "xmatrix")) do_xmatrix();
    else if (!strcmp(argv[1], "forge")) do_forge();
    else if (!strcmp(argv[1], "levels")) do_levels();
    else { fprintf(stderr, "unknown mode %s\n", argv[1]); return 2; }
    return 0;
}
