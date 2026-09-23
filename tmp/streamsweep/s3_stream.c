// s3_stream.c — streaming vs LZMESH, 40+ cells. no compression.h.
#include <stdio.h>
#include <string.h>
#include <stdint.h>
#include <dlfcn.h>
typedef struct { void *dst; size_t ndst; void *src; size_t nsrc; void *state; } CS;
typedef int (*init_fn)(CS*,int,int);
typedef int (*dest_fn)(CS*);
typedef int (*reinit_fn)(CS*,int,int);
typedef size_t (*ges_fn)(int);
typedef size_t (*gds_fn)(int);
typedef size_t (*gss_fn)(CS*);
typedef int (*ident_fn)(void*);
typedef int (*valid_fn)(void*);
typedef int (*initbuf_fn)(CS*,int,int,void*,size_t);
typedef size_t (*enc_fn)(uint8_t*,size_t,const uint8_t*,size_t,void*,int);
static uint8_t in[4096], enc[8192];
int main(void) {
  void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
  if (!h) return 2;
  init_fn SI = (init_fn)dlsym(h, "compression_stream_init");
  dest_fn SD = (dest_fn)dlsym(h, "compression_stream_destroy");
  reinit_fn SR = (reinit_fn)dlsym(h, "compression_stream_reinit");
  ges_fn GE = (ges_fn)dlsym(h, "compression_stream_get_encode_state_size");
  gds_fn GD = (gds_fn)dlsym(h, "compression_stream_get_decode_state_size");
  gss_fn GS = (gss_fn)dlsym(h, "compression_stream_get_state_size");
  ident_fn ID = (ident_fn)dlsym(h, "compression_stream_identify_algorithm");
  valid_fn VA = (valid_fn)dlsym(h, "compression_stream_is_state_valid");
  initbuf_fn SB = (initbuf_fn)dlsym(h, "compression_stream_init_with_state_buffer");
  enc_fn E = (enc_fn)dlsym(h, "compression_encode_buffer");
  int cell = 0;
  // 1-8: LZMESH init enc/dec, 4 levels
  int lz[] = {0xE00,0xE01,0xE05,0xE09};
  for (int i = 0; i < 4; i++) for (int op = 0; op < 2; op++) {
    CS s; memset(&s, 0, sizeof s);
    int r = SI(&s, op, lz[i]);
    printf("cell %02d init op%d %04X ret %d state %p\n", ++cell, op, lz[i], r, s.state);
    int d = SD(&s);
    printf("cell %02d destroy after-fail op%d %04X ret %d\n", ++cell, op, lz[i], d);
  }
  // 9 dispatcher ids, enc only (init+destroy+gss+valid)
  int ok9[] = {0x100,0x205,0x306,0x801,0x802,0x891,0x900,0x901,0xB02};
  for (int i = 0; i < 9; i++) {
    CS s; memset(&s, 0, sizeof s);
    int r = SI(&s, 0, ok9[i]);
    size_t gs = GS(&s);
    int v = s.state ? VA(s.state) : -9;
    printf("cell %02d init enc %04X ret %d state %p gss %zu valid %d\n",
      ++cell, ok9[i], r, s.state, gs, v);
    int d = SD(&s);
    printf("cell %02d destroy enc %04X ret %d\n", ++cell, ok9[i], d);
  }
  // dec init for 3 controls
  int c3[] = {0x100,0x801,0x900};
  for (int i = 0; i < 3; i++) {
    CS s; memset(&s, 0, sizeof s);
    int r = SI(&s, 1, c3[i]);
    printf("cell %02d init dec %04X ret %d state %p\n", ++cell, c3[i], r, s.state);
    SD(&s);
  }
  // rejects
  int rj[] = {0xE02,0xD05,0x000,0xFFFF,0xE05};
  for (int i = 0; i < 5; i++) {
    CS s; memset(&s, 0, sizeof s);
    int r = SI(&s, 0, rj[i]);
    printf("cell %02d init rej %04X ret %d\n", ++cell, rj[i] & 0xFFFF, r);
    if (s.state) SD(&s);
  }
  // ges/gds
  for (int i = 0; i < 4; i++) {
    printf("cell %02d ges/gds %04X %zu/%zu\n", ++cell, lz[i], GE(lz[i]), GD(lz[i]));
  }
  int gok[] = {0x100,0x205,0x801,0x900,0x306,0xB02};
  for (int i = 0; i < 6; i++) {
    printf("cell %02d ges/gds %04X %zu/%zu\n", ++cell, gok[i], GE(gok[i]), GD(gok[i]));
  }
  // reinit: fresh + live
  {
    CS s; memset(&s, 0, sizeof s);
    int r = SR(&s, 0, 0xE05);
    printf("cell %02d reinit fresh E05 ret %d\n", ++cell, r);
    memset(&s, 0, sizeof s);
    r = SR(&s, 0, 0x801);
    printf("cell %02d reinit fresh 0801 ret %d state %p\n", ++cell, r, s.state);
    if (s.state) SD(&s);
    // live: init 0801 then reinit E05 (should fail, state stays?)
    memset(&s, 0, sizeof s);
    int i0 = SI(&s, 0, 0x801);
    void *st0 = s.state;
    int rr = SR(&s, 0, 0xE05);
    printf("cell %02d reinit live 0801->E05 init %d reinit %d st0 %p st1 %p\n",
      ++cell, i0, rr, st0, s.state);
    SD(&s);
  }
  // init_with_state_buffer
  {
    static uint8_t buf[1<<20];
    CS s; memset(&s, 0, sizeof s);
    int r = SB(&s, 0, 0xE05, buf, sizeof buf);
    printf("cell %02d initbuf E05 ret %d\n", ++cell, r);
    memset(&s, 0, sizeof s);
    size_t need = GE(0x801);
    int r2 = SB(&s, 0, 0x801, buf, need ? need : sizeof buf);
    printf("cell %02d initbuf 0801 need %zu ret %d state %p\n", ++cell, need, r2, s.state);
    if (s.state) SD(&s);
  }
  // identify: E05 bytes vs 0801 bytes (need 0801 one-shot? use E for 0801? E is generic encode)
  {
    memset(in, 'A', 64);
    size_t e5 = E(enc, sizeof enc, in, 64, NULL, 0xE05);
    int id5 = ID(enc);
    printf("cell %02d identify E05bytes len %zu id %d (0x%x)\n", ++cell, e5, id5, id5);
    // 0801 one-shot via same E with alg 0801? may work (other codec). try.
    size_t e8 = E(enc, sizeof enc, in, 64, NULL, 0x801);
    int id8 = e8 ? ID(enc) : -99;
    printf("cell %02d identify 0801bytes len %zu id %d (0x%x)\n", ++cell, e8, id8, id8);
    uint8_t rnd[64]; for (int i = 0; i < 64; i++) rnd[i] = (uint8_t)(i*7+3);
    int idr = ID(rnd);
    printf("cell %02d identify random id %d\n", ++cell, idr);
  }
  // is_valid edge
  {
    int v0 = VA(0);
    printf("cell %02d is_valid NULL %d\n", ++cell, v0);
    uint8_t z[64]; memset(z, 0, sizeof z);
    int vz = VA(z);
    printf("cell %02d is_valid zero %d\n", ++cell, vz);
  }
  printf("total_cells %d\n", cell);
  return 0;
}
