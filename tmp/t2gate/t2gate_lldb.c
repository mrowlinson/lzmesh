/* t2gate_lldb.c — OWN linked twin for lldb. same gen G. usage: t2gate_lldb len [mutpos] */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static uint64_t s_;
static uint8_t genb(void) {
  s_ ^= s_ >> 12; s_ ^= s_ << 25; s_ ^= s_ >> 27; s_ *= 0x2545F4914F6CDD1DULL;
  return (uint8_t)((s_ & 7) + 'A');
}
static uint16_t u16(const uint8_t *p) { return (uint16_t)(p[0] | (p[1] << 8)); }
static uint32_t u32(const uint8_t *p) { return (uint32_t)(p[0] | (p[1] << 8) | (p[2] << 16) | (p[3] << 24)); }
int main(int argc, char **argv) {
  long len = argc > 1 ? atol(argv[1]) : 31560;
  long mutpos = argc > 2 ? atol(argv[2]) : -1;
  uint8_t *in = malloc(len ? (size_t)len : 1);
  uint8_t *enc = malloc((size_t)len + 4096);
  uint8_t *dec = malloc(len ? (size_t)len : 1);
  s_ = 0x12345;
  for (long i = 0; i < len; i++) in[i] = genb();
  if (mutpos >= 0 && mutpos < len) in[mutpos] = (uint8_t)('A' + ((in[mutpos] - 'A' + 1) % 8));
  size_t e = compression_encode_buffer(enc, (size_t)len + 4096, in, (size_t)len, NULL, COMPRESSION_LZMESH);
  size_t d = e ? compression_decode_buffer(dec, (size_t)len, enc, e, NULL, COMPRESSION_LZMESH) : 0;
  int mok = (d == (size_t)len && (len == 0 || memcmp(in, dec, (size_t)len) == 0));
  size_t pos = 0; int nb = 0;
  while (e > 0 && pos < e) {
    uint8_t tag = enc[pos];
    if (tag == 0xFF) break;
    if (tag == 0x00) { pos += 5 + u32(enc + pos + 1); nb++; }
    else if (tag == 0x01) { pos += u16(enc + pos + 7) + 10; nb++; }
    else break;
  }
  printf("len=%ld enc=%zu dec=%zu mok=%d nb=%d\n", len, e, d, mok, nb);
  return 0;
}
