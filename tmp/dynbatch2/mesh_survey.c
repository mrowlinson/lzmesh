/* dynbatch survey: encode varied inputs with 0xE05, walk blocks, dump footer flags.
 * build: xcrun clang -g -O0 -o mesh_survey mesh_survey.c -lcompression
 * out: stdout lines; no files written.
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

static uint16_t rd16(const uint8_t *p) { return (uint16_t)(p[0] | (p[1] << 8)); }
static uint32_t rd32(const uint8_t *p) { return (uint32_t)p[0] | ((uint32_t)p[1] << 8) | ((uint32_t)p[2] << 16) | ((uint32_t)p[3] << 24); }

static const char *modename(int m) {
    switch (m) {
    case 0: return "RAW";
    case 1: return "REPEAT";
    case 2: return "HUFFMAN";
    default: return "RES?";
    }
}

/* walk stream per S2.8; dump each compressed block footer. returns 0 on walk fail */
static int walk(const uint8_t *enc, size_t elen, size_t inlen) {
    size_t pos = 0;
    int nb = 0, nc = 0, huff = 0;
    size_t sum_raw = 0;
    while (pos < elen) {
        uint8_t tag = enc[pos];
        if (tag == 0xFF) {
            printf("  end@%zu trail=%zu sum_raw=%zu inlen=%zu %s\n", pos, elen - pos - 1,
                   sum_raw, inlen, (pos + 1 == elen && sum_raw == inlen) ? "WALK-OK" : "WALK-MISMATCH");
            printf("  blocks=%d compressed=%d huffman_blocks=%d\n", nb, nc, huff);
            return (pos + 1 == elen && sum_raw == inlen) ? 1 : 0;
        } else if (tag == 0x00) {
            if (pos + 5 > elen) { printf("  trunc raw hdr\n"); return 0; }
            uint32_t ds = rd32(enc + pos + 1);
            sum_raw += ds;
            nb++;
            pos += 5 + ds;
        } else if (tag == 0x01) {
            if (pos + 9 > elen) { printf("  trunc comp hdr\n"); return 0; }
            uint32_t ds = rd32(enc + pos + 1);
            uint16_t bo = rd16(enc + pos + 5);
            uint16_t fo = rd16(enc + pos + 7);
            sum_raw += ds;
            nb++; nc++;
            size_t blen = (size_t)fo + 10;
            if (pos + fo + 10 > elen) { printf("  block%d overrun fo=%u\n", nb, fo); return 0; }
            const uint8_t *f = enc + pos + fo;
            uint16_t flags = rd16(f), tc = rd16(f + 2), lc = rd16(f + 4),
                     litc = rd16(f + 6), dc = rd16(f + 8);
            int m0 = flags & 7, m1 = (flags >> 3) & 7, m2 = (flags >> 6) & 7, m3 = (flags >> 9) & 7;
            int hb = (m0 == 2 || m1 == 2 || m2 == 2 || m3 == 2);
            huff += hb;
            printf("  blk%d comp ds=%u bo=%u fo=%u blen=%zu bs_region=%d flags=0x%04x lit:%s/%u tok:%s/%u len:%s/%u dist:%s/%u %s\n",
                   nb, ds, bo, fo, blen, (int)fo - (int)bo,
                   flags, modename(m0), litc, modename(m1), tc, modename(m2), lc, modename(m3), dc,
                   hb ? "HUFF" : "nohuff");
            pos += blen;
        } else {
            printf("  bad tag 0x%02x @%zu\n", tag, pos);
            return 0;
        }
    }
    printf("  no terminator\n");
    return 0;
}

static uint8_t in[1 << 20], enc[1 << 21], dec[1 << 20];
static uint64_t rngstate = 0x12345678abcdefULL;
static uint64_t rng(void) { rngstate ^= rngstate << 13; rngstate ^= rngstate >> 7; rngstate ^= rngstate << 17; return rngstate; }

static void one(const char *name, const uint8_t *buf, size_t n) {
    size_t e = compression_encode_buffer(enc, sizeof enc, buf, n, NULL, COMPRESSION_LZMESH);
    size_t d = e ? compression_decode_buffer(dec, sizeof dec, enc, e, NULL, COMPRESSION_LZMESH) : 0;
    int match = (d == n && memcmp(buf, dec, n) == 0);
    printf("%s n=%zu enc=%zu dec=%zu match=%d\n", name, n, e, d, match);
    if (e) walk(enc, e, n);
}

int main(void) {
    printf("dec_scratch=%zu enc_scratch=%zu\n",
           compression_decode_scratch_buffer_size(COMPRESSION_LZMESH),
           compression_encode_scratch_buffer_size(COMPRESSION_LZMESH));
    /* pure runs */
    memset(in, 'A', 1000); one("runA-1k", in, 1000);
    memset(in, 'A', 60000); one("runA-60k", in, 60000);
    /* period patterns */
    for (size_t i = 0; i < 20000; i++) in[i] = "AB"[i & 1];
    one("AB-20k", in, 20000);
    for (size_t i = 0; i < 40000; i++) in[i] = (uint8_t)('a' + (i % 26));
    one("alpha26-40k", in, 40000);
    /* text-ish */
    const char *sent = "the quick brown fox jumps over the lazy dog. LZMESH combines LZ77 with length-limited Huffman coding and a lazy match parser. ";
    size_t sl = strlen(sent), off = 0;
    while (off + sl <= sizeof in && off < 60000) { memcpy(in + off, sent, sl); off += sl; }
    one("text-60k", in, off);
    /* random alphabets, fixed seed */
    for (int a = 0; a < 4; a++) {
        int asz = (int[]){4, 16, 64, 256}[a];
        char nm[32]; snprintf(nm, sizeof nm, "rand%d-40k", asz);
        rngstate = 0x12345678abcdefULL + a;
        for (size_t i = 0; i < 40000; i++) in[i] = (uint8_t)(rng() % asz);
        one(nm, in, 40000);
    }
    /* low-entropy skewed */
    rngstate = 0xdeadbeef;
    for (size_t i = 0; i < 40000; i++) { uint64_t r = rng() % 100; in[i] = r < 70 ? 'e' : (uint8_t)('a' + rng() % 26); }
    one("skew-40k", in, 40000);
    return 0;
}
