#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <dlfcn.h>
#include <stdint.h>
typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);
int main(int argc, char** argv) {
  if (argc < 4) { fprintf(stderr, "usage: %s <src> <dstcap> <dstout> [algo]\n", argv[0]); return 2; }
  const char* srcpath = argv[1];
  size_t dstcap = (size_t)strtoull(argv[2], 0, 10);
  const char* dstpath = argv[3];
  int algo = (argc >= 5) ? (int)strtol(argv[4], 0, 0) : 0xE05;
  FILE* f = fopen(srcpath, "rb");
  if (!f) { perror("src"); return 3; }
  fseek(f, 0, SEEK_END); long slen = ftell(f); fseek(f, 0, SEEK_SET);
  uint8_t* src = (uint8_t*)malloc(slen ? slen : 1);
  if (slen && fread(src, 1, slen, f) != (size_t)slen) { perror("read"); return 4; }
  fclose(f);
  uint8_t* dst = (uint8_t*)malloc(dstcap ? dstcap : 1);
  if (dstcap) memset(dst, 0xA5, dstcap);
  dec_fn dec = 0;
  const char* td = getenv("TARGET_DYLIB");
  void* h = 0;
  if (td && td[0]) {
    h = dlopen(td, RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen %s fail: %s\n", td, dlerror()); return 5; }
    dec = (dec_fn)dlsym(h, "compression_decode_buffer");
    if (!dec) { fprintf(stderr, "dlsym fail\n"); return 6; }
  } else {
    h = dlopen(0, RTLD_NOW);
    dec = (dec_fn)dlsym(h, "compression_decode_buffer");
    if (!dec) {
      void* h2 = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
      if (h2) dec = (dec_fn)dlsym(h2, "compression_decode_buffer");
    }
    if (!dec) { fprintf(stderr, "no decode sym\n"); return 7; }
  }
  size_t ret = dec(dst, dstcap, src, (size_t)slen, 0, algo);
  FILE* o = fopen(dstpath, "wb");
  if (!o) { perror("dst"); return 8; }
  if (ret && ret <= dstcap) { if (fwrite(dst, 1, ret, o) != ret) { perror("write"); return 9; } }
  fclose(o);
  printf("ret=%zu srclen=%ld dstcap=%zu algo=0x%x\n", ret, slen, dstcap, algo);
  return 0;
}
