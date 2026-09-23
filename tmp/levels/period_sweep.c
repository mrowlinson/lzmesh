/* period_sweep — match-finding evidence per level. Own code.
 * For periods P in list, generate P-periodic bytes (alphabet cycling), encode at 4 sels.
 * Also tests distance sensitivity: single repeat at distance D.
 * Build: xcrun clang -O2 -o period_sweep period_sweep.c -lcompression
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static size_t enc_size(uint8_t *in, size_t n, int sel) {
    size_t cap = n + 65536 + 1024;
    if (cap < 131072) cap = 131072;
    uint8_t *enc = malloc(cap);
    size_t e = compression_encode_buffer(enc, cap, in, n, NULL, (compression_algorithm)sel);
    free(enc);
    return e;
}

int main(void) {
    int sels[] = {0xE00,0xE01,0xE05,0xE09};
    /* Part 1: period sweep at 64k, alphabet = period bytes cycling A.. */
    printf("===period-sweep-64k-alphabet-capped26===\n");
    printf("period,e00,e01,e05,e09\n");
    int periods[] = {1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,23,31,32,33,48,63,64,65,96,127,128,129,200,255,256,257,511,512,1000,1024,4096};
    int np = sizeof(periods)/sizeof(periods[0]);
    size_t n = 65536;
    uint8_t *b = malloc(n);
    for (int pi = 0; pi < np; pi++) {
        int P = periods[pi];
        for (size_t i = 0; i < n; i++) b[i] = (uint8_t)('A' + (i % P) % 26);
        size_t es[4];
        for (int si = 0; si < 4; si++) es[si] = enc_size(b, n, sels[si]);
        printf("%d,%zu,%zu,%zu,%zu\n", P, es[0],es[1],es[2],es[3]);
    }
    /* Part 2: period sweep with full-byte alphabet (i%P as byte value) */
    printf("===period-sweep-64k-byteval===\n");
    printf("period,e00,e01,e05,e09\n");
    for (int pi = 0; pi < np; pi++) {
        int P = periods[pi];
        for (size_t i = 0; i < n; i++) b[i] = (uint8_t)((i % P) & 0xFF);
        size_t es[4];
        for (int si = 0; si < 4; si++) es[si] = enc_size(b, n, sels[si]);
        printf("%d,%zu,%zu,%zu,%zu\n", P, es[0],es[1],es[2],es[3]);
    }
    /* Part 3: size sweep for P=64 capped26 (the anomaly) */
    printf("===p64-capped26-size-sweep===\n");
    printf("size,e00,e01,e05,e09\n");
    size_t sizes[] = {1024,2048,4096,8192,16384,32768,65536,131072,262144};
    for (unsigned si2 = 0; si2 < sizeof(sizes)/sizeof(sizes[0]); si2++) {
        size_t nn = sizes[si2];
        uint8_t *bb = malloc(nn);
        for (size_t i = 0; i < nn; i++) bb[i] = (uint8_t)('A' + (i % 64) % 26);
        size_t es[4];
        for (int si = 0; si < 4; si++) es[si] = enc_size(bb, nn, sels[si]);
        printf("%zu,%zu,%zu,%zu,%zu\n", nn, es[0],es[1],es[2],es[3]);
        free(bb);
    }
    /* Part 4: match-length sweep — 'A'*L + 'B'*L? Actually single match: prefix random then repeat */
    /* Simpler: zeros with one distinct byte every L? Use: base pattern + copy at distance */
    printf("===distance-sweep-8k-match-1k===\n");
    /* construct: 1KB random block at offset 0, then zeros, then same 1KB at offset D */
    {
        size_t total = 65536;
        uint8_t *buf = malloc(total);
        /* deterministic random block */
        uint64_t xs = 0xC0FFEE123456789ULL;
        uint8_t blk[1024];
        for (int w = 0; w < 10; w++) { xs ^= xs>>12; xs^=xs<<25; xs^=xs>>27; xs*=0x2545F4914F6CDD1DULL; }
        for (int i = 0; i < 1024;) {
            xs ^= xs>>12; xs^=xs<<25; xs^=xs>>27; xs*=0x2545F4914F6CDD1DULL;
            for (int k = 0; k < 8 && i < 1024; k++, i++) blk[i]=(xs>>(k*8))&0xFF;
        }
        int dists[] = {1024,2048,4096,8192,16384,32768,50000,60000};
        printf("dist,e00,e01,e05,e09\n");
        for (unsigned di = 0; di < sizeof(dists)/sizeof(dists[0]); di++) {
            int D = dists[di];
            memset(buf, 'z', total);
            memcpy(buf, blk, 1024);
            if (D+1024 <= (int)total) memcpy(buf+D, blk, 1024);
            size_t es[4];
            for (int si = 0; si < 4; si++) es[si] = enc_size(buf, total, sels[si]);
            printf("%d,%zu,%zu,%zu,%zu\n", D, es[0],es[1],es[2],es[3]);
        }
        free(buf);
    }
    /* Part 5: match-length sweep — repeat length L at fixed distance 4096 */
    printf("===length-sweep-dist4096===\n");
    printf("len,e00,e01,e05,e09\n");
    {
        size_t total = 16384;
        uint8_t *buf = malloc(total);
        int lens[] = {2,4,6,8,9,10,16,32,64,128,256,512,1024,2048,4096};
        for (unsigned li = 0; li < sizeof(lens)/sizeof(lens[0]); li++) {
            int L = lens[li];
            /* fill with distinct pattern to avoid accidental matches: use counter bytes */
            for (size_t i = 0; i < total; i++) buf[i] = (uint8_t)((i*31 + i/256) & 0xFF);
            /* plant match: copy buf[0..L) to buf[4096..4096+L) */
            if (4096+L <= (int)total) memcpy(buf+4096, buf, L);
            size_t es[4];
            for (int si = 0; si < 4; si++) es[si] = enc_size(buf, total, sels[si]);
            printf("%d,%zu,%zu,%zu,%zu\n", L, es[0],es[1],es[2],es[3]);
        }
        free(buf);
    }
    free(b);
    return 0;
}
