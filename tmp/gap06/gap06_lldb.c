// gap06_lldb.c — minimal Apple-decode driver for lldb TEXT-only census.
// build: xcrun clang -g -O0 -o gap06_lldb gap06_lldb.c -lcompression
#include <compression.h>
#include <stdio.h>
#include <string.h>
#include <stdint.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
// raw5: 00 05 00 00 00 41 42 43 44 45 FF
static uint8_t raw5[] = {0,5,0,0,0,0x41,0x42,0x43,0x44,0x45,0xFF};
// V0: 01 0f000000 0c00 0c00 41 07 05 | flags0 tc1 lc1 lit1 dc0 | FF
static uint8_t v0[] = {1,15,0,0,0,12,0,12,0,0x41,7,5,
  0,0, 1,0, 1,0, 1,0, 0,0, 0xFF};
static uint8_t dst[128];
int main(void) {
    memset(dst, 0xCC, sizeof dst);
    size_t r1 = compression_decode_buffer(dst, sizeof dst, raw5, sizeof raw5,
                                          NULL, COMPRESSION_LZMESH);
    printf("raw5 ret=%zu %02x%02x%02x%02x%02x\n", r1, dst[0],dst[1],dst[2],dst[3],dst[4]);
    memset(dst, 0xCC, sizeof dst);
    size_t r2 = compression_decode_buffer(dst, sizeof dst, v0, sizeof v0,
                                          NULL, COMPRESSION_LZMESH);
    printf("v0 ret=%zu %02x%02x\n", r2, dst[0], dst[14]);
    return (r1 == 5 && r2 == 15) ? 0 : 1;
}
