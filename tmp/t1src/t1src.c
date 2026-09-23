/* t1src.c — OWN harness (fresh xorshift, own seed). sweep last/split + blockwalk + footers.
 * build: xcrun clang -O2 -g -o t1src t1src.c -lcompression
 * usage: ./t1src <level 0|1|5|9> <size> [alpha] [seed]   (single cell)
 *        ./t1src sweep <level> <lo> <hi> [alpha] [seed]  (first-split bisect print) */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static uint64_t xs; /* own xorshift64* */
static uint64_t rnd64(void) { xs ^= xs >> 12; xs ^= xs << 25; xs ^= xs >> 27; return xs * 0x2545F4914F6CDD1DULL; }

static uint8_t *in, *enc, *dec;

static size_t dorun(int level, size_t n, int alpha, uint64_t seed, int verbose) {
    xs = seed ? seed : 0x123456789ABCDEFULL;
    for (size_t i = 0; i < n; i++) in[i] = (uint8_t)(rnd64() % (uint64_t)alpha);
    size_t elen = compression_encode_buffer(enc, n + 65536, in, n, NULL, (compression_algorithm)(0xE00 | level));
    if (!elen) { if (verbose) printf("n=%zu enc=0 (reject)\n", n); return 0; }
    /* block walk (S2.8 shapes) */
    size_t pos = 0; int nb = 0; size_t raws[64]; int tags[64];
    while (pos < elen && nb < 64) {
        uint8_t t = enc[pos]; tags[nb] = t;
        if (t == 0xFF) { pos++; break; }
        else if (t == 0x00) { uint32_t r = enc[pos+1]|(enc[pos+2]<<8)|(enc[pos+3]<<16)|(enc[pos+4]<<24); raws[nb++]=r; pos += 5 + r; }
        else if (t == 0x01) { uint32_t r = enc[pos+1]|(enc[pos+2]<<8)|(enc[pos+3]<<16)|(enc[pos+4]<<24); uint16_t fo = enc[pos+7]|(enc[pos+8]<<8); raws[nb++]=r; pos += fo + 10; }
        else { if (verbose) printf("n=%zu BADTAG %02x at %zu\n", n, t, pos); return 0; }
    }
    size_t sum = 0; for (int i = 0; i < nb; i++) sum += raws[i];
    int walk = (sum == n && pos == elen);
    size_t dlen = compression_decode_buffer(dec, n, enc, elen, NULL, (compression_algorithm)0xE05);
    int mok = (dlen == n && memcmp(in, dec, n) == 0);
    if (verbose) {
        printf("lvl=%d n=%zu enc=%zu nblocks=%d walk=%d dec=%zu mok=%d raws=[", level, n, elen, nb, walk, dlen, mok);
        for (int i = 0; i < nb; i++) printf("%s%zu/%02x", i?",":"", raws[i], tags[i]);
        printf("]\n");
        /* footer dump blk0 if compressed */
        if (tags[0] == 0x01) {
            uint16_t bo = enc[5]|(enc[6]<<8), fo = enc[7]|(enc[8]<<8);
            uint16_t fl = enc[fo]|(enc[fo+1]<<8), tc = enc[fo+2]|(enc[fo+3]<<8),
                     lc = enc[fo+4]|(enc[fo+5]<<8), lic = enc[fo+6]|(enc[fo+7]<<8),
                     dc = enc[fo+8]|(enc[fo+9]<<8);
            long spend = (long)tc + lc + lic + 5L * dc;
            printf("  blk0: bo=%u fo=%u flags=%04x tok=%u len=%u lit=%u dist=%u spend=%ld\n",
                   bo, fo, fl, tc, lc, lic, dc, spend);
        }
    }
    return nb;
}

int main(int argc, char **argv) {
    size_t cap = 1 << 20;
    in = malloc(cap); enc = malloc(cap + 65536); dec = malloc(cap);
    if (!in || !enc || !dec) return 2;
    if (argc >= 2 && !strcmp(argv[1], "sweep")) {
        int level = atoi(argv[2]); size_t lo = atol(argv[3]), hi = atol(argv[4]);
        int alpha = argc > 5 ? atoi(argv[5]) : 64; uint64_t seed = argc > 6 ? strtoull(argv[6], 0, 0) : 0xC0FFEE;
        int lastnb = -1; size_t firstsplit = 0;
        for (size_t n = lo; n <= hi; n++) {
            /* quiet walk: reuse dorun verbose=0 but need nb; call verbose only on change */
            xs = seed; for (size_t i = 0; i < n; i++) in[i] = (uint8_t)(rnd64() % (uint64_t)alpha);
            size_t elen = compression_encode_buffer(enc, n + 65536, in, n, NULL, (compression_algorithm)(0xE00 | level));
            if (!elen) { printf("n=%zu reject\n", n); continue; }
            size_t pos = 0; int nb = 0;
            while (pos < elen) { uint8_t t = enc[pos]; if (t == 0xFF) { pos++; break; }
                else if (t == 0x00) { uint32_t r = enc[pos+1]|(enc[pos+2]<<8)|(enc[pos+3]<<16)|(enc[pos+4]<<24); nb++; pos += 5 + r; }
                else if (t == 0x01) { uint16_t fo = enc[pos+7]|(enc[pos+8]<<8); nb++; pos += fo + 10; }
                else break; }
            if (nb != lastnb) { printf("n=%zu enc=%zu nblocks=%d\n", n, elen, nb); lastnb = nb; if (nb == 2 && !firstsplit) firstsplit = n; }
        }
        printf("firstsplit=%zu\n", firstsplit);
    } else {
        int level = atoi(argv[1]); size_t n = atol(argv[2]);
        int alpha = argc > 3 ? atoi(argv[3]) : 64; uint64_t seed = argc > 4 ? strtoull(argv[4], 0, 0) : 0xC0FFEE;
        dorun(level, n, alpha, seed, 1);
    }
    return 0;
}
