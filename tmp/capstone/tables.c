/* tables.c — const data TU for the smoke target (separate TU forces
   real adrp+ldr refs from probe.c instead of same-TU constant folding). */
#include <stdint.h>

const uint32_t gBucket[8] = {0, 8, 16, 32, 64, 128, 256, 512};
const uint8_t gOrder[8] = {3, 1, 4, 0, 7, 2, 6, 5};
const uint64_t gMagic = 0x123456789abcdefULL;
