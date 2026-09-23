/* ceil_probe.c — OWN harness. Single compressed block, all-RAW modes.
 * usage: ceil_probe R M newdist   (R=lit run, M=match len, newdist 0/1)
 * shape: litc=R+1 tc=1 dc=newdist lc=escape bytes; token lit-esc + len-esc.
 * ds=R+1+M; bo=fo=9+litc+1+lc+dc; dist d=1 (new) or rep0.
 * build: xcrun clang -g -O0 -o ceil_probe ceil_probe.c -lcompression
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

static size_t enc_extra(uint8_t *p, uint32_t v) {
    if (v < 255) { p[0] = (uint8_t)v; return 1; }
    p[0] = 0xFF;
    p[1] = v & 0xFF; p[2] = (v >> 8) & 0xFF;
    p[3] = (v >> 16) & 0xFF; p[4] = (v >> 24) & 0xFF;
    return 5;
}

int main(int argc, char **argv) {
    if (argc != 4) { fprintf(stderr, "usage: %s R M newdist\n", argv[0]); return 2; }
    long R = atol(argv[1]), M = atol(argv[2]);
    int nd = atoi(argv[3]);
    if (R < 3 || M < 2) { fprintf(stderr, "need R>=3 M>=2\n"); return 2; }

    uint32_t litc = (uint32_t)(R + 1);
    uint32_t mc = (uint32_t)(M - 2);
    uint32_t esc = nd ? 31u : 7u;
    if (mc < esc) { fprintf(stderr, "need M-2>=esc\n"); return 2; }
    uint8_t lenbuf[10];
    size_t n1 = enc_extra(lenbuf, (uint32_t)(R - 3));
    size_t n2 = enc_extra(lenbuf + n1, mc - esc);
    uint32_t lc = (uint32_t)(n1 + n2);
    uint32_t dc = nd ? 1u : 0u;
    uint8_t tok = nd ? (uint8_t)(0xC0 | 0x20 | 0x1F)
                     : (uint8_t)(0xC0 | 0x00 | 0x07); /* rep0 */
    uint32_t bo = 9 + litc + 1 + lc + dc;
    uint32_t ds = (uint32_t)(1 + R + M);
    if (bo > 65535) { fprintf(stderr, "bo overflow\n"); return 2; }

    size_t blen = bo + 10 + 1; /* +footer +END */
    uint8_t *enc = malloc(blen);
    uint8_t *p = enc;
    *p++ = 0x01;
    p[0] = ds & 0xFF; p[1] = (ds >> 8) & 0xFF;
    p[2] = (ds >> 16) & 0xFF; p[3] = (ds >> 24) & 0xFF; p += 4;
    p[0] = bo & 0xFF; p[1] = (bo >> 8) & 0xFF; p += 2;
    p[0] = bo & 0xFF; p[1] = (bo >> 8) & 0xFF; p += 2;
    memset(p, 0x41, litc); p += litc;
    *p++ = tok;
    memcpy(p, lenbuf, lc); p += lc;
    if (dc) *p++ = 0x00; /* d=1: sb0 low0 */
    /* footer: flags tc lc litc dc */
    *p++ = 0x00; *p++ = 0x00;
    *p++ = 1; *p++ = 0;
    *p++ = lc & 0xFF; *p++ = (lc >> 8) & 0xFF;
    *p++ = litc & 0xFF; *p++ = (litc >> 8) & 0xFF;
    *p++ = dc & 0xFF; *p++ = (dc >> 8) & 0xFF;
    *p++ = 0xFF;
    if ((size_t)(p - enc) != blen) { fprintf(stderr, "build miscount\n"); return 2; }

    uint8_t *dec = malloc(ds + 16);
    memset(dec, 0xCC, ds + 16);
    size_t d = compression_decode_buffer(dec, ds, enc, blen, NULL, COMPRESSION_LZMESH);
    int ok = (d == (size_t)ds);
    int match = 1;
    if (ok) { for (uint32_t i = 0; i < ds; i++) if (dec[i] != 0x41) { match = 0; break; } }
    printf("R=%ld M=%ld nd=%d ds=%u bo=%u lc=%u ret=%zu accept=%d match=%d\n",
           R, M, nd, ds, bo, lc, d, ok, match);
    free(enc); free(dec);
    return 0;
}
