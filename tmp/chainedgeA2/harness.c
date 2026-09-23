#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef size_t (*decode_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);

static int read_all(const char* path, uint8_t** out, size_t* out_len) {
  FILE* f = fopen(path, "rb");
  if (!f) { perror("fopen in"); return -1; }
  fseek(f, 0, SEEK_END);
  long n = ftell(f);
  fseek(f, 0, SEEK_SET);
  if (n < 0) n = 0;
  uint8_t* b = (uint8_t*)malloc(n > 0 ? (size_t)n : 1);
  if (!b) { fclose(f); return -1; }
  size_t r = n > 0 ? fread(b, 1, (size_t)n, f) : 0;
  fclose(f);
  *out = b; *out_len = r;
  return 0;
}

int main(int argc, char** argv) {
  // usage: harness <src.bin> <dst_cap> <dst.bin> [dylib_path]
  if (argc < 4) {
    fprintf(stderr, "usage: %s <src.bin> <dst_cap> <dst.bin> [dylib]\n", argv[0]);
    return 2;
  }
  const char* src_path = argv[1];
  size_t dst_cap = (size_t)strtoull(argv[2], NULL, 0);
  const char* dst_path = argv[3];
  const char* dylib = getenv("TARGET_DYLIB");
  if (argc >= 5) dylib = argv[4];

  uint8_t* src = NULL; size_t src_len = 0;
  if (read_all(src_path, &src, &src_len) != 0) return 3;

  void* h = NULL;
  decode_fn dec = NULL;
  char errbuf[1024] = {0};
  if (dylib && dylib[0] && strcmp(dylib, "-") != 0) {
    h = dlopen(dylib, RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen %s failed: %s\n", dylib, dlerror()); return 4; }
  } else {
    // default search order, no filesystem probing by us
    const char* cands[] = {"libcompression.dylib", "/usr/lib/libcompression.dylib", NULL};
    for (int i = 0; cands[i]; i++) {
      h = dlopen(cands[i], RTLD_NOW);
      if (h) { dylib = cands[i]; break; }
      snprintf(errbuf, sizeof(errbuf), "%s", dlerror());
    }
    if (!h) { fprintf(stderr, "dlopen default failed: %s\n", errbuf); return 4; }
  }
  dec = (decode_fn)dlsym(h, "compression_decode_buffer");
  if (!dec) { fprintf(stderr, "dlsym failed: %s\n", dlerror()); return 5; }

  uint8_t* dst = (uint8_t*)malloc(dst_cap > 0 ? dst_cap : 1);
  if (!dst) return 6;
  if (dst_cap) memset(dst, 0xCC, dst_cap);

  const int ALG_LZMESH = 0xE05;
  size_t ret = dec(dst, dst_cap, src, src_len, NULL, ALG_LZMESH);

  FILE* f = fopen(dst_path, "wb");
  if (!f) { perror("fopen out"); return 7; }
  size_t to_write = ret <= dst_cap ? ret : dst_cap;
  if (to_write) fwrite(dst, 1, to_write, f);
  fclose(f);

  printf("RET %zu SRC %zu CAP %zu DYLIB %s\n", ret, src_len, dst_cap, dylib ? dylib : "?");
  free(src); free(dst);
  if (h) dlclose(h);
  return 0;
}
