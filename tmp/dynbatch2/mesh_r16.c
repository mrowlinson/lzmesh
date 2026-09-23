/* d5d probe: rand16-40k (seed base+1) hits dist%16=14 remainder path.
 * build: xcrun clang -g -O0 -o mesh_r16 mesh_r16.c -lcompression
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static uint8_t in[1 << 20], enc[1 << 21], dec[1 << 20];
static uint64_t rngstate;
static uint64_t rng(void) { rngstate ^= rngstate << 13; rngstate ^= rngstate >> 7; rngstate ^= rngstate << 17; return rngstate; }
static uint16_t rd16(const uint8_t *p) { return (uint16_t)(p[0] | (p[1] << 8)); }
static uint32_t rd32(const uint8_t *p) { return (uint32_t)p[0] | ((uint32_t)p[1] << 8) | ((uint32_t)p[2] << 16) | ((uint32_t)p[3] << 24); }
int main(void) {
    rngstate = 0x12345678abcdefULL + 1;
    size_t n = 40000;
    for (size_t i = 0; i < n; i++) in[i] = (uint8_t)(rng() % 16);
    size_t e = compression_encode_buffer(enc, sizeof enc, in, n, NULL, COMPRESSION_LZMESH);
    printf("n=%zu enc=%zu\n", n, e);
    size_t pos = 0; int nb = 0;
    while (pos < e) {
        uint8_t tag = enc[pos];
        if (tag == 0xFF) { printf("end@%zu\n", pos); break; }
        if (tag == 0x01) {
            uint32_t ds = rd32(enc + pos + 1);
            uint16_t bo = rd16(enc + pos + 5), fo = rd16(enc + pos + 7);
            const uint8_t *f = enc + pos + fo;
            nb++;
            printf("blk%d ds=%u flags=0x%04x tok=%u len=%u lit=%u dist=%u dist%%16=%u\n", nb, ds,
                   rd16(f), rd16(f+2), rd16(f+4), rd16(f+6), rd16(f+8), rd16(f+8)%16);
            pos += fo + 10;
        } else { printf("tag 0x%02x\n", tag); break; }
    }
    printf("BEFORE-DECODE\n"); fflush(stdout);
    size_t d = compression_decode_buffer(dec, sizeof dec, enc, e, NULL, COMPRESSION_LZMESH);
    printf("AFTER-DECODE dec=%zu match=%d\n", d, (d == n && memcmp(in, dec, n) == 0));
    return 0;
}
