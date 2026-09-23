/* pack9 smoke: emit at arbitrary level (throwaway). Usage: smoke <name> <in_hex> <level> */
#include <stdio.h>
#include <string.h>
#include "lzmesh.h"
unsigned lzmesh_pack1_selftest_pack1(void);
size_t lzmesh_encode(uint8_t *dst, size_t dst_capacity,
                     const uint8_t *src, size_t src_size,
                     void *scratch, int level);
static int hexch(char c) {
    if (c >= '0' && c <= '9') return c - '0';
    if (c >= 'a' && c <= 'f') return c - 'a' + 10;
    return -1;
}
static uint8_t IN[8192], EMIT[16384];
int main(int argc, char **argv) {
    size_t nn = 0, w, i; int level;
    if (argc != 4) return 2;
    sscanf(argv[3], "%i", &level);
    nn = strlen(argv[2]) / 2;
    for (i = 0; i < nn; i++)
        IN[i] = (uint8_t)((hexch(argv[2][2*i]) << 4) | hexch(argv[2][2*i+1]));
    w = lzmesh_encode(EMIT, sizeof EMIT, IN, nn, NULL, level);
    printf("%s level=0x%x in=%u emit=%u tag=%02x\n", argv[1], level,
        (unsigned)nn, (unsigned)w, w ? EMIT[0] : 0xee);
    return 0;
}
