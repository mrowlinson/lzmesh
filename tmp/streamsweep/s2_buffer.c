// s2_buffer.c — one-shot positive control, E00/E01/E05/E09. no compression.h.
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#include <stdint.h>
#include <dlfcn.h>
typedef size_t (*enc_fn)(uint8_t*,size_t,const uint8_t*,size_t,void*,int);
typedef size_t (*dec_fn)(uint8_t*,size_t,const uint8_t*,size_t,void*,int);
typedef size_t (*sz_fn)(int);
static uint8_t in[1<<16], enc[1<<17], dec[1<<16];
int main(void) {
  void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
  if (!h) { printf("FATAL dlopen\n"); return 2; }
  enc_fn E = (enc_fn)dlsym(h, "compression_encode_buffer");
  dec_fn D = (dec_fn)dlsym(h, "compression_decode_buffer");
  sz_fn ES = (sz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
  sz_fn DS = (sz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
  int ids[] = {0xE00,0xE01,0xE05,0xE09};
  for (int i = 0; i < 4; i++) {
    int a = ids[i];
    printf("id %04X ess %zu dss %zu\n", a, ES(a), DS(a));
  }
  // rejects
  int rej[] = {0xE02,0xE03,0xE04,0xE06,0xE0A,0xE0F};
  for (int i = 0; i < 6; i++) {
    int a = rej[i];
    printf("rej %04X ess %zu dss %zu\n", a, ES(a), DS(a));
  }
  // 64B A-run all levels
  memset(in, 'A', 64);
  for (int i = 0; i < 4; i++) {
    int a = ids[i];
    size_t e = E(enc, sizeof enc, in, 64, NULL, a);
    size_t d = D(dec, sizeof dec, enc, e, NULL, a);
    int m = (d == 64 && memcmp(in, dec, 64) == 0);
    printf("cell A64 %04X enc %zu dec %zu match %d head %02x%02x%02x%02x\n",
      a, e, d, m, enc[0],enc[1],enc[2],enc[3]);
  }
  // 4KB mixed all levels
  for (int k = 0; k < 4096; k++) in[k] = (uint8_t)(k * 31 + (k >> 8));
  for (int i = 0; i < 4; i++) {
    int a = ids[i];
    size_t e = E(enc, sizeof enc, in, 4096, NULL, a);
    size_t d = D(dec, sizeof dec, enc, e, NULL, a);
    int m = (d == 4096 && memcmp(in, dec, 4096) == 0);
    printf("cell M4K %04X enc %zu dec %zu match %d\n", a, e, d, m);
  }
  // edges E05
  {
    size_t e0 = E(enc, sizeof enc, in, 0, NULL, 0xE05);
    printf("edge enc0 E05 %zu byte0 %02x\n", e0, e0?enc[0]:0);
    uint8_t one[1] = {'A'};
    size_t e1 = E(enc, sizeof enc, one, 1, NULL, 0xE05);
    printf("edge enc1 E05 %zu bytes %02x%02x%02x%02x%02x%02x%02x\n", e1,
      enc[0],enc[1],enc[2],enc[3],enc[4],enc[5],enc[6]);
    // trunc: encode 64B then decode prefix
    memset(in, 'A', 64);
    size_t ef = E(enc, sizeof enc, in, 64, NULL, 0xE05);
    size_t dt = D(dec, sizeof dec, enc, ef > 4 ? ef - 4 : 0, NULL, 0xE05);
    printf("edge trunc E05 full %zu cut %zu dec %zu\n", ef, ef-4, dt);
    // tiny dst
    size_t ds = D(dec, 8, enc, ef, NULL, 0xE05);
    printf("edge tinydst E05 cap8 ret %zu head %02x%02x\n", ds, dec[0], dec[1]);
  }
  return 0;
}
