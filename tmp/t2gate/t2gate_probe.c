/* t2gate_probe.c — OWN dlopen harness. gen G: xorshift64* s=0x12345, byte=(s&7)+'A'. */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define ALG 0xE05
static uint64_t s_;
static uint8_t genb(void) {
  s_ ^= s_ >> 12; s_ ^= s_ << 25; s_ ^= s_ >> 27; s_ *= 0x2545F4914F6CDD1DULL;
  return (uint8_t)((s_ & 7) + 'A');
}
static uint64_t fnv(const uint8_t *p, size_t n) {
  uint64_t h = 14695981039346656037ULL;
  for (size_t i = 0; i < n; i++) { h ^= p[i]; h *= 1099511628211ULL; }
  return h;
}
static uint16_t u16(const uint8_t *p) { return (uint16_t)(p[0] | (p[1] << 8)); }
static uint32_t u32(const uint8_t *p) { return (uint32_t)(p[0] | (p[1] << 8) | (p[2] << 16) | (p[3] << 24)); }

int main(int argc, char **argv) {
  if (argc < 2) { fprintf(stderr, "usage: %s len [mutpos]\n", argv[0]); return 2; }
  long len = atol(argv[1]);
  long mutpos = argc > 2 ? atol(argv[2]) : -1;
  if (len < 0 || (mutpos >= 0 && mutpos >= len)) return 2;
  void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
  if (!h) { fprintf(stderr, "dlopen fail\n"); return 2; }
  size_t (*encb)(uint8_t *, size_t, const uint8_t *, size_t, void *, int) = dlsym(h, "compression_encode_buffer");
  size_t (*decb)(uint8_t *, size_t, const uint8_t *, size_t, void *, int) = dlsym(h, "compression_decode_buffer");
  size_t (*dssz)(int) = dlsym(h, "compression_decode_scratch_buffer_size");
  size_t (*essz)(int) = dlsym(h, "compression_encode_scratch_buffer_size");
  if (!encb || !decb || !dssz || !essz) { fprintf(stderr, "dlsym fail\n"); return 2; }
  uint8_t *in = malloc(len ? (size_t)len : 1);
  uint8_t *enc = malloc((size_t)len + 4096);
  uint8_t *dec = malloc(len ? (size_t)len : 1);
  s_ = 0x12345;
  for (long i = 0; i < len; i++) in[i] = genb();
  if (mutpos >= 0) in[mutpos] = (uint8_t)('A' + ((in[mutpos] - 'A' + 1) % 8));
  size_t e = encb(enc, (size_t)len + 4096, in, (size_t)len, NULL, ALG);
  size_t d = e ? decb(dec, (size_t)len, enc, e, NULL, ALG) : 0;
  int mok = (d == (size_t)len && (len == 0 || memcmp(in, dec, (size_t)len) == 0));
  printf("CELL len=%ld mut=%ld\nDS %zu ES %zu\nENC %zu DEC %zu MOK %d\n",
         len, mutpos, dssz(ALG), essz(ALG), e, d, mok);
  /* header walk per KICKOFF + footer per 02/S2.5 */
  size_t pos = 0; int nb = 0; int trail = -1;
  uint64_t f0 = 0, f1 = 0;
  char bs[64][256]; int nbl = 0;
  while (e > 0 && pos < e && nbl < 64) {
    uint8_t tag = enc[pos];
    if (tag == 0xFF) { trail = (pos == e - 1) ? 0 : 1; break; }
    if (tag == 0x00) {
      if (pos + 5 > e) { snprintf(bs[nbl++], 256, "B%d TRUNC", nb); break; }
      uint32_t raw = u32(enc + pos + 1);
      snprintf(bs[nbl], 256, "B%d tag=00 raw=%u enclen=%u fnv=%016llx", nb, raw, raw + 5,
               (unsigned long long)fnv(enc + pos, raw + 5));
      if (nb == 0) f0 = fnv(enc + pos, raw + 5);
      if (nb == 1) f1 = fnv(enc + pos, raw + 5);
      nbl++; nb++; pos += 5 + raw;
    } else if (tag == 0x01) {
      if (pos + 9 > e) { snprintf(bs[nbl++], 256, "B%d TRUNC", nb); break; }
      uint32_t raw = u32(enc + pos + 1);
      uint16_t bo = u16(enc + pos + 5), fo = u16(enc + pos + 7);
      uint16_t fl = 0, tk = 0, ln = 0, li = 0, di = 0;
      if (pos + (size_t)fo + 10 <= e) {
        const uint8_t *f = enc + pos + fo;
        fl = u16(f); tk = u16(f + 2); ln = u16(f + 4); li = u16(f + 6); di = u16(f + 8);
      }
      long spend = (long)tk + ln + li + 5L * di;
      snprintf(bs[nbl], 256,
               "B%d tag=01 raw=%u bitoff=%u footoff=%u enclen=%u flags=%04x tok=%u len=%u lit=%u dist=%u spend=%ld fnv=%016llx",
               nb, raw, bo, fo, fo + 10, fl, tk, ln, li, di, spend,
               (unsigned long long)fnv(enc + pos, fo + 10));
      if (nb == 0) f0 = fnv(enc + pos, fo + 10);
      if (nb == 1) f1 = fnv(enc + pos, fo + 10);
      nbl++; nb++; pos += fo + 10;
    } else {
      snprintf(bs[nbl++], 256, "B%d BADTAG %02x", nb, tag);
      break;
    }
  }
  printf("NB %d TRAIL %d\n", nb, trail);
  for (int i = 0; i < nbl; i++) printf("%s\n", bs[i]);
  printf("F0 %016llx F1 %016llx\n", (unsigned long long)f0, (unsigned long long)f1);
  return 0;
}
