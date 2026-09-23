// s4_tail.c — identify + valid + MOK. no destroy on provided buf.
#include <stdio.h>
#include <string.h>
#include <stdint.h>
#include <dlfcn.h>
typedef size_t (*enc_fn)(uint8_t*,size_t,const uint8_t*,size_t,void*,int);
typedef size_t (*dec_fn)(uint8_t*,size_t,const uint8_t*,size_t,void*,int);
typedef int (*ident_fn)(void*);
typedef int (*valid_fn)(void*);
static uint8_t in[4096], enc[8192], dec[4096];
int main(void) {
  void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
  if (!h) return 2;
  enc_fn E = (enc_fn)dlsym(h, "compression_encode_buffer");
  dec_fn D = (dec_fn)dlsym(h, "compression_decode_buffer");
  ident_fn ID = (ident_fn)dlsym(h, "compression_stream_identify_algorithm");
  valid_fn VA = (valid_fn)dlsym(h, "compression_stream_is_state_valid");
  int cell = 57;
  memset(in, 'A', 64);
  size_t e5 = E(enc, sizeof enc, in, 64, NULL, 0xE05);
  size_t d5 = D(dec, sizeof dec, enc, e5, NULL, 0xE05);
  int m5 = (d5 == 64 && memcmp(in, dec, 64) == 0);
  int id5 = ID(enc);
  printf("cell %02d identify E05bytes len %zu dec %zu mok %d id %d (0x%x)\n",
    ++cell, e5, d5, m5, id5, id5);
  size_t e8 = E(enc, sizeof enc, in, 64, NULL, 0x801);
  size_t d8 = e8 ? D(dec, sizeof dec, enc, e8, NULL, 0x801) : 0;
  int m8 = (e8 && d8 == 64 && memcmp(in, dec, 64) == 0);
  int id8 = e8 ? ID(enc) : -99;
  printf("cell %02d identify 0801bytes len %zu dec %zu mok %d id %d (0x%x)\n",
    ++cell, e8, d8, m8, id8, id8);
  uint8_t rnd[64]; for (int i = 0; i < 64; i++) rnd[i] = (uint8_t)(i*7+3);
  int idr = ID(rnd);
  printf("cell %02d identify random id %d\n", ++cell, idr);
  int v0 = VA(0);
  printf("cell %02d is_valid NULL %d\n", ++cell, v0);
  uint8_t z[64]; memset(z, 0, sizeof z);
  int vz = VA(z);
  printf("cell %02d is_valid zero %d\n", ++cell, vz);
  // MOK one-shot all levels 4KB (decode+MOK per task e)
  for (int k = 0; k < 4096; k++) in[k] = (uint8_t)(k * 31 + (k >> 8));
  int lz[] = {0xE00,0xE01,0xE05,0xE09};
  for (int i = 0; i < 4; i++) {
    size_t e = E(enc, sizeof enc, in, 4096, NULL, lz[i]);
    size_t d = D(dec, sizeof dec, enc, e, NULL, lz[i]);
    int m = (d == 4096 && memcmp(in, dec, 4096) == 0);
    printf("cell %02d mok M4K %04X enc %zu dec %zu mok %d\n", ++cell, lz[i], e, d, m);
  }
  printf("total_cells %d (s3 57 + s4 %d)\n", cell, cell - 57);
  return 0;
}
