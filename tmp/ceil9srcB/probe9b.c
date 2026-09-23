/* probe9b.c — own harness for CEIL9SRC-B host confirm (Apple libcompression ONLY).
 * build: xcrun clang -g -O0 -o probe9b probe9b.c -lcompression
 * usage: ./probe9b <level 0|1|5|9> <nbytes> <pattern zero|alph4> [seed]
 * prints: enc size, block walk, per-block footer counts/sum/over/tot, roundtrip match.
 * Budget B per block idx: [16384,32768,62448,...]. tot = r32(tc)+r32(lc)+r32(litc)+r32(dc)+r32(4dc)+2576.
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static uint32_t rng_state;
static uint32_t rng_next(void) { rng_state = rng_state * 1103515245u + 12345u; return (rng_state >> 16) & 0x7fff; }
static size_t r32(size_t x) { return (x + 31) & ~(size_t)31; }
static uint16_t rd16(uint8_t *p) { return (uint16_t)(p[0] | (p[1] << 8)); }
static uint32_t rd32(uint8_t *p) { return (uint32_t)(p[0] | (p[1] << 8) | (p[2] << 16) | (p[3] << 24)); }
int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: %s level n pattern [seed]\n", argv[0]); return 2; }
    int level = atoi(argv[1]);
    size_t n = (size_t)atoll(argv[2]);
    const char *pat = argv[3];
    rng_state = (argc > 4) ? (uint32_t)atoi(argv[4]) : 777u;
    compression_algorithm sel = (compression_algorithm)(0xE00 + level);
    uint8_t *in = malloc(n ? n : 1), *enc = malloc(n + 4096 + 65536), *dec = malloc(n ? n : 1);
    if (!in || !enc || !dec) { fprintf(stderr, "oom\n"); return 2; }
    if (!strcmp(pat, "alph4")) { for (size_t i = 0; i < n; i++) in[i] = (uint8_t)(rng_next() & 3); }
    else memset(in, 0, n);
    size_t e = compression_encode_buffer(enc, n + 4096 + 65536, in, n, NULL, sel);
    printf("sel=0x%x n=%zu enc=%zu\n", 0xE00 + level, n, e);
    if (!e) { printf("ENC0\n"); return 0; }
    /* walk */
    size_t pos = 0; int bi = 0; size_t dsum = 0;
    static const size_t B[] = {16384, 32768, 62448, 62448, 62448, 62448, 62448, 62448};
    while (pos < e) {
        uint8_t tag = enc[pos];
        if (tag == 0xFF) { printf("END@%zu trail=%zu\n", pos, e - pos - 1); pos++; break; }
        if (tag == 0x00) {
            uint32_t ds = rd32(enc + pos + 1);
            printf("b%d RAW ds=%u len=%u\n", bi, ds, 5 + ds);
            dsum += ds; pos += 5 + ds; bi++; continue;
        }
        if (tag != 0x01) { printf("BADTAG 0x%02x @%zu\n", tag, pos); break; }
        uint32_t ds = rd32(enc + pos + 1);
        uint16_t bo = rd16(enc + pos + 5), fo = rd16(enc + pos + 7);
        uint8_t *f = enc + pos + fo;
        uint16_t fl = rd16(f), tc = rd16(f + 2), lc = rd16(f + 4), litc = rd16(f + 6), dc = rd16(f + 8);
        size_t sum = (size_t)tc + lc + litc + (size_t)5 * dc;
        size_t b = (bi < 8) ? B[bi] : 62448;
        long over = (long)sum - (long)b;
        size_t tot = r32(tc) + r32(lc) + r32(litc) + r32(dc) + r32((size_t)4 * dc) + 2576;
        printf("b%d COMP ds=%u bo=%u fo=%u flags=0x%04x tc=%u lc=%u litc=%u dc=%u sum=%zu B=%zu over=%+ld tot=%zu\n",
               bi, ds, bo, fo, fl, tc, lc, litc, dc, sum, b, over, tot);
        dsum += ds; pos += fo + 10; bi++;
    }
    printf("dsum=%zu walkend=%zu\n", dsum, pos);
    size_t d = compression_decode_buffer(dec, n, enc, e, NULL, COMPRESSION_LZMESH);
    printf("dec=%zu match=%d\n", d, (d == n && !memcmp(in, dec, n)) ? 1 : 0);
    return 0;
}
