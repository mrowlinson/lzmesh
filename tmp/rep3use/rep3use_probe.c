/* rep3use_probe.c — dlopen CLI, no link-time libcompression */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, const uint8_t*, int);
typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, const uint8_t*, int);
typedef size_t (*sz_fn)(int);

static void *h;
static enc_fn f_enc;
static dec_fn f_dec;
static sz_fn f_encsz, f_decsz;

static int load(const char *path) {
  h = dlopen(path, RTLD_NOW);
  if (!h) { fprintf(stderr, "dlopen fail %s: %s\n", path, dlerror()); return 1; }
  f_enc = (enc_fn)dlsym(h, "compression_encode_buffer");
  f_dec = (dec_fn)dlsym(h, "compression_decode_buffer");
  f_encsz = (sz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
  f_decsz = (sz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
  if (!f_enc || !f_dec) { fprintf(stderr, "dlsym fail\n"); return 1; }
  return 0;
}

static uint8_t *readfile(const char *p, size_t *outn) {
  FILE *f = fopen(p, "rb");
  if (!f) { perror("fopen in"); return NULL; }
  fseek(f, 0, SEEK_END); long n = ftell(f); fseek(f, 0, SEEK_SET);
  uint8_t *b = malloc(n ? n : 1);
  if (n && fread(b, 1, n, f) != (size_t)n) { perror("fread"); fclose(f); free(b); return NULL; }
  fclose(f); *outn = n; return b;
}

static int writefile(const char *p, uint8_t *b, size_t n) {
  FILE *f = fopen(p, "wb");
  if (!f) { perror("fopen out"); return 1; }
  if (n && fwrite(b, 1, n, f) != n) { perror("fwrite"); fclose(f); return 1; }
  fclose(f); return 0;
}

int main(int argc, char **argv) {
  const char *dylib = "/usr/lib/libcompression.dylib";
  if (argc >= 2 && strcmp(argv[1], "info") == 0) {
    if (load(dylib)) return 1;
    printf("dylib=%s enc=%p dec=%p\n", dylib, (void*)f_enc, (void*)f_dec);
    int algs[] = {0xE00, 0xE01, 0xE05, 0xE09, 0xE02, 0xE0F};
    for (int i = 0; i < 6; i++) {
      size_t e = f_encsz ? f_encsz(algs[i]) : 0;
      size_t d = f_decsz ? f_decsz(algs[i]) : 0;
      printf("E%02X enc_scratch=%zu dec_scratch=%zu\n", algs[i] & 0xFF, e, d);
    }
    return 0;
  }
  if (argc == 5 && strcmp(argv[1], "enc") == 0) {
    int alg = (int)strtol(argv[2], NULL, 0);
    if (load(dylib)) return 1;
    size_t inn; uint8_t *inb = readfile(argv[3], &inn);
    if (!inb && inn != 0) return 1;
    size_t outcap = inn + 1024 + inn / 2;
    if (outcap < 1024) outcap = 1024;
    uint8_t *outb = malloc(outcap);
    size_t e = f_enc(outb, outcap, inb ? inb : (uint8_t*)"", inn, NULL, alg);
    printf("in=%zu enc=%zu alg=0x%X\n", inn, e, alg);
    if (e > 0) {
      if (writefile(argv[4], outb, e)) return 1;
      /* round-trip check */
      size_t decap = inn ? inn : 1;
      uint8_t *decb = malloc(decap);
      size_t d = f_dec(decb, decap, outb, e, NULL, alg);
      int match = (d == inn && (inn == 0 || memcmp(decb, inb, inn) == 0));
      printf("dec=%zu match=%d\n", d, match);
      free(decb);
    } else {
      printf("enc failed (0)\n");
    }
    free(inb); free(outb);
    return 0;
  }
  if (argc == 5 && strcmp(argv[1], "dec") == 0) {
    int alg = (int)strtol(argv[2], NULL, 0);
    if (load(dylib)) return 1;
    size_t inn; uint8_t *inb = readfile(argv[3], &inn);
    if (!inb) return 1;
    /* outfile arg is actually expected output size? No: argv[4] = out file, need cap */
    /* usage: dec <alg> <infile> <outcap>: writes decoded to stdout hex? simplify: dec cap */
    size_t cap = strtoul(argv[4], NULL, 0);
    uint8_t *outb = malloc(cap ? cap : 1);
    size_t d = f_dec(outb, cap, inb, inn, NULL, alg);
    printf("in=%zu cap=%zu dec=%zu\n", inn, cap, d);
    if (d > 0 && d <= cap) {
      fwrite(outb, 1, d, stdout);
    }
    free(inb); free(outb);
    return 0;
  }
  if (argc == 6 && strcmp(argv[1], "decfile") == 0) {
    int alg = (int)strtol(argv[2], NULL, 0);
    if (load(dylib)) return 1;
    size_t inn; uint8_t *inb = readfile(argv[3], &inn);
    if (!inb) return 1;
    size_t cap = strtoul(argv[4], NULL, 0);
    uint8_t *outb = malloc(cap ? cap : 1);
    size_t d = f_dec(outb, cap, inb, inn, NULL, alg);
    printf("in=%zu cap=%zu dec=%zu\n", inn, cap, d);
    if (d > 0 && d <= cap) {
      if (writefile(argv[5], outb, d)) return 1;
    }
    free(inb); free(outb);
    return 0;
  }
  fprintf(stderr, "usage: %s info | enc <alg> <in> <out> | dec <alg> <in> <cap> | decfile <alg> <in> <cap> <out>\n", argv[0]);
  return 2;
}
