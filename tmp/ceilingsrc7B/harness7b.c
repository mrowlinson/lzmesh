#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
#define L0 ((compression_algorithm)0xE00)

static uint8_t *in, *enc, *dec;

/* block walk per container grammar: 00 raw(5+u32), 01 comp(u16@7 +10), FF end */
static void walk(uint8_t *e, size_t elen) {
    size_t pos = 0, nb = 0;
    while (pos < elen) {
        uint8_t tag = e[pos];
        if (tag == 0xFF) { printf(" END@%zu", pos); break; }
        if (tag == 0x00) {
            if (pos + 5 > elen) { printf(" TRUNC-raw"); break; }
            uint32_t ds = e[pos+1] | (e[pos+2]<<8) | (e[pos+3]<<16) | (e[pos+4]<<24);
            printf(" raw:%u", ds);
            pos += 5 + ds; nb++;
        } else if (tag == 0x01) {
            if (pos + 9 > elen) { printf(" TRUNC-comp"); break; }
            uint32_t ds = e[pos+1] | (e[pos+2]<<8) | (e[pos+3]<<16) | (e[pos+4]<<24);
            uint16_t bo = e[pos+5] | (e[pos+6]<<8);
            uint16_t fo = e[pos+7] | (e[pos+8]<<8);
            printf(" comp:ds=%u,bo=%u,fo=%u", ds, bo, fo);
            pos += fo + 10; nb++;
        } else { printf(" BADTAG@%zu=%02x", pos, tag); break; }
        if (nb > 40) { printf(" ..."); break; }
    }
}

static void one(size_t n, compression_algorithm sel, const char *fill) {
    memset(in, fill[0] == 'z' ? 0 : 'A', n);
    size_t cap = n + 70000;
    size_t e = compression_encode_buffer(enc, cap, in, n, NULL, sel);
    size_t d = e ? compression_decode_buffer(dec, n ? n : 1, enc, e, NULL, COMPRESSION_LZMESH) : 0;
    int ok = (d == n) && (n == 0 || memcmp(in, dec, n) == 0);
    printf("n=%7zu sel=0x%x %s enc=%6zu dec=%7zu ok=%d |", n, (unsigned)sel, fill, e, d, ok);
    if (e) walk(enc, e);
    printf("\n");
    fflush(stdout);
}

int main(int argc, char **argv) {
    size_t big = 300000;
    in = malloc(big); enc = malloc(big + 70000); dec = malloc(big);
    /* default sweep: T1/T2/T3 bands + big chain */
    size_t list[] = {
        /* T1 band guess ~16385 */
        16380,16381,16382,16383,16384,16385,16386,16387,16388,16389,16390,
        /* T2 band guess ~49153 */
        49148,49149,49150,49151,49152,49153,49154,49155,49156,49157,49158,49159,49160,
        /* T3 band guess ~111601 */
        111596,111597,111598,111599,111600,111601,111602,111603,111604,111605,111606,
        /* big chain */
        250000
    };
    size_t nl = sizeof(list)/sizeof(list[0]);
    if (argc > 1) { /* custom sizes */
        for (int i = 1; i < argc; i++) one((size_t)atoll(argv[i]), L0, "zeros");
    } else {
        for (size_t i = 0; i < nl; i++) one(list[i], L0, "zeros");
    }
    printf("dec_scratch=%zu enc_scratch=%zu\n",
        compression_decode_scratch_buffer_size(COMPRESSION_LZMESH),
        compression_encode_scratch_buffer_size(COMPRESSION_LZMESH));
    return 0;
}
