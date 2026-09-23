/* dynbatch decode probe: ONE deterministic HUFFMAN-mode stream, then decode.
 * argv: text (default, lit HUFFMAN/110) | rand4 (lit/379 tok/2713 dist/2658)
 * build: xcrun clang -g -O0 -o mesh_batch mesh_batch.c -lcompression
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

static uint8_t in[1 << 20], enc[1 << 21], dec[1 << 20];
static uint64_t rngstate;
static uint64_t rng(void) { rngstate ^= rngstate << 13; rngstate ^= rngstate >> 7; rngstate ^= rngstate << 17; return rngstate; }

static uint16_t rd16(const uint8_t *p) { return (uint16_t)(p[0] | (p[1] << 8)); }
static uint32_t rd32(const uint8_t *p) { return (uint32_t)p[0] | ((uint32_t)p[1] << 8) | ((uint32_t)p[2] << 16) | ((uint32_t)p[3] << 24); }

static void dump_blocks(const uint8_t *e, size_t elen) {
    size_t pos = 0;
    int nb = 0;
    while (pos < elen) {
        uint8_t tag = e[pos];
        if (tag == 0xFF) { printf("end@%zu\n", pos); return; }
        if (tag == 0x00) { uint32_t ds = rd32(e + pos + 1); nb++; pos += 5 + ds; printf("blk%d raw ds=%u\n", nb, ds); }
        else if (tag == 0x01) {
            uint32_t ds = rd32(e + pos + 1);
            uint16_t bo = rd16(e + pos + 5), fo = rd16(e + pos + 7);
            const uint8_t *f = e + pos + fo;
            nb++;
            printf("blk%d comp ds=%u bo=%u fo=%u region=%d flags=0x%04x tok=%u len=%u lit=%u dist=%u\n",
                   nb, ds, bo, fo, (int)fo - (int)bo, rd16(f), rd16(f + 2), rd16(f + 4), rd16(f + 6), rd16(f + 8));
            pos += fo + 10;
        } else { printf("badtag 0x%02x\n", tag); return; }
    }
}

int main(int argc, char **argv) {
    const char *which = argc > 1 ? argv[1] : "text";
    size_t n = 0;
    if (!strcmp(which, "rand4")) {
        rngstate = 0x12345678abcdefULL;
        n = 40000;
        for (size_t i = 0; i < n; i++) in[i] = (uint8_t)(rng() % 4);
    } else {
        const char *sent = "the quick brown fox jumps over the lazy dog. LZMESH combines LZ77 with length-limited Huffman coding and a lazy match parser. ";
        size_t sl = strlen(sent);
        while (n + sl <= sizeof in && n < 60000) { memcpy(in + n, sent, sl); n += sl; }
    }
    size_t e = compression_encode_buffer(enc, sizeof enc, in, n, NULL, COMPRESSION_LZMESH);
    printf("input=%s n=%zu enc=%zu\n", which, n, e);
    if (!e) { printf("encode failed\n"); return 1; }
    dump_blocks(enc, e);
    printf("BEFORE-DECODE\n"); fflush(stdout);
    size_t d = compression_decode_buffer(dec, sizeof dec, enc, e, NULL, COMPRESSION_LZMESH);
    printf("AFTER-DECODE dec=%zu match=%d\n", d, (d == n && memcmp(in, dec, n) == 0));
    return 0;
}
