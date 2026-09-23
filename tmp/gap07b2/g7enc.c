/* g7enc — own dlopen harness for /usr/lib/libcompression.dylib (gap07b2).
 * No spec text copied; own code. Calls public buffer API only.
 * Usage:
 *   g7enc scratch                        -> print E05 scratch sizes
 *   g7enc enc <selhex> <in> <out> [decselhex] [expl01]
 *     encode <in> with selector, write <out>, decode with decsel (dflt E05)
 *     and with <sel>, compare to input. expl01=1 uses explicit scratch bufs.
 * Prints machine-parseable lines: ENC/HD/DEC/MOK/SZ.
 */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef int compression_algorithm;
typedef size_t (*enc_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *,
                         compression_algorithm);
typedef size_t (*dec_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *,
                         compression_algorithm);
typedef size_t (*sz_fn)(compression_algorithm);

static void *readfile(const char *p, size_t *n) {
  FILE *f = fopen(p, "rb");
  if (!f) { perror("fopen in"); exit(1); }
  fseek(f, 0, SEEK_END);
  long L = ftell(f);
  fseek(f, 0, SEEK_SET);
  if (L < 0) L = 0;
  uint8_t *b = malloc((size_t)L + 1);
  if (!b) { fprintf(stderr, "oom\n"); exit(1); }
  if (L > 0 && fread(b, 1, (size_t)L, f) != (size_t)L) {
    fprintf(stderr, "short read\n");
    exit(1);
  }
  fclose(f);
  *n = (size_t)L;
  return b;
}

int main(int argc, char **argv) {
  void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
  if (!h) { fprintf(stderr, "dlopen fail %s\n", dlerror()); return 2; }
  enc_fn E = (enc_fn)dlsym(h, "compression_encode_buffer");
  dec_fn D = (dec_fn)dlsym(h, "compression_decode_buffer");
  sz_fn DS = (sz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
  sz_fn ES = (sz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
  if (!E || !D || !DS || !ES) { fprintf(stderr, "dlsym fail\n"); return 2; }

  if (argc >= 2 && !strcmp(argv[1], "scratch")) {
    printf("SZ dec=%zu enc=%zu\n", DS(0xE05), ES(0xE05));
    return 0;
  }
  if (argc < 5 || strcmp(argv[1], "enc")) {
    fprintf(stderr, "usage: g7enc scratch | g7enc enc sel in out [decsel] [expl]\n");
    return 2;
  }
  unsigned sel = 0, decsel = 0xE05;
  int expl = 0;
  sscanf(argv[2], "%x", &sel);
  if (argc >= 6) sscanf(argv[5], "%x", &decsel);
  if (argc >= 7) expl = atoi(argv[6]) ? 1 : 0;

  size_t in_n = 0;
  uint8_t *in = readfile(argv[3], &in_n);
  size_t enc_cap = in_n + 65536;
  uint8_t *enc = malloc(enc_cap ? enc_cap : 1);
  void *es = NULL;
  if (expl) {
    es = malloc(ES((compression_algorithm)sel) + 1);
    if (!es) { fprintf(stderr, "oom es\n"); return 1; }
  }
  size_t e = E(enc, enc_cap, in, in_n, es, (compression_algorithm)sel);
  printf("ENC sel=%04x in=%zu e=%zu\n", sel, in_n, e);
  if (e > 0) {
    FILE *f = fopen(argv[4], "wb");
    if (!f) { perror("fopen out"); return 1; }
    fwrite(enc, 1, e, f);
    fclose(f);
    printf("HD ");
    size_t hn = e < 64 ? e : 64;
    for (size_t i = 0; i < hn; i++) printf("%02x%s", enc[i], i + 1 < hn ? " " : "");
    printf("\n");
    /* decode under decsel and under sel */
    uint8_t *dec = malloc(in_n ? in_n : 1);
    size_t d1 = D(dec, in_n, enc, e, NULL, (compression_algorithm)decsel);
    int m1 = (d1 == in_n && (in_n == 0 || !memcmp(dec, in, in_n))) ? 1 : 0;
    size_t d2 = d1;
    int m2 = m1;
    if (decsel != sel) {
      d2 = D(dec, in_n, enc, e, NULL, (compression_algorithm)sel);
      m2 = (d2 == in_n && (in_n == 0 || !memcmp(dec, in, in_n))) ? 1 : 0;
    }
    printf("DEC decsel=%04x d=%zu mok=%d same_d=%zu same_mok=%d\n", decsel, d1,
           m1, d2, m2);
    free(dec);
  } else {
    printf("DEC none e=0\n");
  }
  free(in);
  free(enc);
  if (es) free(es);
  return 0;
}
