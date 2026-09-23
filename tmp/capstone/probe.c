/* probe.c — self-built Mach-O smoke target for capstone-track scripts.
   bitpump: 64-bit shift-or accumulator + counted loop + global const refs.
   n comes from argv so the loop survives inlining/unrolling at -O1. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

extern const uint32_t gBucket[8];
extern const uint8_t gOrder[8];
extern const uint64_t gMagic;

uint64_t bitpump(const uint8_t *p, uint64_t n) {
    uint64_t acc = gMagic ^ gBucket[3];
    for (uint64_t i = 0; i < n; i++)
        acc = (acc << 8) | p[i];
    return acc ^ gOrder[n & 7];
}

int main(int argc, char **argv) {
    static const uint8_t msg[9] = {9, 8, 7, 6, 5, 4, 3, 2, 1};
    uint64_t n = argc > 1 ? (uint64_t)atoi(argv[1]) : 9;
    if (n > 9)
        n = 9;
    uint64_t r = bitpump(msg, n);
    printf("r=%llu bucket=%u\n", (unsigned long long)r, gBucket[5]);
    return (int)(r & 1);
}
